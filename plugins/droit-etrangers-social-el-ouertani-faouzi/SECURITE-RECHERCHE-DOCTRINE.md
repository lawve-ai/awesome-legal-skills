# Contrôle des connexions doctrinales — v2.3.0

Le script `skills/assistant-juridique-etranger/scripts/doctrine_search.py` utilise `http.client.HTTPSConnection` avec validation TLS et deux destinations fixes : `api.archives-ouvertes.fr:443/search/` et `api.openalex.org:443/works`. Aucun proxy ou redirection HTTP automatique. Réponse limitée à 2 Mio. Les termes recherchés sont transmis à ces services externes : ne pas y inclure de données confidentielles.

Contrôles locaux : compilation Python, refus de cinq URL interdites et simulation d'une réponse JSON. Tests réseau réels et analyse Lawve à refaire.
