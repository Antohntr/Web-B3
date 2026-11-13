"""
Catalogue de référence des règles PingCastle.

Le fichier data/pingcastle_catalog.json est extrait du code source officiel
(voir tools/extract_pingcastle_catalog.py). Il permet de :
  - retrouver le titre officiel d'une règle à partir de son identifiant ;
  - repérer une règle inconnue (rapport produit par une version plus récente).
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parent.parent / "data" / "pingcastle_catalog.json"


@lru_cache(maxsize=1)
def load_catalog(path: Path = CATALOG_PATH) -> dict[str, dict]:
    """Charge le catalogue (mis en cache). Renvoie {} si le fichier est absent."""
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)["rules"]
    except (OSError, ValueError, KeyError):
        return {}


def get_rule_info(risk_id: str) -> dict | None:
    return load_catalog().get(risk_id)
