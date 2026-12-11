#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Serveur MCP pour l'accès à Judilibre
-------------------------------------
Facilite l'accès aux décisions de justice françaises via l'API Judilibre
en utilisant le protocole Model Context Protocol (MCP).

API: https://api.piste.gouv.fr/cassation/judilibre/v1.0
Documentation: https://github.com/Cour-de-cassation/judilibre-search

Auteur: Amaury Fouret
Date: Novembre 2025
"""

import os
import json
import logging
import asyncio
from typing import Any, Dict, Optional, List, Sequence
from functools import wraps
from datetime import datetime

import requests
from dotenv import load_dotenv
from mcp.server import Server
from mcp.types import Tool, TextContent

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("judilibre_mcp")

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
API_KEY = os.getenv('JUDILIBRE_API_KEY')
BASE_URL = "https://api.piste.gouv.fr/cassation/judilibre/v1.0"

# Seuls points d'accès appelés, URL complètes et fixes (aucune URL n'est construite)
URLS_API = {
    "/search": "https://api.piste.gouv.fr/cassation/judilibre/v1.0/search",
    "/decision": "https://api.piste.gouv.fr/cassation/judilibre/v1.0/decision",
    "/export": "https://api.piste.gouv.fr/cassation/judilibre/v1.0/export",
    "/taxonomy": "https://api.piste.gouv.fr/cassation/judilibre/v1.0/taxonomy",
    "/stats": "https://api.piste.gouv.fr/cassation/judilibre/v1.0/stats",
}

HEADERS = {
    "accept": "application/json",
    "Content-Type": "application/json"
}

# Ajouter l'API key dans les headers si elle existe
if API_KEY:
    HEADERS["KeyId"] = API_KEY
    logger.info("API Key configurée pour un accès avancé")
else:
    raise ValueError("La variable d'environnement JUDILIBRE_API_KEY doit être définie")

# Création du serveur MCP
server = Server("judilibre")

# Utilitaires
def clean_dict(d: dict) -> dict:
    """
    Supprime les clés dont la valeur est None pour optimiser les requêtes API.
    
    Args:
        d (dict): Dictionnaire à nettoyer
        
    Returns:
        dict: Dictionnaire sans les valeurs None
    """
    return {k: v for k, v in d.items() if v is not None}


def as_list(value: Any) -> Optional[List[str]]:
    """
    Accepte une liste ou une chaîne (« a,b » ou « a ») et renvoie une liste.

    L'API Judilibre attend des tableaux (paramètre répété : keys=year&keys=jurisdiction).
    Une chaîne « jurisdiction,year » passée telle quelle renvoie une erreur 400.
    """
    if value is None:
        return None
    if isinstance(value, str):
        items = [v.strip() for v in value.split(",")]
        return [v for v in items if v] or None
    if isinstance(value, (list, tuple)):
        return [str(v).strip() for v in value if str(v).strip()] or None
    return [str(value)]


# Codes des chambres de la Cour de cassation (GET /taxonomy?id=chamber&context_value=cc) :
# pl (assemblée plénière), mi (chambre mixte), civ1, civ2, civ3, comm, soc, cr,
# creun (chambres réunies), ordo (première présidence), allciv (toutes les chambres
# civiles), other (autre, dont certains avis). Les chambres des cours d'appel ont
# leurs propres codes (context_value=ca).
# Alias courants refusés par l'API (erreur 400), corrigés avant l'envoi.
CHAMBER_ALIASES = {"crim": "cr", "com": "comm", "ap": "pl", "cm": "mi"}
CHAMBER_CODES = ["pl", "mi", "civ1", "civ2", "civ3", "comm", "soc", "cr",
                 "creun", "ordo", "allciv", "other"]
CHAMBER_SCHEMA = {"type": "array", "items": {"type": "string",
                  "enum": CHAMBER_CODES + list(CHAMBER_ALIASES)}}
# Valeurs réelles de « field » (GET /taxonomy?id=field) ; le swagger annonce
# « sommaire » et « titrage », que l'API refuse (erreur 400)
FIELD_CODES = ["text", "introduction", "expose", "moyens", "motivations", "dispositif",
               "annexes", "visa", "summary", "themes"]
# Valeurs réelles de « keys » pour /stats (message d'erreur de l'API), sans « themes » :
# l'API l'annonce mais répond 500
STATS_KEYS = ["jurisdiction", "source", "location", "year", "month", "chamber", "formation",
              "solution", "type", "nac", "publication", "filetype"]


def normalize_chambers(value: Any) -> Optional[List[str]]:
    """Normalise le filtre de chambre (liste ou chaîne) et corrige les alias courants."""
    chambers = as_list(value)
    if chambers is None:
        return None
    return [CHAMBER_ALIASES.get(c.lower(), c) for c in chambers]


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

            # Réinitialisation du compteur si la période est écoulée
            if (now - last_reset).total_seconds() > period:
                calls_made = 0
                last_reset = now

            # Si la limite est atteinte, attendre la fin de la période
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


async def make_api_request(endpoint: str, params: Dict) -> Dict:
    """
    Fonction générique pour effectuer des requêtes API GET avec gestion d'erreurs.
    
    Args:
        endpoint (str): Point de terminaison de l'API (ex: '/search', '/decision')
        params (Dict): Paramètres de la requête
    
    Returns:
        Dict: Résultat de la requête ou message d'erreur
    """
    try:
        url = URLS_API.get(endpoint)
        if url is None:
            return {"error": f"Point d'accès non autorisé : {endpoint}"}
        
        # Nettoyer les paramètres (supprimer les None)
        clean_params = clean_dict(params)
        
        # Convertir les types pour l'API
        for key, value in list(clean_params.items()):
            if isinstance(value, list):
                # Laisser les listes : requests répète le paramètre (chamber=pl&chamber=mi),
                # format attendu par l'API Judilibre
                clean_params[key] = [str(v) for v in value]
            elif isinstance(value, bool):
                # Convertir les booléens en chaînes minuscules (true/false)
                # L'API Judilibre attend "true" et "false" en minuscules
                clean_params[key] = "true" if value else "false"
        
        logger.info(f"Requête GET vers {endpoint} avec paramètres: {json.dumps(clean_params, ensure_ascii=False)}")
        
        # Requête GET (pas POST comme Legifrance)
        res = requests.get(
            url,
            headers=HEADERS,
            params=clean_params,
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
            return {"error": f"Requête invalide (400). Détails: {response_body[:500]}"}
        elif res.status_code == 401:
            return {"error": "Authentification requise. Veuillez fournir une API key valide."}
        elif res.status_code == 403:
            return {"error": "Accès refusé. Permissions insuffisantes."}
        elif res.status_code == 404:
            return {"error": f"Ressource non trouvée (404). Détails: {response_body[:500]}"}
        elif res.status_code == 416:
            return {"error": "Plage de résultats invalide. Le numéro de page est probablement trop élevé."}
        elif res.status_code == 423:
            return {"error": "Accès bloqué suite à une activité suspecte. Attendez avant de réessayer."}
        elif res.status_code == 429:
            return {"error": "Limite de requêtes dépassée. Attendez quelques instants avant de réessayer."}
        elif res.status_code == 500:
            return {"error": f"Erreur serveur de l'API Judilibre (500). Détails: {response_body[:500]}"}
        else:
            return {"error": f"Erreur HTTP {res.status_code}: {response_body[:500]}"}
            
    except requests.exceptions.Timeout:
        logger.error("Timeout de la requête API")
        return {"error": "La requête a pris trop de temps. Réessayez avec moins de résultats."}
        
    except requests.exceptions.RequestException as e:
        logger.error("Erreur de connexion à l'API", exc_info=True)
        return {"error": f"Erreur de connexion à l'API: {str(e)}"}
        
    except Exception as e:
        logger.error(f"Erreur inattendue: {str(e)}", exc_info=True)
        return {"error": f"Erreur inattendue: {str(e)}"}


# Libellés des zones du texte intégral (champ « zones » de l'API)
ZONE_LABELS = {
    "introduction": "Introduction",
    "expose": "Exposé du litige",
    "moyens": "Moyens",
    "motivations": "Motivation",
    "dispositif": "Dispositif",
    "annexes": "Annexes",
}

# Champs déjà rendus, ou internes, que la section « Autres champs » ne répète pas
RENDERED_FIELDS = {
    "id", "number", "numbers", "ecli", "decision_date", "decision_datetime",
    "jurisdiction", "location", "chamber", "formation", "type", "solution",
    "solution_alt", "publication", "particularInterest", "bulletin", "nac",
    "portalis", "source", "update_date", "update_datetime", "summary", "themes",
    "titlesAndSummaries", "visa", "rapprochements", "contested", "forward",
    "timeline", "files", "highlights", "score", "text", "zones",
    "text_highlight", "partial", "to_be_deleted",
}

TEXT_LIMIT = 50000

# Types de documents associés (GET /taxonomy?id=filetype)
FILE_TYPE_LABELS = {
    "prep_rapp": "Rapport du rapporteur",
    "prep_avis": "Avis de l'avocat général",
    "prep_oral": "Avis oral de l'avocat général",
    "comm_comm": "Communiqué",
    "comm_note": "Note explicative",
    "comm_nora": "Notice au rapport annuel",
    "comm_lett": "Lettre de chambre",
    "comm_trad": "Arrêt traduit",
}


def _fmt_value(value: Any) -> str:
    """Rend une valeur simple, une liste ou un objet sur une ligne."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "oui" if value else "non"
    if isinstance(value, list):
        return ", ".join(_fmt_value(v) for v in value if v not in (None, "", [], {}))
    if isinstance(value, dict):
        return _fmt_item(value)
    return str(value)


