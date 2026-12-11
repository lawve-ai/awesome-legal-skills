#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Serveur MCP pour l'accès à Légifrance via API PISTE
---------------------------------------------------
Facilite l'accès aux ressources juridiques françaises via l'API Légifrance
en utilisant le protocole Model Context Protocol (MCP).

API: https://api.piste.gouv.fr/dila/legifrance/lf-engine-app
Documentation: https://www.legifrance.gouv.fr/

Auteur: Amaury Fouret
Date: Novembre 2025
"""

import os
import json
import logging
import asyncio
from typing import Tuple, Any, Dict, Optional, List, Sequence
from functools import wraps
from datetime import datetime, timedelta, timezone

import requests
from dotenv import load_dotenv
from mcp.server import Server
from mcp.types import Tool, TextContent

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("legifrance_mcp")

# Chargement des identifiants. Les variables déjà définies dans l'environnement priment.
# Plugin : fichier .env du dossier de données du plugin (PLUGIN_DATA, CLAUDE_PLUGIN_DATA
# ou ARRETISTE_DATA), jamais la racine du plugin.
# Installation manuelle : fichier .env à la racine du clone.
_dossiers_donnees = [os.getenv(v) for v in ("PLUGIN_DATA", "CLAUDE_PLUGIN_DATA", "ARRETISTE_DATA")]
_dossiers_donnees = [d for d in _dossiers_donnees if d]
if _dossiers_donnees:
    for _dossier in _dossiers_donnees:
        load_dotenv(os.path.join(_dossier, ".env"), override=False)
else:
    load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"), override=False)

# Constantes et configuration
CLIENT_ID = os.getenv('PISTE_CLIENT_ID')
CLIENT_SECRET = os.getenv('PISTE_CLIENT_SECRET')
# Points d'accès fixes de l'API Légifrance (PISTE, DILA)
OAUTH_URL = "https://oauth.piste.gouv.fr/api/oauth/token"
BASE_URL = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"

# Seuls points d'accès appelés, URL complètes et fixes (aucune URL n'est construite)
URLS_API = {
    "/search": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/search",
    "/consult/getArticle": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/getArticle",
    "/consult/getArticleByCid": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/getArticleByCid",
    "/consult/getArticleWithIdAndNum": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/getArticleWithIdAndNum",
    "/consult/legiPart": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/legiPart",
    "/consult/concordanceLinksArticle": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/concordanceLinksArticle",
    "/consult/sameNumArticle": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app/consult/sameNumArticle",
}

if not CLIENT_ID or not CLIENT_SECRET:
    raise ValueError("Les variables PISTE_CLIENT_ID et PISTE_CLIENT_SECRET doivent être définies")

# Variables pour le cache du token OAuth
_oauth_token = None
_token_expiry = None

# Création du serveur MCP
server = Server("Serveur MCP Legifrance")

# ============================================================================
# GESTION OAUTH 2.0
# ============================================================================

def get_oauth_token() -> str:
    """
    Obtient ou renouvelle le token OAuth 2.0 pour l'API PISTE.
    Utilise un cache pour éviter de redemander un token à chaque requête.
    
    Returns:
        str: Token d'accès OAuth
    """
    global _oauth_token, _token_expiry
    
    # Vérifier si le token en cache est encore valide
    if _oauth_token and _token_expiry and datetime.now() < _token_expiry:
        return _oauth_token
    
    try:
        logger.info("Demande d'un nouveau token OAuth 2.0...")
        
        response = requests.post(
            OAUTH_URL,
            data={
                'grant_type': 'client_credentials',
                'client_id': CLIENT_ID,
                'client_secret': CLIENT_SECRET,
                'scope': 'openid'
            },
            headers={'Content-Type': 'application/x-www-form-urlencoded'},
            timeout=30
        )
        
        response.raise_for_status()
        token_data = response.json()
        
        _oauth_token = token_data['access_token']
        expires_in = token_data.get('expires_in', 3600)
        # Renouveler 5 minutes avant l'expiration pour plus de sécurité
        _token_expiry = datetime.now() + timedelta(seconds=expires_in - 300)
        
        logger.info(f"Token OAuth obtenu avec succès (expire dans {expires_in}s)")
        return _oauth_token
        
    except Exception as e:
        logger.error(f"Erreur lors de l'obtention du token OAuth: {str(e)}")
        raise


# ============================================================================
# UTILITAIRES
# ============================================================================

def clean_dict(d: dict) -> dict:
    """
    Supprime les clés dont la valeur est None pour optimiser les requêtes API.
    
    Args:
        d (dict): Dictionnaire à nettoyer
        
    Returns:
        dict: Dictionnaire sans les valeurs None
    """
    return {k: v for k, v in d.items() if v is not None}


def rate_limit(calls: int, period: float):
    """
    Décorateur pour limiter le nombre d'appels API dans une période donnée.
    
    Args:
        calls (int): Nombre maximum d'appels autorisés
        period (float): Période en secondes
    """
    def decorator(func):
        last_reset = datetime.now()
        calls_made = 0

        @wraps(func)
        async def wrapper(*args, **kwargs):
            nonlocal last_reset, calls_made
            now = datetime.now()

            if (now - last_reset).total_seconds() > period:
                calls_made = 0
                last_reset = now

            if calls_made >= calls:
                wait_time = period - (now - last_reset).total_seconds()
                if wait_time > 0:
                    await asyncio.sleep(wait_time)
                    last_reset = datetime.now()
                    calls_made = 0

            calls_made += 1
            return await func(*args, **kwargs)
        return wrapper
    return decorator


async def make_api_request(endpoint: str, data: Dict) -> Dict:
    """
    Fonction générique pour effectuer des requêtes API POST avec gestion d'erreurs.
    
    Args:
        endpoint (str): Point de terminaison de l'API (ex: '/search', '/consult/code')
        data (Dict): Corps de la requête JSON
    
    Returns:
        Dict: Résultat de la requête ou message d'erreur
    """
    try:
        # Obtenir le token OAuth
        token = get_oauth_token()
        
        url = URLS_API.get(endpoint)
        if url is None:
            return {"error": f"Point d'accès non autorisé : {endpoint}"}
        headers = {
            "accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }
        
        clean_data = clean_dict(data)
        
        logger.info(f"Requête POST vers {endpoint}")
        logger.info(f"Corps de la requête: {json.dumps(clean_data, ensure_ascii=False, indent=2)}")
        
        res = requests.post(
            url,
            headers=headers,
            json=clean_data,
            timeout=30
        )
        
        content_type = res.headers.get("Content-Type", "")
        response_body = res.text
        
        if res.ok:
            try:
                result = res.json()
                logger.info(f"Succès: {len(json.dumps(result))} caractères reçus")
                return result
            except requests.exceptions.JSONDecodeError:
                logger.warning("Réponse non-JSON reçue")
                return {"text": response_body}
        
        # Gestion des erreurs HTTP
        if res.status_code == 400:
            return {"error": "Requête invalide. Vérifiez les paramètres."}
        elif res.status_code == 401:
            return {"error": "Authentification échouée. Vérifiez vos credentials PISTE."}
        elif res.status_code == 403:
            return {"error": "Accès refusé. Permissions insuffisantes."}
        elif res.status_code == 404:
            return {"error": "Ressource non trouvée."}
        elif res.status_code == 429:
            return {"error": "Limite de requêtes dépassée. Attendez quelques instants."}
        elif res.status_code == 500:
            logger.error(f"Erreur 500 du serveur. Corps de la réponse: {response_body[:500]}")
            return {"error": f"Erreur serveur de l'API Légifrance. Détail: {response_body[:200]}"}
        else:
            return {"error": f"Erreur HTTP {res.status_code}: {response_body[:200]}"}
            
    except requests.exceptions.Timeout:
        logger.error("Timeout de la requête API")
        return {"error": "La requête a pris trop de temps. Réessayez."}
        
    except requests.exceptions.RequestException as e:
        logger.error("Erreur de connexion à l'API", exc_info=True)
        return {"error": f"Erreur de connexion: {str(e)}"}
        
    except Exception as e:
        logger.error(f"Erreur inattendue: {str(e)}", exc_info=True)
        return {"error": f"Erreur inattendue: {str(e)}"}


def build_search_criteria(
    search: str,
    champ: str = "ALL",
    type_recherche: str = "TOUS_LES_MOTS_DANS_UN_CHAMP",
    operator: str = "ET"
) -> Dict:
    """
    Construit un critère de recherche pour l'API Légifrance.
    
    Args:
        search: Termes de recherche
        champ: Champ de recherche (ALL, TITLE, NUM_ARTICLE, etc.)
        type_recherche: Type de recherche (TOUS_LES_MOTS_DANS_UN_CHAMP, EXACTE, etc.)
        operator: Opérateur logique (ET, OU)
    
    Returns:
        Dict: Structure de critères pour l'API
    """
    return {
        "recherche": {
            "champs": [
                {
                    "typeChamp": champ,
                    "criteres": [
                        {
                            "typeRecherche": type_recherche,
                            "valeur": search,
                            "operateur": operator
                        }
                    ]
                }
            ],
            "pageSize": 10,
            "pageNumber": 1
        }
    }


def to_date(value) -> Optional[datetime]:
    """Date de l'API : timestamp en millisecondes (entier ou chaîne) ou chaîne ISO-8601."""
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)) or (isinstance(value, str) and value.lstrip("-").isdigit()):
        return epoch_ms_to_date(value)
    try:
        return datetime.strptime(str(value)[:10], "%Y-%m-%d")
    except ValueError:
        return None


