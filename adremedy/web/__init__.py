"""
Jalon 4 — Site web et API REST d'ADRemedy (Flask).

    python -m adremedy.web                 # http://127.0.0.1:8080
    python -m adremedy.web --port 5000 --ouvrir

Le même site sert aussi l'application Windows (jalon 5, adremedy/bureau.py) : il est alors
affiché dans une fenêtre native et protégé par un jeton d'accès propre à chaque lancement.

Le site réutilise le moteur sans le modifier : parser.py (lecture sécurisée),
scoring.py (plan sur 4 semaines) et generator.py (scripts PowerShell).
"""
from __future__ import annotations

import hmac
import os
import secrets
from typing import Any, Optional

from flask import Flask, abort, jsonify, redirect, render_template, request
from werkzeug.exceptions import HTTPException

from .. import __version__
from ..knowledge import LABELS
from ..models import CATEGORIES
from ..parser import MAX_FILE_SIZE
from ..scoring import SEMAINES
from .securite import RequeteSansDisque, ajouter_entetes, jeton_csrf
from ..historique import Historique
from .stockage import StockageAnalyses

# Marge pour l'enveloppe multipart autour du fichier (le parser revérifie 100 Mo).
MARGE_MULTIPART = 1024 * 1024


def niveau_score(score: int) -> tuple[str, str]:
    """Libellé et classe CSS d'un score PingCastle (0 = parfait, 100 = critique)."""
    if score >= 75:
        return "Critique", "critique"
    if score >= 50:
        return "Élevé", "haute"
    if score >= 25:
        return "Modéré", "moyenne"
    if score > 0:
        return "Faible", "faible"
    return "Parfait", "parfait"


COOKIE_ACCES = "adremedy_acces"


def _proteger_par_jeton(app: Flask, jeton: str) -> None:
    """En mode application, le serveur écoute sur un port local aléatoire. Pour qu'aucun autre
    programme ni aucune page web ouverte sur le poste ne puisse s'en servir, chaque requête doit
    porter le jeton aléatoire tiré au lancement : la fenêtre le reçoit une seule fois dans l'URL
    /demarrage, qui le place dans un cookie HttpOnly puis redirige vers l'accueil."""

    @app.before_request
    def verifier_jeton():
        if request.path == "/demarrage":
            if not hmac.compare_digest(request.args.get("jeton", ""), jeton):
                abort(403, description="Accès réservé à l'application ADRemedy.")
            reponse = redirect("/")
            reponse.set_cookie(COOKIE_ACCES, jeton, httponly=True, samesite="Strict")
            return reponse
        if not hmac.compare_digest(request.cookies.get(COOKIE_ACCES, ""), jeton):
            abort(403, description="Accès réservé à l'application ADRemedy : ouvrez-la depuis son raccourci.")
        return None


def create_app(config: Optional[dict[str, Any]] = None) -> Flask:
    app = Flask(__name__)
    app.request_class = RequeteSansDisque
    app.config.update(
        SECRET_KEY=os.environ.get("ADREMEDY_SECRET") or secrets.token_hex(32),
        MAX_CONTENT_LENGTH=MAX_FILE_SIZE + MARGE_MULTIPART,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Strict",
        SESSION_COOKIE_NAME="adremedy",
        # Derrière un proxy HTTPS : ADREMEDY_HTTPS=1 réserve le cookie aux connexions chiffrées.
        SESSION_COOKIE_SECURE=os.environ.get("ADREMEDY_HTTPS") == "1",
        DUREE_VIE_ANALYSE=int(os.environ.get("ADREMEDY_DUREE_ANALYSE", "3600")),
        ANALYSES_MAX=20,
        CLE_API=os.environ.get("ADREMEDY_CLE_API") or None,
        JSON_SORT_KEYS=False,
        # Mode application (jalon 5) : le serveur n'accepte que la fenêtre ADRemedy qui l'a lancé.
        MODE_APPLICATION=False,
        JETON_APPLICATION=None,
        # Historique des rapports par domaine (None : emplacement par défaut, voir historique.py).
        HISTORIQUE=None,
    )
    if config:
        app.config.update(config)
    app.json.ensure_ascii = False
    app.json.sort_keys = False
    app.extensions["adremedy_stockage"] = StockageAnalyses(app.config["DUREE_VIE_ANALYSE"], app.config["ANALYSES_MAX"])
    app.extensions["adremedy_historique"] = Historique(app.config["HISTORIQUE"])

    from .api import api
    from .vues import site
    app.register_blueprint(site)
    app.register_blueprint(api)

    app.after_request(ajouter_entetes)

    if app.config.get("JETON_APPLICATION"):
        _proteger_par_jeton(app, app.config["JETON_APPLICATION"])

    @app.context_processor
    def contexte_commun() -> dict[str, Any]:
        return {"csrf_token": jeton_csrf, "LABELS": LABELS, "CATEGORIES": CATEGORIES, "SEMAINES": SEMAINES,
                "niveau_score": niveau_score, "version": __version__,
                "mode_application": app.config.get("MODE_APPLICATION", False)}

    @app.errorhandler(HTTPException)
    def erreur_http(exc: HTTPException):
        message = exc.description or exc.name
        if exc.code == 413:
            message = f"Fichier trop volumineux : {MAX_FILE_SIZE // (1024 * 1024)} Mo maximum."
        if request.path.startswith("/api/"):
            return jsonify(erreur=message, code=exc.code), exc.code
        return render_template("erreur.html", code=exc.code, titre=exc.name, message=message), exc.code

    @app.errorhandler(Exception)
    def erreur_interne(exc: Exception):
        app.logger.exception("Erreur interne")
        message = "Erreur interne du serveur. Le détail est dans la console du serveur."
        if request.path.startswith("/api/"):
            return jsonify(erreur=message, code=500), 500
        return render_template("erreur.html", code=500, titre="Erreur interne", message=message), 500

    return app