def _fmt_item(item: Any) -> str:
    """
    Rend un élément de liste (visa, rapprochement, décision attaquée, étape de la
    chronologie, document associé) sur une ligne, sans perdre de champ.
    """
    if not isinstance(item, dict):
        return _fmt_value(item)
    item = dict(item)
    # Document associé (fileLink) : libellé du type, et l'URL publique d'abord
    if item.get("type") in FILE_TYPE_LABELS:
        item["type"] = FILE_TYPE_LABELS[item["type"]]
    if item.get("rawUrl"):
        item["url"] = item.pop("rawUrl")
    # Décision liée (decisionLink) : signaler un pourvoi en cours, une publication
    # par extraits, et abréger le contenu des décisions hors base
    if item.get("ongoing") is True:
        item["ongoing"] = "pas encore rendue (pourvoi en cours)"
    if item.get("partial") is True:
        item["partial"] = "publiée par extraits"
    content = item.get("content")
    if isinstance(content, str) and len(content) > 300:
        item["content"] = content[:300] + "…"
    preferred = ["title", "name", "label", "type", "jurisdiction", "chamber", "location",
                 "date", "number", "solution", "description", "id", "url"]
    parts = []
    for key in preferred:
        val = item.get(key)
        if val in (None, "", [], {}):
            continue
        if key == "id":
            parts.append(f"ID {val}")
        elif key == "url":
            parts.append(f"<{val}>")
        else:
            parts.append(_fmt_value(val))
    for key, val in item.items():
        if key in preferred or val in (None, "", [], {}):
            continue
        parts.append(f"{key} : {_fmt_value(val)}")
    return " — ".join(parts) if parts else json.dumps(item, ensure_ascii=False)