def clean_html(texte: str) -> str:
    """Retire les balises HTML et décode les entités courantes."""
    import re
    import html
    texte = re.sub(r'<br\s*/?>|</p>', '\n', texte or '')
    texte = re.sub(r'<[^>]+>', '', texte)
    texte = html.unescape(texte).replace('\u00a0', ' ')
    return re.sub(r'\n{3,}', '\n\n', texte).strip()


def article_url(article: Dict, date: Optional[str] = None) -> str:
    """Lien Légifrance d'un article : /codes pour un code, /loda pour une loi ou un décret."""
    titles = article.get("textTitles") or []
    nature = (titles[0].get("nature") if titles and isinstance(titles[0], dict) else "") or ""
    base = "codes" if nature.upper() == "CODE" or not nature else "loda"
    url = f"https://www.legifrance.gouv.fr/{base}/article_lc/{article.get('id')}"
    return f"{url}/{date}" if date else url


def _format_links(title: str, links: Any, limit: int = 30) -> List[str]:
    """Liens d'un article (modification, concordance, citation) : une ligne chacun."""
    if not links:
        return []
    out = [f"\n## {title}\n"]
    for lien in links[:limit]:
        if not isinstance(lien, dict):
            continue
        parts = []
        sens = lien.get("linkOrientation")
        kind = lien.get("linkType")
        if kind:
            parts.append(f"{kind}{' (' + sens + ')' if sens else ''}")
        if lien.get("textTitle"):
            parts.append(lien["textTitle"])
        if lien.get("articleNum"):
            parts.append(f"art. {lien['articleNum']}")
        for key, label in (("dateSignaTexte", "signé le"), ("datePubliTexte", "publié le"),
                           ("datePubli", "publié le"), ("dateDebutCible", "effet au"),
                           ("dateDebut", "à partir du")):
            d = to_date(lien.get(key))
            if d:
                parts.append(f"{label} {format_date(d)}")
        if lien.get("articleId"):
            parts.append(f"`{lien['articleId']}`")
        out.append(f"- {' — '.join(parts)}")
    if len(links) > limit:
        out.append(f"- … {len(links) - limit} autres")
    return out


def format_article_response(article_data: Dict) -> str:
    """
    Formate un article (réponse de /consult/getArticle ou une version de getArticleByCid).

    Rend les champs de l'objet Article du swagger : texte, état et dates de la version,
    texte de rattachement et emplacement, nota (souvent les règles d'entrée en vigueur),
    liens de modification (textes qui ont créé ou modifié l'article), liens de
    concordance (anciens ou nouveaux numéros) et liens de citation.
    """
    if "error" in article_data:
        return f"❌ Erreur: {article_data['error']}"

    article = article_data.get("article", article_data) or {}
    lines = ["# 📜 Article - Légifrance\n"]

    lines.append(f"**ID technique**: `{article.get('id', 'N/A')}`")
    lines.append(f"**CID**: `{article.get('cid', 'N/A')}`")
    if article.get("num"):
        lines.append(f"**Numéro**: {article['num']}")

    titles = article.get("textTitles") or []
    if titles and isinstance(titles[0], dict):
        t = titles[0]
        titre = t.get("titreLong") or t.get("titre")
        if titre:
            lines.append(f"**Texte**: {titre}" + (f" (`{t.get('cid') or t.get('id')}`)" if t.get('cid') or t.get('id') else ""))
    if article.get("fullSectionsTitre") or article.get("sectionParentTitre"):
        lines.append(f"**Emplacement**: {clean_html(article.get('fullSectionsTitre') or article.get('sectionParentTitre'))}")

    etat = article.get("etat")
    if etat:
        etat_labels = {
            "VIGUEUR": "✅ En vigueur",
            "ABROGE": "❌ Abrogé",
            "MODIFIE": "🔄 Modifié (version remplacée)",
            "VIGUEUR_DIFF": "⏳ En vigueur différée",
            "ABROGE_DIFF": "⏳ Abrogation différée",
            "PERIME": "⚠️ Périmé",
            "MODIFIE_MORT_NE": "⚠️ Version mort-née (jamais entrée en vigueur)",
        }
        lines.append(f"**État**: {etat_labels.get(etat, etat)}")

    debut, fin = to_date(article.get("dateDebut")), to_date(article.get("dateFin"))
    if debut or fin:
        lines.append(f"**Version**: du {format_date(debut)} au {format_date(fin)}")
    if article.get("versionPrecedente"):
        lines.append(f"**Version précédente**: `{article['versionPrecedente']}`")
    if article.get("nature"):
        lines.append(f"**Nature**: {article['nature']}")

    lines.append(f"\n**🔗 Lien Légifrance**: {article_url(article)}")

    lines.append("\n---\n")
    lines.append("## Texte de l'article\n")
    texte = article.get("texte") or article.get("texteHtml") or ""
    lines.append(clean_html(texte) if texte else "*Texte non disponible dans la réponse API*")

    nota = article.get("notaHtml") or article.get("nota")
    if nota:
        lines.append("\n---\n")
        lines.append("## Nota\n")
        lines.append(clean_html(nota))

    lines += _format_links("Textes qui ont créé, modifié ou abrogé l'article", article.get("lienModifications"))
    lines += _format_links("Concordances (anciens ou nouveaux numéros)", article.get("lienConcordes"))
    lines += _format_links("Textes cités par l'article ou qui le citent", article.get("lienCitations"), limit=20)

    return "\n".join(lines)


