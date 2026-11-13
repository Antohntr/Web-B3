"""Mesures de sécurité du site : envoi de fichiers sans disque, jeton CSRF, en-têtes HTTP."""
from __future__ import annotations

import hmac
import io
import re
import secrets
import unicodedata

from flask import Request, abort, request, session


class RequeteSansDisque(Request):
    """Les fichiers envoyés restent en mémoire.

    Par défaut, Werkzeug écrit sur le disque (fichier temporaire) tout envoi de plus de
    500 Ko : un rapport PingCastle, qui cartographie les faiblesses d'un domaine, se
    retrouverait alors dans le dossier temporaire. La taille est déjà bornée par
    MAX_CONTENT_LENGTH : la mémoire suffit."""

    def _get_file_stream(self, total_content_length, content_type, filename=None, content_length=None):
        return io.BytesIO()


# --- Protection CSRF (jeton synchronisé, stocké dans la session signée) ---------------

def jeton_csrf() -> str:
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]


def verifier_csrf() -> None:
    """À appeler sur chaque formulaire POST du site (pas sur l'API, sans cookie)."""
    attendu = session.get("csrf")
    recu = request.form.get("csrf", "")
    if not attendu or not hmac.compare_digest(attendu, recu):
        abort(400, description="Formulaire expiré ou invalide : rechargez la page puis recommencez.")


# --- En-têtes de sécurité ------------------------------------------------------------

POLITIQUE_CSP = (
    "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
    "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; "
    "form-action 'self'; frame-ancestors 'none'"
)


def ajouter_entetes(reponse):
    reponse.headers["Content-Security-Policy"] = POLITIQUE_CSP
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    reponse.headers["X-Frame-Options"] = "DENY"
    reponse.headers["Referrer-Policy"] = "no-referrer"
    reponse.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    reponse.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    # Les pages contiennent des données sensibles : pas de cache navigateur ni proxy.
    if not request.path.startswith("/static/"):
        reponse.headers["Cache-Control"] = "no-store"
    return reponse


# --- Noms de fichiers -------------------------------------------------------------------

def nom_affichable(nom: str | None, defaut: str = "rapport.xml") -> str:
    """Nom du fichier déposé, réduit à des caractères sûrs (affichage uniquement :
    il n'est jamais utilisé comme chemin)."""
    nom = (nom or "").replace("\\", "/").rsplit("/", 1)[-1]
    nom = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    nom = re.sub(r"[^A-Za-z0-9._-]", "_", nom).strip("._")[:80]
    return nom or defaut


def nom_telechargement(domaine: str, suffixe: str) -> str:
    """Nom de fichier proposé au téléchargement, construit à partir du domaine."""
    base = re.sub(r"[^A-Za-z0-9.-]", "_", domaine or "domaine").strip("._")[:60] or "domaine"
    return f"adremedy_{base}_{suffixe}"