def _add_list_section(lines: List[str], title: str, items: Any) -> None:
    if not items:
        return
    if not isinstance(items, list):
        items = [items]
    lines.append(f"### {title}")
    for item in items:
        rendered = _fmt_item(item)
        if rendered:
            lines.append(f"- {rendered}")
    lines.append("")


def format_text_with_zones(text: str, zones: Any) -> str:
    """
    Découpe le texte intégral selon les zones de l'API (introduction, exposé du
    litige, moyens, motivation, dispositif, annexes). Le texte hors zone est
    conservé : rien n'est perdu si les zones sont incomplètes ou absentes.
    """
    segments = []
    if isinstance(zones, dict):
        for zone, spans in zones.items():
            if isinstance(spans, dict):
                spans = [spans]
            if not isinstance(spans, list):
                continue
            for span in spans:
                if not isinstance(span, dict):
                    continue
                start, end = span.get("start"), span.get("end")
                if isinstance(end, int):
                    end = min(end, len(text))  # l'API donne parfois end = len(text) + 1
                if isinstance(start, int) and isinstance(end, int) and 0 <= start < end:
                    segments.append((start, end, ZONE_LABELS.get(zone, zone)))
    if not segments:
        return text
    segments.sort()
    out = []
    pos = 0
    for start, end, label in segments:
        if start < pos:  # zones qui se chevauchent : on garde l'ordre du texte
            start = pos
        if start >= end:
            continue
        if start > pos and text[pos:start].strip():
            out.append(text[pos:start].strip())
        out.append(f"#### {label}\n\n{text[start:end].strip()}")
        pos = end
    if pos < len(text) and text[pos:].strip():
        out.append(text[pos:].strip())
    return "\n\n".join(out)


