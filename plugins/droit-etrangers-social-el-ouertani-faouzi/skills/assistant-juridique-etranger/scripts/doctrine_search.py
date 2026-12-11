#!/usr/bin/env python3
"""
doctrine_search.py — Recherche de doctrine académique pour le plugin droit-etrangers-social-fr.

Interroge deux API publiques et documentées :
  - HAL (archives ouvertes françaises)   : https://api.archives-ouvertes.fr/docs/search
  - OpenAlex (catalogue académique mondial) : https://docs.openalex.org/

AVERTISSEMENT IMPORTANT
------------------------
Ce script n'a pas pu être exécuté en conditions réelles au moment de sa création
(environnement sandbox sans accès aux domaines api.archives-ouvertes.fr /
api.openalex.org). Les deux endpoints, paramètres et formats de réponse sont
documentés publiquement et ont été vérifiés sur leur documentation officielle
avant écriture — mais l'exécution effective doit être testée dans l'environnement
réel de Claude Code / Cowork avant une confiance totale. En cas d'échec, se rabattre
sur web_search direct (ex. "site:hal.science [sujet]").

Isidore (SHS, CNRS/Huma-Num) N'EST PAS interrogé par ce script : cette plateforme
n'expose pas d'API REST publique documentée (accès via portail web ou endpoint
SPARQL non stabilisé publiquement, cf. isidore@huma-num.fr pour un accès
programmatique). Toute mention d'Isidore comme source interrogeable par ce script
serait inexacte — pour une recherche Isidore, utiliser web_search ou web_fetch
directement sur isidore.science.

Usage :
    python3 doctrine_search.py "droit des étrangers OQTF" --max-results 5
    python3 doctrine_search.py "conservation qualité travailleur citoyen UE" --source hal
    python3 doctrine_search.py "regularisation sans-papiers" --source openalex --lang fr

Sortie : JSON sur stdout, une liste d'objets {title, authors, year, url, source, doi}.
Chaque résultat doit être lu et confronté à l'assertion qu'il est censé fonder
avant citation, conformément au §2 du SKILL.md (content-matching obligatoire).
Ce script ne fait AUCUNE garantie de pertinence : il retourne des métadonnées
brutes, jamais une synthèse ou un résumé fiable en soi.
"""

import argparse
import json
import sys
import http.client
import ssl
import socket
import urllib.parse

HAL_ENDPOINT = "https://api.archives-ouvertes.fr/search/"
OPENALEX_ENDPOINT = "https://api.openalex.org/works"

USER_AGENT = "droit-etrangers-social-fr-plugin/1.0 (recherche doctrinale juridique)"