def format_search_response(result: Dict, max_extracts: int = 60) -> str:
    """
    Formate une réponse de /search (SearchResponseDTO) : textes trouvés et articles
    cités dans les extraits, chaque article n'apparaissant qu'une fois même s'il
    figure dans plusieurs versions consolidées du texte.
    """
    lines = [f"# Résultats Légifrance : {result.get('totalResultNumber', 0)} résultat(s)\n"]
    seen = set()
    doublons = 0
    for idx, res in enumerate(result.get("results") or [], 1):
        titles = res.get("titles") or []
        t = titles[0] if titles and isinstance(titles[0], dict) else {}
        titre = clean_html(t.get("title") or res.get("text") or "") or "(sans titre)"
        meta = []
        for key, label in (("nature", ""), ("etat", "état"), ("num", "n°"), ("nor", "NOR")):
            val = res.get(key) or t.get(key)
            if val:
                meta.append(f"{label} {val}".strip())
        for key, label in (("dateSignature", "signé le"), ("datePublication", "publié le")):
            d = to_date(res.get(key))
            if d and d.year < 2999:  # 2999-01-01 : date « sans fin » de l'API (codes)
                meta.append(f"{label} {format_date(d)}")
        tid = t.get("cid") or t.get("id")
        new_extracts = []
        had_extracts = False
        for section in res.get("sections") or []:
            for ext in section.get("extracts") or []:
                had_extracts = True
                eid = ext.get("id")
                if not eid or eid in seen:
                    continue
                seen.add(eid)
                new_extracts.append((section, ext))
        if had_extracts and not new_extracts:
            doublons += 1  # autre version consolidée, mêmes articles que plus haut
            continue
        lines.append(f"## {idx}. {titre}" + (f" (`{tid}`)" if tid else ""))
        if meta:
            lines.append(f"*{' ; '.join(meta)}*")
        if t.get("startDate") or t.get("endDate"):
            lines.append(f"Version du texte : {format_date(to_date(t.get('startDate')))} → {format_date(to_date(t.get('endDate')))}")
        for section, ext in new_extracts:
            if len(seen) > max_extracts:
                break
            num = ext.get("num") or ext.get("title") or ""
            periode = ""
            if ext.get("dateDebut") or ext.get("dateFin"):
                periode = f", {format_date(to_date(ext.get('dateDebut')))} → {format_date(to_date(ext.get('dateFin')))}"
            etat = f", {ext['legalStatus']}" if ext.get("legalStatus") else ""
            lines.append(f"- Article {num} : `{ext.get('id')}`{etat}{periode}")
            values = [clean_html(v) for v in (ext.get("values") or []) if v]
            if values:
                lines.append(f"  > {values[0][:300]}")
        lines.append("")
    if doublons:
        lines.append(f"*{doublons} autre(s) résultat(s) de cette page omis : versions consolidées du même texte, "
                     f"sans article nouveau.*")
    if len(seen) > max_extracts:
        lines.append(f"*Extraits limités à {max_extracts} articles ; format_markdown=false donne la réponse brute.*")
    lines.append("\n🔗 Cite chaque article avec son lien Légifrance ; recuperer_article ou recuperer_article_a_date donnent son texte.")
    return "\n".join(lines)


def _norm_num(num: Any) -> str:
    """Numéro d'article comparable : « Article 1er » == « 1 », « L. 221-5 » == « L221-5 »."""
    import re
    n = str(num or "").lower().replace("article", "").replace(".", "").replace(" ", "").replace("\u00a0", "")
    return re.sub(r"^(\d+)(er|ère)$", r"\1", n)


def walk_text_articles(node: Dict, path: Tuple[str, ...] = ()):
    """Articles d'un texte consolidé, dans l'ordre, avec le chemin des sections."""
    for art in node.get("articles") or []:
        yield path, art
    for section in node.get("sections") or []:
        yield from walk_text_articles(section, path + ((section.get("title") or "").strip(),))


# ============================================================================
# VERSIONS D'UN ARTICLE À UNE DATE
# ============================================================================

def epoch_ms_to_date(value) -> Optional[datetime]:
    """Convertit un timestamp epoch en millisecondes (format de l'API) en datetime."""
    if value is None or value == "":
        return None
    try:
        # Pas de datetime.fromtimestamp : sous Windows il lève OSError avant 1970
        # (versions d'origine du Code civil, 1804).
        return datetime(1970, 1, 1) + timedelta(milliseconds=int(value))
    except (ValueError, TypeError, OverflowError):
        return None


def format_date(d: Optional[datetime]) -> str:
    """Date lisible ; la date de fin 2999-01-01 de l'API signifie « sans date de fin »."""
    if d is None:
        return "?"
    if d.year >= 2999:
        return "(sans date de fin)"
    return d.strftime("%Y-%m-%d")


def select_version_at_date(versions: List[Dict], date: datetime) -> Optional[Dict]:
    """
    Retourne la version applicable à `date` : date_debut <= date < date_fin.

    Les versions « mort-nées » (MODIFIE_MORT_NE) ne sont jamais retenues. Retourne
    None si l'article n'existait pas encore à cette date ou n'existait plus.
    """
    for version in versions:
        if version.get("etat") == "MODIFIE_MORT_NE":
            continue
        debut = to_date(version.get("dateDebut"))
        fin = to_date(version.get("dateFin"))
        if debut is None:
            continue
        if debut <= date and (fin is None or date < fin):
            return version
    return None


def format_version_timeline(versions: List[Dict], selected_id: Optional[str]) -> str:
    """Frise de toutes les versions d'un article, la version retenue étant signalée."""
    lines = ["## Toutes les versions de l'article\n"]
    for version in sorted(versions, key=lambda v: to_date(v.get("dateDebut")) or datetime.min):
        debut = format_date(to_date(version.get("dateDebut")))
        fin = format_date(to_date(version.get("dateFin")))
        marque = " ← version applicable" if version.get("id") == selected_id else ""
        lines.append(f"- `{version.get('id')}` : {debut} → {fin} ({version.get('etat', '')}){marque}")
    return "\n".join(lines)


# ============================================================================
# DONNÉES DE RÉFÉRENCE
# ============================================================================

CODES_JURIDIQUES = {
    "Code civil": "CC",
    "Code de procédure civile": "CPC",
    "Code de commerce": "CCOM",
    "Code pénal": "CPD",
    "Code des communes": "CDC",
    "Code de l'urbanisme": "CDU",
    "Code de déontologie des architectes": "CDDDDA",
    "Code de justice administrative": "CDJA",
    "Code de justice militaire (nouveau)": "CDJM",
    "Code de l'action sociale et des familles": "CDSEDF",
    "Code de l'énergie": "CD",
    "Code de l'entrée et du séjour des étrangers et du droit d'asile": "CDEDSDEEDD",
    "Code de l'expropriation pour cause d'utilité publique": "CDPCP",
    "Code de l'organisation judiciaire": "CDJ",
    "Code de la commande publique": "CDLCP",
    "Code de la consommation": "CDLC",
    "Code de la construction et de l'habitation": "CDLCED",
    "Code de la défense": "CDLD",
    "Code de la famille et de l'aide sociale": "CDLFEDS",
    "Code de la justice pénale des mineurs": "CDLJPDM",
    "Code de la Légion d'honneur, de la Médaille militaire et de l'ordre national du Mérite": "CDLLDLMMEDNDM",
    "Code de la mutualité": "CDLM",
    "Code de la propriété intellectuelle": "CDLPI",
    "Code de la route": "CDLR",
    "Code de la santé publique": "CDLSP",
    "Code de la sécurité intérieure": "CDLSI",
    "Code de la sécurité sociale": "CDLSS",
    "Code de la voirie routière": "CDLVR",
    "Code des procédures civiles d'exécution": "CDPC",
    "Code de procédure pénale": "CDPP",
    "Code des assurances": "CDA",
    "Code des communes de la Nouvelle-Calédonie": "CDCDL",
    "Code des douanes": "CDD",
    "Code des douanes de Mayotte": "CDDDM",
    "Code des impositions sur les biens et services": "CDISLBES",
    "Code des instruments monétaires et des médailles": "CDIMEDM",
    "Code des juridictions financières": "CDJF",
    "Code des pensions civiles et militaires de retraite": "CDPCEMDR",
    "Code des pensions de retraite des marins français du commerce, de pêche ou de plaisance": "CDPDRDMFDDPODP",
    "Code des pensions militaires d'invalidité et des victimes de guerre": "CDPMEDVDG",
    "Code des ports maritimes": "CDPM",
    "Code des postes et des communications électroniques": "CDPEDCE",
    "Code des relations entre le public et l'administration": "CDRELPE",
    "Code du travail": "CDT",
    "Code disciplinaire et pénal de la marine marchande": "CDEPDLMM",
    "Code du cinéma et de l'image animée": "CDCEDA",
    "Code du domaine de l'Etat": "CDDD",
    "Code du domaine de l'Etat et des collectivités publiques applicable à la collectivité territoriale de Mayotte": "CDDDEDCPAALCTDM",
    "Code du domaine public fluvial et de la navigation intérieure": "CDDPFEDLNI",
    "Code du patrimoine": "CDP",
    "Code du service national": "CDSN",
    "Code du sport": "CDS",
    "Code du travail maritime": "CDTM",
    "Code forestier (nouveau)": "CF",
    "Code général de la fonction publique": "CGDLFP",
    "Code général de la propriété des personnes publiques": "CGDLPDPP",
    "Code général des collectivités territoriales": "CGDCT",
    "Code général des impôts": "CGDI",
    "Code général des impôts, annexe IV": "CGDAI",
    "Code minier (nouveau)": "CM",
    "Code monétaire et financier": "CMEF",
    "Code pénitentiaire": "CP",
    "Code rural (ancien)": "CR",
    "Code rural et de la pêche maritime": "CREDLPM",
    "Code électoral": "CE",
    "Livre des procédures fiscales": "LDPF"
}