def format_decision_markdown(decision: Dict[str, Any]) -> str:
    """
    Formatte une décision en Markdown.

    Rend tous les champs de la réponse : métadonnées, sommaires et titrages, visa,
    rapprochements, décision attaquée, chronologie de l'affaire, documents associés
    (rapport du conseiller, avis de l'avocat général…) et texte intégral découpé
    selon ses zones. Les champs inconnus sont repris dans « Autres champs ».
    """
    lines = []

    numbers = decision.get('numbers') or []
    title_number = decision.get('number') or (numbers[0] if numbers else 'N/A')
    lines.append(f"## Décision {title_number}")
    lines.append("")

    # Informations de base
    lines.append("### Informations")
    info = [
        ("ID", decision.get('id')),
        ("Numéro(s)", numbers if len(numbers) > 1 else None),
        ("ECLI", decision.get('ecli')),
        ("Date", decision.get('decision_date')),
        ("Juridiction", decision.get('jurisdiction')),
        ("Siège", decision.get('location')),
        ("Chambre", decision.get('chamber')),
        ("Formation", decision.get('formation')),
        ("Type", decision.get('type')),
        ("Solution", decision.get('solution')),
        ("Solution (libellé)", decision.get('solution_alt')),
        ("Publication", decision.get('publication')),
        ("Bulletin", decision.get('bulletin')),
        ("Intérêt particulier", decision.get('particularInterest')),
        ("Publiée par extraits", True if decision.get('partial') else None),
        ("NAC", decision.get('nac')),
        ("Portalis", decision.get('portalis')),
        ("Source", decision.get('source')),
        ("Mise à jour", decision.get('update_date')),
    ]
    for label, value in info:
        rendered = _fmt_value(value)
        if rendered:
            lines.append(f"- **{label}**: {rendered}")
    lines.append("")

    # Sommaire
    if decision.get('summary'):
        lines.append("### Sommaire")
        lines.append(decision['summary'])
        lines.append("")

    # Titrages et sommaires (arrêts publiés) : objet ou liste d'objets
    # { titles, summary, secondaryTitles }
    tas = decision.get('titlesAndSummaries')
    if tas:
        lines.append("### Titrages et sommaires")
        for item in tas if isinstance(tas, list) else [tas]:
            if isinstance(item, dict):
                titles = item.get('titles') or item.get('title')
                for title in titles if isinstance(titles, list) else [titles]:
                    if title:
                        lines.append(f"**{_fmt_value(title)}**")
                if item.get('summary'):
                    lines.append(_fmt_value(item['summary']))
                secondary = item.get('secondaryTitles')
                if secondary:
                    lines.append(f"*Titres secondaires* : {_fmt_value(secondary)}")
                rest = {k: v for k, v in item.items()
                        if k not in ('titles', 'title', 'summary', 'secondaryTitles') and v}
                if rest:
                    lines.append(_fmt_item(rest))
            else:
                lines.append(_fmt_value(item))
            lines.append("")

    # Thèmes
    if decision.get('themes'):
        lines.append("### Thèmes")
        for theme in decision['themes']:
            lines.append(f"- {_fmt_value(theme)}")
        lines.append("")

    _add_list_section(lines, "Textes appliqués (visa)", decision.get('visa'))
    _add_list_section(lines, "Rapprochements de jurisprudence", decision.get('rapprochements'))
    _add_list_section(lines, "Décision attaquée", decision.get('contested'))
    _add_list_section(lines, "Décision de renvoi ou suite", decision.get('forward'))
    _add_list_section(lines, "Chronologie de l'affaire", decision.get('timeline'))
    _add_list_section(lines, "Documents associés (rapport, avis, communiqué…)", decision.get('files'))

    # Extraits pertinents (pour les résultats de recherche)
    if decision.get('highlights'):
        lines.append("### Extraits pertinents")
        for field_name, excerpts in decision['highlights'].items():
            if excerpts:
                lines.append(f"**{field_name}**:")
                for excerpt in excerpts[:3]:
                    lines.append(f"> {excerpt}")
        lines.append("")

    # Autres champs, pour ne rien omettre
    others = {k: v for k, v in decision.items()
              if k not in RENDERED_FIELDS and v not in (None, "", [], {}, False)}
    if others:
        lines.append("### Autres champs")
        for key, value in others.items():
            lines.append(f"- **{key}**: {_fmt_value(value)}")
        lines.append("")

    # Score de pertinence
    if decision.get('score'):
        lines.append(f"*Score de pertinence: {decision['score']:.2f}*")
        lines.append("")

    # Passages correspondant à la requête (get_decision avec query) : text_highlight
    # répète tout le texte avec des balises <em>, on n'en garde que les passages
    highlighted = decision.get('text_highlight')
    raw_text = decision.get('text') or ''
    if not highlighted and "<em>" in raw_text:
        highlighted = raw_text
    if isinstance(highlighted, str) and "<em>" in highlighted:
        lines.append("### Passages correspondant à la requête")
        seen = 0
        pos = 0
        while seen < 10:
            i = highlighted.find("<em>", pos)
            if i < 0:
                break
            j = highlighted.find("</em>", i)
            j = len(highlighted) if j < 0 else j + 5
            start, end = max(0, i - 200), min(len(highlighted), j + 200)
            snippet = " ".join(highlighted[start:end].split())
            lines.append(f"> …{snippet}…")
            seen += 1
            pos = end
        lines.append("")

    # Texte intégral, découpé selon ses zones
    if decision.get('text'):
        lines.append("### Texte intégral")
        lines.append("")
        plain = decision['text'].replace("<em>", "").replace("</em>", "")
        body = format_text_with_zones(plain, decision.get('zones'))
        if len(body) > TEXT_LIMIT:
            body = body[:TEXT_LIMIT] + "\n\n[...texte tronqué ; format_markdown=false donne le texte complet...]"
        lines.append(body)

    return "\n".join(lines)