# Destinations fixes : aucune URL externe fournie par l’utilisateur n’est acceptée.
ALLOWED_ENDPOINTS = {
    ("api.archives-ouvertes.fr", "/search/"),
    ("api.openalex.org", "/works"),
}
MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def _http_get_json(url: str, timeout: int = 15) -> dict:
    """HTTPS direct vers deux hôtes fixes ; aucune redirection ni proxy implicite."""
    parsed = urllib.parse.urlsplit(url)
    if (parsed.scheme != "https" or parsed.username is not None or
            parsed.password is not None or parsed.port is not None or
            (parsed.hostname, parsed.path) not in ALLOWED_ENDPOINTS or
            parsed.fragment):
        raise ValueError("Destination HTTP non autorisée")
    host = parsed.hostname
    target = parsed.path + ("?" + parsed.query if parsed.query else "")
    conn = http.client.HTTPSConnection(host, port=443, timeout=timeout,
                                       context=ssl.create_default_context())
    try:
        conn.request("GET", target, headers={
            "User-Agent": USER_AGENT, "Accept": "application/json"
        })
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"API HTTP {response.status} (redirections non suivies)")
        raw = response.read(MAX_RESPONSE_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BYTES:
            raise ValueError("Réponse API trop volumineuse")
        return json.loads(raw)
    finally:
        conn.close()


def search_hal(query: str, max_results: int = 5) -> list:
    """
    Interroge HAL (api.archives-ouvertes.fr), syntaxe Solr.
    Documentation vérifiée : https://api.archives-ouvertes.fr/docs/search
    """
    params = {
        "q": query,
        "wt": "json",
        "rows": max_results,
        "fl": "title_s,authFullName_s,docid,uri_s,publicationDateY_i,doiId_s,abstract_s",
        "sort": "publicationDateY_i desc",
    }
    url = HAL_ENDPOINT + "?" + urllib.parse.urlencode(params)
    try:
        data = _http_get_json(url)
    except (OSError, TimeoutError, ValueError, http.client.HTTPException) as exc:
        return [{"error": f"HAL indisponible : {exc}. Basculer sur web_search (site:hal.science)."}]
    except json.JSONDecodeError as exc:
        return [{"error": f"Réponse HAL non parsable : {exc}"}]

    docs = data.get("response", {}).get("docs", [])
    results = []
    for doc in docs:
        title_list = doc.get("title_s") or []
        results.append({
            "source": "HAL",
            "title": title_list[0] if title_list else None,
            "authors": doc.get("authFullName_s") or [],
            "year": doc.get("publicationDateY_i"),
            "url": doc.get("uri_s"),
            "doi": doc.get("doiId_s"),
            "hal_id": doc.get("docid"),
            "abstract_excerpt": (doc.get("abstract_s") or [None])[0],
        })
    return results


def search_openalex(query: str, max_results: int = 5, lang: str = None) -> list:
    """
    Interroge OpenAlex (api.openalex.org/works).
    Documentation vérifiée : https://docs.openalex.org/api-entities/works/search-works
    Depuis février 2026, OpenAlex applique une tarification à l'usage sur les
    requêtes de recherche/filtre en volume ; ce script fonctionne en usage léger
    sans clé API (quota gratuit quotidien), mais peut échouer en cas de dépassement.
    """
    filter_parts = [f"default.search:{query}"]
    if lang:
        filter_parts.append(f"language:{lang}")
    params = {
        "filter": ",".join(filter_parts),
        "per_page": max_results,
        "sort": "publication_date:desc",
    }
    url = OPENALEX_ENDPOINT + "?" + urllib.parse.urlencode(params)
    try:
        data = _http_get_json(url)
    except (OSError, TimeoutError, ValueError, http.client.HTTPException) as exc:
        return [{"error": f"OpenAlex indisponible : {exc}. Basculer sur web_search."}]
    except json.JSONDecodeError as exc:
        return [{"error": f"Réponse OpenAlex non parsable : {exc}"}]

    results = []
    for work in data.get("results", []):
        authorships = work.get("authorships", []) or []
        authors = [a.get("author", {}).get("display_name") for a in authorships if a.get("author")]
        primary_location = work.get("primary_location") or {}
        results.append({
            "source": "OpenAlex",
            "title": work.get("display_name"),
            "authors": authors,
            "year": work.get("publication_year"),
            "url": primary_location.get("landing_page_url") or work.get("id"),
            "doi": work.get("doi"),
            "open_access": (work.get("open_access") or {}).get("is_oa"),
        })
    return results


def main():
    parser = argparse.ArgumentParser(description="Recherche de doctrine académique (HAL + OpenAlex) pour le plugin droit-etrangers-social-fr.")
    parser.add_argument("query", help="Termes de recherche")
    parser.add_argument("--max-results", type=int, default=5, help="Nombre maximum de résultats par source (défaut : 5)")
    parser.add_argument("--source", choices=["hal", "openalex", "both"], default="both", help="Source à interroger (défaut : both)")
    parser.add_argument("--lang", default=None, help="Filtre de langue pour OpenAlex (ex. 'fr')")
    args = parser.parse_args()

    output = {"query": args.query, "results": []}

    if args.source in ("hal", "both"):
        output["results"].extend(search_hal(args.query, args.max_results))
    if args.source in ("openalex", "both"):
        output["results"].extend(search_openalex(args.query, args.max_results, args.lang))

    print(json.dumps(output, indent=2, ensure_ascii=False))

    if not output["results"]:
        print(
            "Aucun résultat sur les sources interrogées. Basculer sur web_search "
            "ciblé (ex. site:hal.science, site:isidore.science) plutôt que de "
            "conclure à l'absence de doctrine sur le sujet.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
