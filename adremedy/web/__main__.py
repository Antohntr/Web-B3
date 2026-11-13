"""Démarrage du site ADRemedy avec le serveur Waitress (fonctionne sous Windows).

    python -m adremedy.web                       # http://127.0.0.1:8080
    python -m adremedy.web --port 5000 --ouvrir  # ouvre le navigateur
    python -m adremedy.web --hote 0.0.0.0        # accessible depuis le réseau (déconseillé)
"""
from __future__ import annotations

import argparse
import sys
import threading
import webbrowser

from .. import __version__
from ..parser import _force_utf8_console
from . import create_app


def main(argv: list[str] | None = None) -> int:
    _force_utf8_console()
    ap = argparse.ArgumentParser(prog="python -m adremedy.web", description="Site web et API REST d'ADRemedy.")
    ap.add_argument("--hote", default="127.0.0.1", help="adresse d'écoute (défaut : 127.0.0.1, ce poste uniquement)")
    ap.add_argument("--port", type=int, default=8080, help="port d'écoute (défaut : 8080)")
    ap.add_argument("--ouvrir", action="store_true", help="ouvre le site dans le navigateur")
    ap.add_argument("--threads", type=int, default=4, help="nombre de requêtes traitées en parallèle")
    args = ap.parse_args(argv)

    try:
        from waitress import serve
    except ImportError:
        print("Le serveur Waitress n'est pas installé : pip install -r requirements.txt", file=sys.stderr)
        return 1

    app = create_app()
    adresse = f"http://{'127.0.0.1' if args.hote in ('0.0.0.0', '::') else args.hote}:{args.port}"
    print(f"ADRemedy {__version__} — site web et API")
    print(f"  Adresse : {adresse}   (API : {adresse}/api/sante)")
    if args.hote not in ("127.0.0.1", "localhost", "::1"):
        print("  ATTENTION : le site est accessible depuis le réseau. Le trafic n'est pas chiffré (HTTP) ;")
        print("  placez-le derrière un proxy HTTPS et définissez ADREMEDY_CLE_API pour protéger l'API.")
    if app.config.get("CLE_API"):
        print("  API protégée par clé (en-tête X-API-Key).")
    print("  Arrêt : Ctrl+C. Les analyses sont gardées en mémoire et disparaissent à l'arrêt.")
    if args.ouvrir:
        threading.Timer(1.0, webbrowser.open, args=(adresse,)).start()
    serve(app, host=args.hote, port=args.port, threads=args.threads, ident="ADRemedy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