def _format_result_item(lines: List[str], idx: int, decision: Dict[str, Any]) -> None:
    """Rend un résultat de recherche ou d'export (version courte d'une décision)."""
    lines.append(f"### {idx}. {decision.get('number', 'N/A')} - {decision.get('decision_date', 'N/A')}")
    lines.append("")
    lines.append(f"- **ID**: {decision.get('id')}")
    numbers = decision.get('numbers') or []
    if len(numbers) > 1:
        lines.append(f"- **Numéros**: {_fmt_value(numbers)}")
    for label, key in (("Juridiction", "jurisdiction"), ("Siège", "location"),
                       ("Chambre", "chamber"), ("Formation", "formation"),
                       ("Type", "type"), ("Solution", "solution"),
                       ("Publication", "publication")):
        rendered = _fmt_value(decision.get(key))
        if rendered:
            lines.append(f"- **{label}**: {rendered}")
    if decision.get('particularInterest'):
        lines.append("- **Intérêt particulier**: oui")
    if decision.get('files'):
        kinds = [FILE_TYPE_LABELS.get(f.get('type'), f.get('name') or f.get('type'))
                 for f in decision['files'] if isinstance(f, dict)]
        if kinds:
            lines.append(f"- **Documents associés**: {', '.join(k for k in kinds if k)}")
    
    if decision.get('summary'):
        summary = decision['summary'][:200] + "..." if len(decision['summary']) > 200 else decision['summary']
        lines.append(f"- **Sommaire**: {summary}")
    
    if decision.get('score'):
        lines.append(f"- **Pertinence**: {decision['score']:.2f}")
    
    # Extraits
    if decision.get('highlights'):
        lines.append("")
        lines.append("**Extraits**:")
        for field_name, excerpts in decision['highlights'].items():
            if excerpts and excerpts[0]:
                lines.append(f"> {excerpts[0][:200]}...")
                break
    
    lines.append("")
    lines.append("---")
    lines.append("")


def format_search_results(data: Dict[str, Any]) -> str:
    """Formatte les résultats de recherche en Markdown."""
    lines = []
    
    lines.append("# Résultats de recherche Judilibre")
    lines.append("")
    lines.append(f"**Total**: {data.get('total', 0)} décisions")
    lines.append(f"**Page**: {data.get('page', 0) + 1}")
    lines.append(f"**Résultats par page**: {data.get('page_size', 0)}")
    lines.append(f"**Temps de recherche**: {data.get('took', 0)}ms")
    lines.append("")
    if data.get('relaxed'):
        lines.append("⚠️ **Recherche élargie** : la requête exacte ne donnait aucun résultat, "
                     "l'API a relancé automatiquement une recherche plus lâche. "
                     "Ces décisions ne contiennent pas forcément tous les termes demandés.")
        lines.append("")
    
    results = data.get('results', [])
    if not results:
        lines.append("Aucun résultat trouvé.")
        return "\n".join(lines)
    
    lines.append(f"## {len(results)} décisions trouvées")
    lines.append("")
    
    for idx, decision in enumerate(results, 1):
        _format_result_item(lines, idx, decision)
    
    # Info de pagination
    if data.get('next_page'):
        page = data.get('page', 0)
        lines.append(f"*Pour voir plus de résultats, utilisez page={page + 1}*")
    
    return "\n".join(lines)


def format_export_results(data: Dict[str, Any]) -> str:
    """Formatte un lot de l'export (liste de décisions sans requête) en Markdown."""
    lines = ["# Liste de décisions Judilibre (export)", ""]
    lines.append(f"**Total**: {data.get('total', 0)} décisions")
    lines.append(f"**Lot**: {data.get('batch', 0)} (taille {data.get('batch_size', 0)})")
    lines.append("")
    results = data.get('results', [])
    if not results:
        lines.append("Aucune décision.")
        return "\n".join(lines)
    for idx, decision in enumerate(results, 1):
        _format_result_item(lines, idx, decision)
    if data.get('next_batch'):
        lines.append(f"*Lot suivant : batch={data.get('batch', 0) + 1}*")
    return "\n".join(lines)