# Valeurs de l'API (swagger Légifrance 2.4.2, CritereDTO.typeRecherche et ChampDTO.typeChamp)
TYPES_RECHERCHE = ["TOUS_LES_MOTS_DANS_UN_CHAMP", "EXACTE", "UN_DES_MOTS", "AUCUN_DES_MOTS",
                   "AUCUNE_CORRESPONDANCE_A_CETTE_EXPRESSION"]
TYPES_CHAMP = ["ALL", "TITLE", "TABLE", "NOR", "NUM", "ADVANCED_TEXTE_ID", "NUM_DELIB", "NUM_DEC",
               "NUM_ARTICLE", "ARTICLE", "MINISTERE", "VISA", "NOTICE", "VISA_NOTICE", "TRAVAUX_PREP",
               "SIGNATURE", "NOTA", "NUM_AFFAIRE", "ABSTRATS", "RESUMES", "TEXTE", "ECLI", "NUM_LOI_DEF",
               "TYPE_DECISION", "NUMERO_INTERNE", "REF_PUBLI", "RESUME_CIRC", "TEXTE_REF", "TITRE_LOI_DEF",
               "RAISON_SOCIALE", "MOTS_CLES", "IDCC"]
# Fautes de frappe courantes, corrigées avant l'envoi (anciennes descriptions des outils)
TYPES_RECHERCHE_ALIASES = {"UN_DES_MOT": "UN_DES_MOTS", "EXACT": "EXACTE"}
TYPE_RECHERCHE_SCHEMA = {"type": "string", "enum": TYPES_RECHERCHE + list(TYPES_RECHERCHE_ALIASES),
                         "default": "TOUS_LES_MOTS_DANS_UN_CHAMP"}
TYPE_CHAMP_SCHEMA = {"type": "string", "enum": TYPES_CHAMP, "default": "ALL"}
# Facette de date du JORF, au format du swagger : {"facette": "DATE_SIGNATURE", "dates": {start, end}}
# (l'ancien {"facette": "SIGNATURE_DATE", "valeurs": [...]} provoquait une erreur 500)
JORF_DATE_FACET = "DATE_SIGNATURE"

EMETTEURS_JORF = [
    "MINISTERE_JUSTICE",
    "MINISTERE_INTERIEUR", 
    "MINISTERE_ECONOMIE_FINANCES",
    "MINISTERE_TRAVAIL",
    "MINISTERE_EDUCATION_NATIONALE",
    "MINISTERE_SANTE",
    "MINISTERE_CULTURE",
    "MINISTERE_DEFENSE",
    "PREMIER_MINISTRE",
    "PRESIDENCE_REPUBLIQUE"
]

NATURES_TEXTES_JORF = [
    "LOI",
    "ORDONNANCE",
    "DECRET",
    "ARRETE",
    "CIRCULAIRE",
    "DECISION",
    "AVIS"
]


# ============================================================================
# DÉFINITION DES OUTILS MCP
# ============================================================================

@server.list_tools()
async def list_tools() -> List[Tool]:
    """Liste tous les outils disponibles dans ce serveur MCP."""
    return [
        Tool(
            name="lister_codes_juridiques",
            description="Liste tous les codes juridiques disponibles sur Legifrance.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="lister_emetteurs_jorf",
            description="Liste tous les émetteurs/autorités disponibles pour les recherches JORF.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="lister_natures_textes_jorf",
            description="Liste toutes les natures de textes disponibles pour les recherches JORF.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="recuperer_article",
            description="""
Récupère le texte intégral et toutes les métadonnées d'un article de loi par son identifiant technique.

C'est l'outil à utiliser après avoir identifié un article via rechercher_code ou rechercher_dans_texte_legal
pour obtenir le texte complet et exact de l'article, indispensable pour la citation dans un raisonnement juridique.

Args:
    article_id: Identifiant technique de l'article (format LEGIARTI + 18 chiffres, ex: "LEGIARTI000038312684")

Returns:
    - Texte intégral de l'article
    - Métadonnées: numéro, titre, état (en vigueur/abrogé), dates de début/fin
    - Références: texte de rattachement, liens vers autres articles
    - Lien officiel Légifrance

Workflow recommandé:
    1. rechercher_code("victimes terrorisme", "Code des assurances") → obtenir l'ID
    2. recuperer_article("LEGIARTI000038312684") → obtenir le texte complet

Examples:
    - recuperer_article("LEGIARTI000038312684")  # Article L. 126-1 Code des assurances
    - recuperer_article("LEGIARTI000006419320")  # Article 1240 Code civil

Note:
    L'identifiant LEGIARTI se trouve dans les résultats de rechercher_code ou rechercher_dans_texte_legal,
    généralement dans le champ 'id' ou 'articleId' des résultats.
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "article_id": {
                        "type": "string",
                        "description": "Identifiant technique de l'article (format LEGIARTI000...)"
                    }
                },
                "required": ["article_id"]
            }
        ),
        Tool(
            name="recuperer_article_a_date",
            description="""
Récupère la version d'un article applicable à une date donnée, avec la frise de toutes ses versions.

recuperer_article renvoie la version identifiée par son LEGIARTI, en pratique souvent la version
en vigueur aujourd'hui. Pour un litige, la version applicable est en général celle en vigueur à la
date des faits (ou de la conclusion du contrat, de l'introduction de l'instance, selon les règles
d'application de la loi dans le temps), pas celle d'aujourd'hui ni nécessairement celle de la date
de la décision. Utiliser cet outil dès qu'un arrêt vise un article « dans sa rédaction antérieure »
ou que les faits sont anciens.

Args:
    article_id: Identifiant LEGIARTI de n'importe quelle version de l'article
    date: Date de référence (YYYY-MM-DD). Absente : la frise seule, avec la version en vigueur aujourd'hui.

Returns:
    - Texte intégral de la version applicable à la date, avec ses dates de début et de fin
    - Frise de toutes les versions (identifiant, période, état)
    - Lien Légifrance vers la version

Workflow recommandé:
    1. rechercher_code("responsabilité du fait d'autrui", "Code civil") → obtenir un LEGIARTI
    2. recuperer_article_a_date("LEGIARTI000006436516", "1991-07-12") → article 1165 ancien du Code civil

Note:
    Si l'article n'existait pas à la date demandée, l'outil le dit et renvoie la frise.
    Si sa dernière version est abrogée, l'outil cherche son nouveau numéro (ex. 1382 → 1240 du
    Code civil) ; recuperer_concordances_article donne le détail.
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "article_id": {
                        "type": "string",
                        "description": "Identifiant LEGIARTI d'une version quelconque de l'article"
                    },
                    "date": {
                        "type": "string",
                        "description": "Date de référence au format YYYY-MM-DD (date des faits, du contrat, de l'arrêt...)"
                    }
                },
                "required": ["article_id"]
            }
        ),
        Tool(
            name="recuperer_texte_a_date",
            description="""
Lit un texte (loi, ordonnance, décret, ou code) dans sa version consolidée à une date,
ou un seul de ses articles à cette date.

Utile pour une loi hors code (ex. loi n° 89-462 du 6 juillet 1989, LEGITEXT000006069108) :
l'outil donne l'identifiant LEGIARTI de chaque article à la date, sans passer par la recherche,
qui renvoie un résultat par version consolidée.

Args:
    text_id: Identifiant LEGITEXT du texte
    date: Date de référence (YYYY-MM-DD ; défaut : aujourd'hui)
    article_num: Numéro de l'article (ex. "24", "8-1", "L221-5") ; absent : le plan du texte

Returns:
    - Avec article_num : le texte de l'article dans sa version à la date, son état et son LEGIARTI
    - Sans article_num : le titre, l'état du texte et la liste de ses articles (numéro, LEGIARTI, état)

Note:
    Un code entier est très long : pour un article de code, recuperer_article_a_date est plus rapide.
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "text_id": {"type": "string", "pattern": "^LEGITEXT"},
                    "date": {"type": "string"},
                    "article_num": {"type": "string"},
                    "max_articles": {"type": "integer", "default": 400, "minimum": 1}
                },
                "required": ["text_id"]
            }
        ),
        Tool(
            name="recuperer_concordances_article",
            description="""
Retrouve les anciens et les nouveaux numéros d'un article (renumérotation, recodification,
transfert dans un autre code), et les autres articles qui ont porté le même numéro.