@server.list_tools()
async def list_tools() -> List[Tool]:
    """Liste tous les outils disponibles dans ce serveur MCP."""
    return [
        Tool(
            name="judilibre_search",
            description="""
            Recherche des décisions de justice dans la base Judilibre (Cour de cassation, cours d'appel,
            tribunaux judiciaires).
            
            Paramètres principaux:
                - query: Texte de recherche, obligatoire : sans query, la recherche renvoie 0 résultat
                  (ex: "contrat de travail", "expropriation", ou un numéro de pourvoi "22-16.116").
                  Des guillemets droits forment une expression exacte et rendent les autres mots obligatoires.
                - operator: Combinaison des mots ("or" par défaut, "and", "exact").
                  Avec sort="date", utiliser "and" : en "or", le tri par date renvoie les dernières décisions sans rapport avec la requête.
                - field: Zones ou champs ciblés : "summary" (sommaire), "themes" (titrage), "visa", "text",
                  "introduction", "expose", "moyens", "motivations", "dispositif", "annexes".
                  Par défaut, tout le texte, sans sommaire ni titrage. field=["summary"] limite la recherche
                  aux sommaires des arrêts publiés.
                - chamber: Chambre(s). Cour de cassation : "pl" (assemblée plénière), "mi" (chambre mixte),
                  "civ1", "civ2", "civ3", "comm", "soc", "cr" (criminelle), "creun" (chambres réunies),
                  "ordo" (première présidence), "allciv" (toutes les chambres civiles), "other" (dont certains avis).
                  Pour lister des décisions sans requête (tous les arrêts de chambre mixte d'une période),
                  utiliser judilibre_export.
                - jurisdiction: Juridiction(s) ("cc", "ca", "tj" ; liste : judilibre_get_taxonomy id="jurisdiction").
                  Sans jurisdiction, seule la Cour de cassation est interrogée.
                - location: Siège, avec jurisdiction (ex: jurisdiction=["ca"], location=["ca_paris"] ; tribunal judiciaire : "tj33063")
                - date_start: Date de début (format: YYYY-MM-DD)
                - date_end: Date de fin (format: YYYY-MM-DD)
                - publication: Niveau de publication (ex: ["b", "r"])
                - solution: Type de solution (ex: ["cassation", "rejet"])
                - with_file_of_type: ignoré par l'API sur /search (même total avec ou sans) ; utiliser judilibre_export,
                  qui l'applique. Valeurs : ("prep_rapp" rapport,
                  "prep_avis" avis de l'avocat général, "prep_oral", "comm_comm" communiqué, "comm_note" note explicative,
                  "comm_nora", "comm_lett", "comm_trad")
                - sort: Tri ("scorepub" par défaut : pertinence et publication ; "score" ; "date")
                - order: Ordre ("desc" par défaut, "asc")
                - page: Numéro de page (commence à 0 ; 10 000 résultats au plus au total)
                - page_size: Résultats par page (10 par défaut, max 50)
                - format_markdown: true pour formater en Markdown, false pour JSON brut
                
            Exemples:
                - Recherche simple: {query="contrat de travail", page_size=10}
                - Chambre sociale: {query="licenciement", chamber=["soc"], date_start="2023-01-01"}
                - Décisions publiées: {query="détention provisoire", operator="and", chamber=["cr"], publication=["b"], sort="date"}
                - Assemblée plénière et chambre mixte: {query="arrêt", chamber=["pl", "mi"], date_start="2020-01-01", sort="date"}
                - Arrêts avec rapport et avis: judilibre_export {chamber=["civ3"], with_file_of_type=["prep_rapp", "prep_avis"], order="desc"}
                - Cour d'appel de Paris: {query="clause de non-concurrence", jurisdiction=["ca"], location=["ca_paris"]}
            """,
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "field": {"type": "array", "items": {"type": "string", "enum": FIELD_CODES}},
                    "operator": {"type": "string", "enum": ["or", "and", "exact"]},
                    "type": {"type": "array", "items": {"type": "string"}},
                    "theme": {"type": "array", "items": {"type": "string"}},
                    "chamber": CHAMBER_SCHEMA,
                    "formation": {"type": "array", "items": {"type": "string"}},
                    "jurisdiction": {"type": "array", "items": {"type": "string"}},
                    "location": {"type": "array", "items": {"type": "string"}},
                    "publication": {"type": "array", "items": {"type": "string"}},
                    "solution": {"type": "array", "items": {"type": "string"}},
                    "date_start": {"type": "string"},
                    "date_end": {"type": "string"},
                    "sort": {"type": "string", "enum": ["score", "scorepub", "date"]},
                    "order": {"type": "string", "enum": ["asc", "desc"]},
                    "page": {"type": "integer", "minimum": 0},
                    "page_size": {"type": "integer", "minimum": 1, "maximum": 50},
                    "particular_interest": {"type": "boolean"},
                    "resolve_references": {"type": "boolean"},
                    "with_file_of_type": {"type": "array", "items": {"type": "string"}},
                    "format_markdown": {"type": "boolean"}
                }
            }
        ),
        Tool(
            name="judilibre_get_decision",
            description="""
            Récupère le contenu intégral d'une décision de justice par son ID.
            
            Paramètres:
                - id: Identifiant unique de la décision (obtenu via la recherche)
                - resolve_references: true pour avoir les noms complets au lieu des codes
                - query, operator: Termes à surligner dans le texte
                - format_markdown: true (défaut) pour formater en Markdown, false pour le JSON brut
                
            Retourne le texte complet découpé en zones (moyens, motivation, dispositif…), les
            métadonnées, le sommaire et les titrages, les thèmes, le visa, les rapprochements,
            la décision attaquée, la chronologie de l'affaire et les documents associés
            (rapport du conseiller, avis de l'avocat général…).
            
            Exemples:
                - {id="5fca7d162a251e6bf9c78514"}
                - {id="abc123", resolve_references=true, format_markdown=true}
            """,
            inputSchema={
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "resolve_references": {"type": "boolean"},
                    "query": {"type": "string"},
                    "operator": {"type": "string", "enum": ["or", "and", "exact"]},
                    "format_markdown": {"type": "boolean"}
                },
                "required": ["id"]
            }
        ),
        Tool(
            name="judilibre_export",
            description="""
            Liste des décisions par filtres, sans requête textuelle (point d'entrée /export).
            À utiliser pour les relevés : tous les arrêts de chambre mixte ou d'assemblée plénière
            d'une période, tous les arrêts publiés d'une chambre, tous ceux qui ont un rapport.
            judilibre_search, elle, exige une query.
            
            Paramètres:
                - chamber, formation, type, theme, jurisdiction, location, publication, solution: filtres (listes),
                  mêmes valeurs que judilibre_search ; sans jurisdiction, seule la Cour de cassation.
                - with_file_of_type: documents associés (ex: ["prep_rapp"], ["comm_comm"])
                - date_start, date_end: intervalle de dates (YYYY-MM-DD)
                - date_type: "creation" (date de la décision, défaut) ou "update" (date de mise à jour)
                - order: "asc" (défaut, chronologique) ou "desc"
                - batch: numéro du lot, à partir de 0 (0 par défaut)
                - batch_size: décisions par lot (50 par défaut, 1000 max ; 1000 décisions au plus au total)
                - abridged: true (défaut) pour les métadonnées seulement, false pour les décisions complètes
                
            Exemples:
                - Chambres mixtes depuis 2023: {chamber=["mi"], date_start="2023-01-01", order="desc"}
                - Assemblée plénière, arrêts avec rapport: {chamber=["pl"], with_file_of_type=["prep_rapp"], order="desc"}
            """,
            inputSchema={
                "type": "object",
                "properties": {
                    "type": {"type": "array", "items": {"type": "string"}},
                    "theme": {"type": "array", "items": {"type": "string"}},
                    "chamber": CHAMBER_SCHEMA,
                    "formation": {"type": "array", "items": {"type": "string"}},
                    "jurisdiction": {"type": "array", "items": {"type": "string"}},
                    "location": {"type": "array", "items": {"type": "string"}},
                    "publication": {"type": "array", "items": {"type": "string"}},
                    "solution": {"type": "array", "items": {"type": "string"}},
                    "date_start": {"type": "string"},
                    "date_end": {"type": "string"},
                    "date_type": {"type": "string", "enum": ["creation", "update"]},
                    "order": {"type": "string", "enum": ["asc", "desc"]},
                    "batch": {"type": "integer", "minimum": 0},
                    "batch_size": {"type": "integer", "minimum": 1, "maximum": 1000},
                    "abridged": {"type": "boolean"},
                    "resolve_references": {"type": "boolean"},
                    "with_file_of_type": {"type": "array", "items": {"type": "string"}},
                    "particular_interest": {"type": "boolean"},
                    "format_markdown": {"type": "boolean"}
                }
            }
        ),
        Tool(
            name="judilibre_get_taxonomy",
            description="""
            Récupère les listes de référence (taxonomies) utilisées par l'API.
            
            Catégories disponibles:
                - jurisdiction: Types de juridictions (cc, ca, tj…)
                - chamber: Chambres (pl assemblée plénière, mi chambre mixte, civ1, civ2, civ3, comm, soc,
                  cr criminelle, creun chambres réunies, ordo première présidence, allciv toutes les chambres civiles,
                  other autre, dont certains avis)
                - type: Types de décisions (arret, ordonnance, qpc, etc.)
                - solution: Types de solutions (cassation, rejet, annulation, etc.)
                - publication: Niveaux de publication (b, r, l, c)
                - theme: Matières juridiques
                - field: Champs de recherche disponibles
                - formation: Types de formations
                - location: Sièges des juridictions (context_value="ca" ou "tj")
                - filetype: Types de documents associés (rapport, avis, communiqué…)
                - zones: Zones du texte des décisions
                
            Paramètres:
                - id: Catégorie à interroger (laisser vide pour voir toutes les catégories)
                - key: Obtenir le nom complet d'un code
                - value: Obtenir le code d'un nom
                - context_value: Contexte, "cc" par défaut (ex: "ca" pour les chambres ou les sièges des cours d'appel)
                
            Exemples:
                - Lister toutes les catégories: {}
                - Lister les chambres: {id="chamber"}
                - Traduire un code: {id="jurisdiction", key="cc"}
            """,
            inputSchema={
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "key": {"type": "string"},
                    "value": {"type": "string"},
                    "context_value": {"type": "string"}
                }
            }
        ),
        Tool(
            name="judilibre_get_stats",
            description="""
            Récupère des statistiques sur la base de données Judilibre.
            
            Paramètres:
                - keys: Dimensions d'agrégation, en liste (ex: ["year", "jurisdiction"]) ou en chaîne séparée par des virgules (ex: "year,jurisdiction")
                - jurisdiction: Filtrer par type de juridiction ("cc", "ca", "tj", "tcom" ou "cph")
                - location: Filtrer par siège (ex: ["ca_paris", "ca_rennes"])
                - date_start: Date de début
                - date_end: Date de fin
                - particular_interest: Uniquement les décisions d'intérêt particulier
                
            Valeurs de 'keys' (acceptées par l'API) : jurisdiction, source, location, year, month, chamber,
                                  formation, solution, type, nac, publication, filetype
                                  (« themes » est annoncé par l'API mais renvoie une erreur 500)
                
            Exemples:
                - Statistiques globales: {}
                - Par année: {keys=["year"]}
                - Par juridiction et année: {keys=["jurisdiction", "year"]}
                - Cours d'appel, par année: {keys=["year"], jurisdiction=["ca"]}
            """,
            inputSchema={
                "type": "object",
                "properties": {
                    "keys": {"anyOf": [
                        {"type": "array", "items": {"type": "string", "enum": STATS_KEYS}},
                        {"type": "string"}
                    ]},
                    "jurisdiction": {"anyOf": [
                        {"type": "array", "items": {"type": "string"}},
                        {"type": "string"}
                    ]},
                    "location": {"anyOf": [
                        {"type": "array", "items": {"type": "string"}},
                        {"type": "string"}
                    ]},
                    "date_start": {"type": "string"},
                    "date_end": {"type": "string"},
                    "particular_interest": {"type": "boolean"}
                }
            }
        )
    ]