La frise de recuperer_article_a_date suit un numéro : elle s'arrête à l'abrogation quand
la règle passe sous un autre numéro (ex. art. 1382 devenu 1240 du Code civil en 2016,
L. 121-17 devenu L. 221-5 du Code de la consommation). Cet outil donne ce lien.

Args:
    article_id: Identifiant LEGIARTI d'une version de l'article
    date: Date de référence (YYYY-MM-DD) pour les articles de même numéro (défaut : aujourd'hui)

Returns:
    - Anciens articles (avant renumérotation) et nouveaux articles, avec leurs identifiants et périodes
    - Articles ayant porté le même numéro dans d'autres versions du texte
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "article_id": {"type": "string"},
                    "date": {"type": "string"}
                },
                "required": ["article_id"]
            }
        ),
        Tool(
            name="rechercher_code",
            description="""
Recherche des articles juridiques dans les codes de loi français.

Args:
    search: Termes de recherche (ex: "contrat de travail", "légitime défense")
    code_name: Nom complet du code juridique (ex: "Code civil", "Code du travail", "Code pénal")
    champ: Champ dans lequel rechercher (\"ALL\", \"TITLE\", \"TABLE\", \"NUM_ARTICLE\", \"ARTICLE\")
    type_recherche: Type de recherche (\"TOUS_LES_MOTS_DANS_UN_CHAMP\", \"EXACTE\", \"UN_DES_MOTS\", \"AUCUN_DES_MOTS\")
    sort: Tri des résultats (\"PERTINENCE\", \"DATE_DESC\", \"DATE_ASC\")
    max_results: Nombre maximum de résultats (défaut: 10, maximum: 100)
    date_version: Date (YYYY-MM-DD) à laquelle chercher dans les versions du code (défaut: aujourd'hui)

Returns:
    Liste de résultats avec les identifiants d'articles (LEGIARTI) pour utilisation avec recuperer_article

Examples:
    - rechercher_code(\"pacte civil de solidarité\", \"Code civil\")
    - rechercher_code(\"légitime défense\", \"Code pénal\")

Note:
    Utilisez 'lister_codes_juridiques' pour voir tous les codes disponibles.
    Après identification d'un article pertinent, utilisez 'recuperer_article' pour obtenir le texte complet.
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "code_name": {"type": "string"},
                    "search": {"type": "string"},
                    "champ": TYPE_CHAMP_SCHEMA,
                    "type_recherche": TYPE_RECHERCHE_SCHEMA,
                    "sort": {"type": "string", "default": "PERTINENCE"},
                    "max_results": {"type": "integer", "default": 10, "minimum": 1, "maximum": 100},
                    "date_version": {"type": "string", "description": "Date YYYY-MM-DD des versions à interroger"},
                    "format_markdown": {"type": "boolean", "default": True}
                },
                "required": ["code_name", "search"]
            }
        ),
        Tool(
            name="rechercher_dans_texte_legal",
            description="""
Recherche dans les textes légaux historiques.
Il faut impérativement citer le contenu trouvé avec le lien officiel fourni par legifrance.

Args:
    search: Mots-clés de recherche ou numéro d'article
    text_id: Le numéro du texte, tel qu'il figure dans son titre (ex. "89-462", "78-17", "2016-131") (optionnel).
             Avec un identifiant LEGITEXT et champ="NUM_ARTICLE", renvoie directement l'article en vigueur portant ce numéro.
    champ: Champ de recherche (\"ALL\", \"TITLE\", \"TABLE\", \"NUM_ARTICLE\", \"ARTICLE\")
    sort: Tri des résultats (\"PERTINENCE\", \"PUBLICATION_DATE_DESC\", \"PUBLICATION_DATE_ASC\")
    type_recherche: Type de recherche (\"TOUS_LES_MOTS_DANS_UN_CHAMP\", \"EXACTE\", \"UN_DES_MOTS\", \"AUCUN_DES_MOTS\")
    max_results: Nombre de résultats (défaut: 10, maximum: 100)
    format_markdown: true (défaut) pour une liste lisible, sans doublons d'articles ; false pour la réponse brute

Returns:
    Résultats formatés avec identifiants pour utilisation avec recuperer_article

Examples:
    - Article 7 de la loi 78-17: rechercher_dans_texte_legal(\"7\", text_id=\"78-17\", champ=\"NUM_ARTICLE\")
    - Signature électronique: rechercher_dans_texte_legal(\"signature électronique validité\")
    - Article 24 de la loi 89-462, en vigueur: rechercher_dans_texte_legal(\"24\", text_id=\"LEGITEXT000006069108\", champ=\"NUM_ARTICLE\")

Note:
    L'API renvoie un résultat par version consolidée du texte ; le format Markdown ne montre
    chaque article qu'une fois. recuperer_article_a_date retrouve toutes les versions d'un article.
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "search": {"type": "string"},
                    "text_id": {"type": "string", "default": ""},
                    "champ": TYPE_CHAMP_SCHEMA,
                    "sort": {"type": "string", "default": "PERTINENCE"},
                    "type_recherche": TYPE_RECHERCHE_SCHEMA,
                    "max_results": {"type": "integer", "default": 10, "minimum": 1, "maximum": 100},
                    "format_markdown": {"type": "boolean", "default": True}
                },
                "required": ["search"]
            }
        ),
        Tool(
            name="recherche_journal_officiel",
            description="""
Recherche dans le Journal Officiel français.

Args:
    search: Mots-clés à rechercher (ex: "nomination culture")
    champ: Champ de recherche (\"ALL\", \"TITLE\", \"TABLE\", \"NOR\", etc.)
    type_recherche: Type de recherche (\"TOUS_LES_MOTS_DANS_UN_CHAMP\", \"EXACTE\", \"UN_DES_MOTS\", \"AUCUN_DES_MOTS\")
    sort: Tri (\"PERTINENCE\", \"SIGNATURE_DATE_DESC\", etc.)
    date_publication: Période [date_debut, date_fin] au format YYYY-MM-DD, appliquée à la date de signature du texte
    ministeres: Liste des ministères (optionnel)
    emetteurs: Liste des émetteurs/autorités
    text_types: Types de textes (LOI, DECRET, ARRETE, etc.)
    max_results: Nombre maximum de résultats (défaut: 5, maximum: 100)

Returns:
    Résultats formatés

Examples:
    - recherche_journal_officiel(\"nomination cinéma\")
    - recherche_journal_officiel(\"nomination\", ministeres=[\"MINISTERE_CULTURE\"], text_types=[\"ARRETE\"])
""",
            inputSchema={
                "type": "object",
                "properties": {
                    "search": {"type": "string"},
                    "champ": TYPE_CHAMP_SCHEMA,
                    "type_recherche": TYPE_RECHERCHE_SCHEMA,
                    "sort": {"type": "string", "default": "PERTINENCE"},
                    "format_markdown": {"type": "boolean", "default": True},
                    "date_publication": {
                        "type": "array",
                        "items": {"type": "string"},
                        "default": None
                    },
                    "ministeres": {
                        "type": "array",
                        "items": {"type": "string"},
                        "default": None
                    },
                    "emetteurs": {
                        "type": "array",
                        "items": {"type": "string"},
                        "default": None
                    },
                    "text_types": {
                        "type": "array",
                        "items": {"type": "string"},
                        "default": None
                    },
                    "max_results": {"type": "integer", "default": 5}
                },
                "required": ["search"]
            }
        )
    ]


# ============================================================================
# GESTIONNAIRE D'APPELS D'OUTILS
# ============================================================================

async def _renumerotation(versions: List[Dict], selected: Optional[Dict] = None) -> List[str]:
    """
    Si la dernière version de l'article est abrogée ou transférée, cherche ses nouveaux
    numéros (/consult/concordanceLinksArticle) : la frise d'un numéro s'arrête là.
    """
    if not versions:
        return []
    derniere = max(versions, key=lambda v: to_date(v.get("dateDebut")) or datetime.min)
    # Version retenue terminée (ex. art. 1382 ancien, devenu 1240 en 2016 tandis que le numéro
    # 1382 était réutilisé) : concordance sur elle ; sinon sur la dernière version si elle est abrogée.
    if selected is not None and selected.get("dateFin") and selected.get("id") != derniere.get("id"):
        cible = selected
    elif derniere.get("etat") in ("ABROGE", "ABROGE_DIFF", "TRANSFERE"):
        cible = derniere
    else:
        return []
    conc = await make_api_request("/consult/concordanceLinksArticle", {"articleId": cible.get("id")})
    nouveaux = [] if (not isinstance(conc, dict) or "error" in conc) else (conc.get("newTexts") or [])
    if not nouveaux:
        if cible is selected:
            return []  # version simplement modifiée, sans renumérotation
        return ["\n*Dernière version abrogée ; aucune nouvelle numérotation trouvée par l'API de concordance.*"]
    out = ["\n## Nouvelle numérotation\n"]
    for it in nouveaux:
        out.append(f"- {it.get('name') or it.get('id')} — `{it.get('id')}` — à partir du "
                   f"{format_date(to_date(it.get('dateDebut')))}")
    return out


@server.call_tool()
@rate_limit(calls=5, period=1.0)
async def call_tool(name: str, arguments: Any) -> Sequence[TextContent]:
    """
    Gère les appels aux outils Légifrance.
    
    Args:
        name (str): Nom de l'outil à appeler
        arguments (Any): Arguments à passer à l'outil
    
    Returns:
        Sequence[TextContent]: Résultat de l'appel
    """
    try:
        logger.info(f"Appel de l'outil: {name}")
        
        # Outils de listing
        if name == "lister_codes_juridiques":
            codes_list = "\n".join([f"- {nom}" for nom in sorted(CODES_JURIDIQUES.keys())])
            result_text = f"📚 **Codes juridiques disponibles:**\n\n{codes_list}"
            return [TextContent(type="text", text=result_text)]
        
        elif name == "lister_emetteurs_jorf":
            emetteurs_list = "\n".join([f"- {e}" for e in sorted(EMETTEURS_JORF)])
            result_text = f"🏛️ **Émetteurs JORF disponibles:**\n\n{emetteurs_list}"
            return [TextContent(type="text", text=result_text)]
        
        elif name == "lister_natures_textes_jorf":
            natures_list = "\n".join([f"- {n}" for n in sorted(NATURES_TEXTES_JORF)])
            result_text = f"📋 **Natures de textes JORF disponibles:**\n\n{natures_list}"
            return [TextContent(type="text", text=result_text)]
        
        # Récupération d'un article par son ID
        elif name == "recuperer_article":
            article_id = arguments.get("article_id", "").strip()
            
            if not article_id:
                return [TextContent(
                    type="text",
                    text="❌ Erreur: L'identifiant de l'article (article_id) est requis."
                )]
            
            # Format non standard (KALIARTI, etc.) : on tente quand même, avec un avertissement
            warning = ""
            if not article_id.startswith(("LEGIARTI", "JORFARTI")):
                warning = (f"⚠️ L'identifiant '{article_id}' n'est pas au format LEGIARTI ou JORFARTI ; "
                           f"récupération tentée quand même.\n\n")
            
            # Appel à l'API /consult/getArticle
            request_data = {
                "id": article_id
            }
            
            result = await make_api_request("/consult/getArticle", request_data)
            
            # Gestion des erreurs
            if isinstance(result, dict) and "error" in result:
                error_text = f"❌ Erreur lors de la récupération de l'article: {result['error']}"
                return [TextContent(type="text", text=error_text)]

            # Identifiant inconnu : l'API répond {"article": null}
            if isinstance(result, dict) and "article" in result and not result["article"]:
                return [TextContent(
                    type="text",
                    text=f"❌ Article `{article_id}` introuvable sur Légifrance (identifiant inexistant)."
                )]

            # Formatage de la réponse
            formatted_result = format_article_response(result)
            return [TextContent(type="text", text=warning + formatted_result)]

        # Version d'un article applicable à une date
        elif name == "recuperer_article_a_date":
            article_id = arguments.get("article_id", "").strip()
            date_str = (arguments.get("date") or "").strip()

            if not article_id:
                return [TextContent(
                    type="text",
                    text="❌ Erreur: L'identifiant de l'article (article_id) est requis."
                )]

            if date_str:
                try:
                    date_ref = datetime.strptime(date_str, "%Y-%m-%d")
                except ValueError:
                    return [TextContent(
                        type="text",
                        text=f"❌ Erreur: date '{date_str}' invalide, format attendu YYYY-MM-DD."
                    )]
            else:
                date_ref = datetime.now(timezone.utc).replace(tzinfo=None)

            # Le cid (identifiant commun à toutes les versions) se lit sur une version quelconque
            article_result = await make_api_request("/consult/getArticle", {"id": article_id})
            if isinstance(article_result, dict) and "error" in article_result:
                return [TextContent(
                    type="text",
                    text=f"❌ Erreur lors de la récupération de l'article: {article_result['error']}"
                )]
            article = article_result.get("article", article_result)
            # Identifiant inconnu : l'API répond {"article": null}
            if not article:
                return [TextContent(
                    type="text",
                    text=f"❌ Article `{article_id}` introuvable sur Légifrance (identifiant LEGIARTI inexistant)."
                )]
            cid = article.get("cid") or article_id

            # /consult/getArticleByCid renvoie toutes les versions dans listArticle
            versions_result = await make_api_request("/consult/getArticleByCid", {"cid": cid})
            if isinstance(versions_result, dict) and "error" in versions_result:
                return [TextContent(
                    type="text",
                    text=f"❌ Erreur lors de la récupération des versions: {versions_result['error']}"
                )]
            versions = versions_result.get("listArticle") or []
            if not versions:
                return [TextContent(
                    type="text",
                    text=f"❌ Aucune version trouvée pour le cid `{cid}`."
                )]

            selected = select_version_at_date(versions, date_ref)
            timeline = format_version_timeline(versions, selected.get("id") if selected else None)

            if selected is None:
                result_text = (
                    f"⚠️ Aucune version de l'article (cid `{cid}`) n'était en vigueur le "
                    f"{date_ref.strftime('%Y-%m-%d')}.\n\n{timeline}\n"
                    + "\n".join(await _renumerotation(versions))
                )
                return [TextContent(type="text", text=result_text)]

            lines = [f"**Version applicable au {date_ref.strftime('%Y-%m-%d')}**\n"]
            lines.append(format_article_response({"article": selected}))
            lines.append(
                f"**🔗 Version à la date sur Légifrance**: "
                f"{article_url(selected, date_ref.strftime('%Y-%m-%d'))}"
            )
            lines.append("\n---\n")
            lines.append(timeline)
            lines += await _renumerotation(versions, selected)
            return [TextContent(type="text", text="\n".join(lines))]

        # Texte consolidé à une date (/consult/legiPart)
        elif name == "recuperer_texte_a_date":
            text_id = arguments.get("text_id", "").strip()
            date_str = (arguments.get("date") or datetime.now(timezone.utc).strftime("%Y-%m-%d")).strip()
            article_num = (arguments.get("article_num") or "").strip()
            max_articles = int(arguments.get("max_articles") or 400)
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                return [TextContent(type="text", text=f"❌ Erreur: date '{date_str}' invalide, format attendu YYYY-MM-DD.")]
            result = await make_api_request("/consult/legiPart", {"textId": text_id, "date": date_str})
            if isinstance(result, dict) and "error" in result:
                return [TextContent(type="text", text=f"❌ Erreur: {result['error']}")]
            if not result or not (result.get("articles") or result.get("sections")):
                return [TextContent(type="text", text=f"❌ Texte `{text_id}` introuvable ou vide au {date_str}.")]
            base = "codes" if (result.get("nature") or "").upper() == "CODE" else "loda"
            titre = result.get("title") or text_id
            entete = [f"# {titre} (`{text_id}`), version au {date_str}\n"]
            meta = []
            if result.get("etat"):
                meta.append(f"état du texte : {result['etat']}")
            d1, d2 = to_date(result.get("dateDebutVersion")), to_date(result.get("dateFinVersion"))
            if d1 or d2:
                meta.append(f"version du {format_date(d1)} au {format_date(d2)}")
            if meta:
                entete.append(f"*{' ; '.join(meta)}*\n")
            articles = list(walk_text_articles(result))

            if article_num:
                cible = _norm_num(article_num)
                trouves = [(pa, a) for pa, a in articles if _norm_num(a.get("num")) == cible]
                if not trouves:
                    proches = sorted({a.get("num") for _, a in articles
                                      if a.get("num") and _norm_num(a.get("num")).startswith(cible.split("-")[0])})[:15]
                    return [TextContent(type="text", text="\n".join(entete + [
                        f"❌ Pas d'article {article_num} dans cette version du texte "
                        f"({len(articles)} articles)." + (f" Numéros voisins : {', '.join(proches)}." if proches else "")]))]
                lines = entete
                for pa, a in trouves:
                    lines.append(f"## Article {a.get('num')} : `{a.get('id')}`\n")
                    if any(pa):
                        lines.append(f"**Emplacement**: {' > '.join(x for x in pa if x)}")
                    lines.append(f"**État**: {a.get('etat', '?')}")
                    lines.append(f"**Version**: du {format_date(to_date(a.get('dateDebut')))} au {format_date(to_date(a.get('dateFin')))}")
                    lines.append(f"**🔗 Légifrance**: https://www.legifrance.gouv.fr/{base}/article_lc/{a.get('id')}/{date_str}\n")
                    lines.append(clean_html(a.get("content") or "") or "*Texte non disponible*")
                    if a.get("nota"):
                        lines.append("\n**Nota**: " + clean_html(a["nota"]))
                    lines.append("")
                lines.append("recuperer_article_a_date donne la frise de toutes les versions de l'article.")
                return [TextContent(type="text", text="\n".join(lines))]

            lines = entete + [f"## Articles ({len(articles)})\n"]
            last_path: Tuple[str, ...] = ()
            for i, (pa, a) in enumerate(articles):
                if i >= max_articles:
                    lines.append(f"\n… {len(articles) - max_articles} autres articles (augmenter max_articles, ou donner article_num).")
                    break
                if pa != last_path:
                    commun = 0
                    while commun < min(len(pa), len(last_path)) and pa[commun] == last_path[commun]:
                        commun += 1
                    for depth in range(commun, len(pa)):
                        if pa[depth]:
                            lines.append(f"{'  ' * depth}- **{pa[depth]}**")
                    last_path = pa
                lines.append(f"{'  ' * len(pa)}- art. {a.get('num') or '?'} : `{a.get('id')}` ({a.get('etat', '')})")
            return [TextContent(type="text", text="\n".join(lines))]

        # Concordances : anciens et nouveaux numéros d'un article
        elif name == "recuperer_concordances_article":
            article_id = arguments.get("article_id", "").strip()
            date_str = (arguments.get("date") or datetime.now(timezone.utc).strftime("%Y-%m-%d")).strip()
            if not article_id:
                return [TextContent(type="text", text="❌ Erreur: article_id est requis.")]
            article_result = await make_api_request("/consult/getArticle", {"id": article_id})
            if isinstance(article_result, dict) and "error" in article_result:
                return [TextContent(type="text", text=f"❌ Erreur: {article_result['error']}")]
            article = (article_result or {}).get("article") or {}
            if not article:
                return [TextContent(type="text", text=f"❌ Article `{article_id}` introuvable sur Légifrance.")]
            lines = [f"# Concordances de l'article {article.get('num', '')} (`{article_id}`)\n"]

            def _article_list(title: str, items: Any) -> None:
                lines.append(f"## {title}\n")
                if not items:
                    lines.append("- aucun")
                for it in items or []:
                    periode = f"{format_date(to_date(it.get('dateDebut')))} → {format_date(to_date(it.get('dateFin')))}"
                    lines.append(f"- {it.get('name') or it.get('id')} — `{it.get('id')}` — {periode}"
                                 + (f" — {it['nature']}" if it.get('nature') else ""))
                lines.append("")

            conc = await make_api_request("/consult/concordanceLinksArticle", {"articleId": article_id})
            if isinstance(conc, dict) and "error" in conc:
                lines.append(f"⚠️ Concordances indisponibles : {conc['error']}\n")
            else:
                _article_list("Anciens articles (avant renumérotation ou transfert)", conc.get("oldTexts"))
                _article_list("Nouveaux articles (après renumérotation ou transfert)", conc.get("newTexts"))
            if article.get("cid") and article.get("cidTexte") and article.get("num"):
                same = await make_api_request("/consult/sameNumArticle", {
                    "articleCid": article["cid"], "textCid": article["cidTexte"],
                    "articleNum": article["num"], "date": date_str})
                memes = [] if (isinstance(same, dict) and "error" in same) else \
                    (same.get("oldTexts") or []) + (same.get("newTexts") or [])
                if memes:
                    _article_list("Autres articles ayant porté le même numéro", memes)
            lines += _format_links("Liens de concordance portés par l'article", article.get("lienConcordes"))
            return [TextContent(type="text", text="\n".join(lines))]

        # Recherche dans les codes
        elif name == "rechercher_code":
            code_name = arguments.get("code_name")
            search = arguments.get("search")
            champ = arguments.get("champ", "ALL")
            type_recherche = arguments.get("type_recherche", "TOUS_LES_MOTS_DANS_UN_CHAMP")
            type_recherche = TYPES_RECHERCHE_ALIASES.get(type_recherche, type_recherche)
            sort = arguments.get("sort", "PERTINENCE")
            max_results = arguments.get("max_results", 10)
            
            if code_name not in CODES_JURIDIQUES:
                available = ", ".join(CODES_JURIDIQUES.keys())
                return [TextContent(
                    type="text",
                    text=f"❌ Code inconnu: '{code_name}'\n\nCodes disponibles: {available}"
                )]
            
            # Construire la requête selon la structure exacte de l'API
            request_data = {
                "fond": "CODE_DATE",
                "recherche": {
                    "champs": [
                        {
                            "typeChamp": champ,
                            "criteres": [
                                {
                                    "typeRecherche": type_recherche,
                                    "valeur": search,
                                    "operateur": "ET"
                                }
                            ],
                            "operateur": "ET"
                        }
                    ],
                    "filtres": [
                        {
                            "facette": "NOM_CODE",
                            "valeurs": [code_name]
                        }
                    ],
                    "pageNumber": 1,
                    "pageSize": min(max_results, 100),
                    "operateur": "ET",
                    "sort": sort,
                    "typePagination": "ARTICLE"
                }
            }
            
            if arguments.get("date_version"):
                try:
                    date_version = datetime.strptime(arguments["date_version"], "%Y-%m-%d")
                except ValueError:
                    return [TextContent(
                        type="text",
                        text=f"❌ Erreur: date_version '{arguments['date_version']}' invalide, format attendu YYYY-MM-DD."
                    )]
                request_data["recherche"]["filtres"].append({
                    "facette": "DATE_VERSION",
                    "singleDate": int(date_version.replace(tzinfo=timezone.utc).timestamp() * 1000)
                })
            
            result = await make_api_request("/search", request_data)
            
        # Recherche dans les textes légaux (LODA)
        elif name == "rechercher_dans_texte_legal":
            search = arguments.get("search")
            text_id = arguments.get("text_id", "")
            champ = arguments.get("champ", "ALL")
            type_recherche = arguments.get("type_recherche", "TOUS_LES_MOTS_DANS_UN_CHAMP")
            type_recherche = TYPES_RECHERCHE_ALIASES.get(type_recherche, type_recherche)
            sort = arguments.get("sort", "PERTINENCE")
            max_results = arguments.get("max_results", 10)
            
            request_data = {
                "fond": "LODA_DATE",
                "recherche": {
                    "champs": [
                        {
                            "typeChamp": champ,
                            "criteres": [
                                {
                                    "typeRecherche": type_recherche,
                                    "valeur": search,
                                    "operateur": "ET"
                                }
                            ],
                            "operateur": "ET"
                        }
                    ],
                    "pageNumber": 1,
                    "pageSize": min(max_results, 100),
                    "operateur": "ET",
                    "sort": sort,
                    "typePagination": "DEFAUT"
                }
            }
            
            # Restreindre à un texte : la facette « TEXT_ID » n'existe pas dans l'API
            # (erreur 500). Le numéro du texte se cherche dans le champ NUM, en
            # recherche exacte, combiné en ET avec le critère principal.
            if text_id:
                text_id = text_id.strip()
                if text_id.upper().startswith("LEGITEXT") and champ == "NUM_ARTICLE":
                    # Article en vigueur d'un texte, par son numéro (sans recherche)
                    result = await make_api_request("/consult/getArticleWithIdAndNum",
                                                    {"id": text_id, "num": search})
                    if isinstance(result, dict) and "error" in result:
                        return [TextContent(type="text", text=f"❌ Erreur: {result['error']}")]
                    if not (result or {}).get("article"):
                        return [TextContent(type="text", text=(
                            f"❌ Aucun article {search} en vigueur dans `{text_id}` (l'API ne trouve pas "
                            f"les articles en vigueur différée ni les articles abrogés : utiliser alors "
                            f"recuperer_texte_a_date avec une date)."))]
                    return [TextContent(type="text", text=format_article_response(result))]
                if text_id.upper().startswith(("LEGITEXT", "JORFTEXT")):
                    return [TextContent(
                        type="text",
                        text=(f"❌ Avec un identifiant {text_id[:8]}, text_id ne sert qu'avec champ=\"NUM_ARTICLE\" "
                              f"(article en vigueur ; recuperer_texte_a_date pour une autre date). Pour une recherche "
                              f"par mots, donne le numéro du texte (ex. \"89-462\" pour la loi du 6 juillet 1989).")
                    )]
                request_data["recherche"]["champs"].insert(0, {
                    "typeChamp": "NUM",
                    "criteres": [
                        {
                            "typeRecherche": "EXACTE",
                            "valeur": text_id,
                            "operateur": "ET"
                        }
                    ],
                    "operateur": "ET"
                })
            
            result = await make_api_request("/search", request_data)
            
        # Recherche dans le Journal Officiel
        elif name == "recherche_journal_officiel":
            search = arguments.get("search")
            champ = arguments.get("champ", "ALL")
            type_recherche = arguments.get("type_recherche", "TOUS_LES_MOTS_DANS_UN_CHAMP")
            type_recherche = TYPES_RECHERCHE_ALIASES.get(type_recherche, type_recherche)
            sort = arguments.get("sort", "PERTINENCE")
            max_results = arguments.get("max_results", 5)
            
            request_data = {
                "fond": "JORF",
                "recherche": {
                    "champs": [
                        {
                            "typeChamp": champ,
                            "criteres": [
                                {
                                    "typeRecherche": type_recherche,
                                    "valeur": search,
                                    "operateur": "ET"
                                }
                            ],
                            "operateur": "ET"
                        }
                    ],
                    "pageNumber": 1,
                    "pageSize": min(max_results, 100),
                    "operateur": "ET",
                    "sort": sort,
                    "typePagination": "DEFAUT"
                }
            }
            
            # Ajouter les filtres si fournis
            filtres = []
            if arguments.get("emetteurs"):
                filtres.append({
                    "facette": "EMETTEUR",
                    "valeurs": arguments["emetteurs"]
                })
            if arguments.get("text_types"):
                filtres.append({
                    "facette": "NATURE",
                    "valeurs": arguments["text_types"]
                })
            if arguments.get("date_publication"):
                dates = arguments["date_publication"]
                if len(dates) == 2:
                    # Format de l'API : {"facette": ..., "dates": {"start": ..., "end": ...}}
                    filtres.append({
                        "facette": JORF_DATE_FACET,
                        "dates": {"start": dates[0], "end": dates[1]}
                    })
            
            if filtres:
                request_data["recherche"]["filtres"] = filtres
            
            result = await make_api_request("/search", request_data)
            
        else:
            return [TextContent(type="text", text=f"❌ Outil inconnu: {name}")]
        
        # Gestion des erreurs
        if isinstance(result, dict) and "error" in result:
            error_text = f"❌ Erreur: {result['error']}"
            return [TextContent(type="text", text=error_text)]
        
        # Formatage du résultat : liste lisible pour les recherches, sauf format_markdown=false
        if (isinstance(result, dict) and "results" in result
                and arguments.get("format_markdown", True)):
            return [TextContent(type="text", text=format_search_response(result))]
        result_text = json.dumps(result, indent=2, ensure_ascii=False)
        
        # Ajouter un rappel sur les liens officiels pour les résultats de recherche
        if "results" in result or "hits" in str(result):
            result_text += "\n\n🔗 N'oubliez pas de mentionner les liens officiels Légifrance dans votre réponse."
            result_text += "\n💡 Utilisez 'recuperer_article(article_id)' pour obtenir le texte complet d'un article identifié."
        
        return [TextContent(type="text", text=result_text)]
        
    except Exception as e:
        error_message = f"❌ Erreur lors de l'exécution de {name}: {str(e)}"
        logger.error(error_message, exc_info=True)
        return [TextContent(type="text", text=error_message)]


# ============================================================================
# POINT D'ENTRÉE PRINCIPAL
# ============================================================================

async def main():
    """Point d'entrée principal du serveur MCP."""
    import mcp.server.stdio
    try:
        logger.info("🚀 Démarrage du serveur MCP Légifrance...")
        logger.info(f"URL de base: {BASE_URL}")
        logger.info(f"URL OAuth: {OAUTH_URL}")
        logger.info("Authentification: OAuth 2.0 avec PISTE")
        
        async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
            await server.run(
                read_stream,
                write_stream,
                server.create_initialization_options(),
            )
    except Exception as e:
        logger.error(f"❌ Erreur fatale lors de l'exécution du serveur: {str(e)}")
        raise


if __name__ == "__main__":
    asyncio.run(main())