@server.call_tool()
@rate_limit(calls=10, period=1.0)  # Limite à 10 appels par seconde
async def call_tool(name: str, arguments: Any) -> Sequence[TextContent]:
    """
    Gère les appels aux outils Judilibre.
    
    Args:
        name (str): Nom de l'outil à appeler
        arguments (Any): Arguments à passer à l'outil
    
    Returns:
        Sequence[TextContent]: Résultat de l'appel
    """
    try:
        logger.info(f"Appel de l'outil: {name}")
        
        # Extraction du paramètre de formatage
        format_markdown = arguments.pop('format_markdown', True)
        
        if name == "judilibre_search":
            # Renommer particularInterest pour l'API
            if 'particular_interest' in arguments:
                arguments['particularInterest'] = arguments.pop('particular_interest')
            if 'chamber' in arguments:
                arguments['chamber'] = normalize_chambers(arguments['chamber'])
            file_filter_warning = ""
            if 'with_file_of_type' in arguments:
                arguments['withFileOfType'] = as_list(arguments.pop('with_file_of_type'))
                file_filter_warning = ("⚠️ with_file_of_type est ignoré par l'API sur la recherche : "
                                       "judilibre_export l'applique.\n\n")
            
            result = await make_api_request("/search", arguments)
            
            # Formatage du résultat
            if isinstance(result, dict) and "error" not in result and format_markdown:
                formatted = file_filter_warning + format_search_results(result)
                return [TextContent(type="text", text=formatted)]
            
        elif name == "judilibre_get_decision":
            result = await make_api_request("/decision", arguments)
            
            # Formatage du résultat
            if isinstance(result, dict) and "error" not in result and format_markdown:
                # Le formatage inclut le texte intégral, découpé selon ses zones
                formatted = format_decision_markdown(result)
                return [TextContent(type="text", text=formatted)]
            
        elif name == "judilibre_export":
            if 'particular_interest' in arguments:
                arguments['particularInterest'] = arguments.pop('particular_interest')
            if 'chamber' in arguments:
                arguments['chamber'] = normalize_chambers(arguments['chamber'])
            if 'with_file_of_type' in arguments:
                arguments['withFileOfType'] = as_list(arguments.pop('with_file_of_type'))
            # Sans batch, l'API répond 400 ; métadonnées seules par défaut
            arguments.setdefault('batch', 0)
            arguments.setdefault('batch_size', 50)
            arguments.setdefault('abridged', True)
            
            result = await make_api_request("/export", arguments)
            
            if isinstance(result, dict) and "error" not in result and format_markdown:
                return [TextContent(type="text", text=format_export_results(result))]
            
        elif name == "judilibre_get_taxonomy":
            result = await make_api_request("/taxonomy", arguments)
            
        elif name == "judilibre_get_stats":
            # Renommer particularInterest pour l'API
            if 'particular_interest' in arguments:
                arguments['particularInterest'] = arguments.pop('particular_interest')
            # L'API attend des tableaux : « jurisdiction,year » en chaîne renvoie une erreur 400
            for list_param in ('keys', 'jurisdiction', 'location'):
                if list_param in arguments:
                    arguments[list_param] = as_list(arguments[list_param])
            
            result = await make_api_request("/stats", arguments)
            
        else:
            return [TextContent(type="text", text=f"Outil inconnu: {name}")]
        
        # Gestion des erreurs
        if isinstance(result, dict) and "error" in result:
            error_text = f"❌ Erreur: {result['error']}"
            return [TextContent(type="text", text=error_text)]
        
        # Retour du résultat en JSON
        result_text = json.dumps(result, indent=2, ensure_ascii=False)
        return [TextContent(type="text", text=result_text)]
        
    except Exception as e:
        error_message = f"❌ Erreur lors de l'exécution de {name}: {str(e)}"
        logger.error(error_message, exc_info=True)
        return [TextContent(type="text", text=error_message)]


async def main():
    """Point d'entrée principal du serveur MCP."""
    import mcp.server.stdio
    try:
        logger.info("🚀 Démarrage du serveur MCP Judilibre...")
        logger.info(f"URL de base: {BASE_URL}")
        logger.info(f"Mode: {'Authentifié' if API_KEY else 'Public'}")
        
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