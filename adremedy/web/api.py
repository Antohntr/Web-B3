"""API REST d'ADRemedy (JSON).

    GET  /api/sante                     état du service
    POST /api/analyse[?format=json|zip|pdf]   rapport XML -> plan (JSON), scripts (ZIP) ou rapport (PDF)
    POST /api/comparer                  deux rapports (avant, apres) -> évolution
    GET  /api/regles                    les 187 fiches (résumé)
    GET  /api/regles/<id>               une fiche complète
    GET  /api/regles/<id>/script        script PowerShell générique de la règle

Le rapport s'envoie en multipart (champ « rapport ») ou brut (corps de la requête,
Content-Type application/xml). Aucun cookie n'est utilisé : l'API est sans état et
ne conserve rien. Si la variable ADREMEDY_CLE_API est définie, chaque requête doit
porter l'en-tête « X-API-Key » correspondant.
"""
from __future__ import annotations

import hmac

from flask import Blueprint, Response, abort, current_app, jsonify, request

from .. import __version__
from ..catalog import load_catalog
from ..generator import generer_script_regle
from ..knowledge import LABELS, get_remediation, load_knowledge
from ..parser import ReportFormatError, parse_bytes
from ..scoring import build_plan
from .comparaison import comparer
from .exports import plan_json, rapport_pdf
from .securite import nom_affichable, nom_telechargement
from ..generator import creer_zip

api = Blueprint("api", __name__, url_prefix="/api")

TYPES_BRUTS = ("application/xml", "text/xml", "application/octet-stream")


@api.before_request
def verifier_cle():
    attendue = current_app.config.get("CLE_API")
    if attendue and request.endpoint != "api.sante":
        recue = request.headers.get("X-API-Key", "")
        if not hmac.compare_digest(attendue.encode(), recue.encode()):
            abort(401, description="Clé d'API absente ou invalide (en-tête X-API-Key).")


def _erreur(message: str, code: int):
    return jsonify(erreur=message, code=code), code


def _rapport_recu(champ: str = "rapport"):
    """Rapport envoyé en multipart (champ `champ`) ou brut dans le corps de la requête."""
    if request.files:
        fichier = request.files.get(champ)
        if fichier is None:
            raise ReportFormatError(f"Champ « {champ} » absent de l'envoi multipart.")
        return parse_bytes(fichier.read(), source_name=nom_affichable(fichier.filename))
    if (request.mimetype or "") in TYPES_BRUTS:
        return parse_bytes(request.get_data(cache=False), source_name="rapport.xml")
    abort(415, description="Envoyez le rapport en multipart/form-data (champ « rapport ») "
                           "ou brut avec Content-Type: application/xml.")


@api.get("/sante")
def sante():
    return jsonify(statut="ok", version=__version__, regles=len(load_knowledge()))


@api.post("/analyse")
def analyse():
    format_ = request.args.get("format", "json")
    if format_ not in ("json", "zip", "pdf"):
        return _erreur("Paramètre format inconnu : json, zip ou pdf.", 400)
    try:
        plan = build_plan(_rapport_recu())
    except ReportFormatError as exc:
        return _erreur(str(exc), 422)
    domaine = plan.report.domain.fqdn
    if format_ == "zip":
        contenu, nom, mime = creer_zip(plan), nom_telechargement(domaine, "scripts.zip"), "application/zip"
    elif format_ == "pdf":
        contenu, nom, mime = rapport_pdf(plan), nom_telechargement(domaine, "plan.pdf"), "application/pdf"
    else:
        return Response(plan_json(plan), mimetype="application/json")
    reponse = Response(contenu, mimetype=mime)
    reponse.headers["Content-Disposition"] = f'attachment; filename="{nom}"'
    return reponse


@api.post("/comparer")
def api_comparer():
    try:
        avant, apres = _rapport_recu("avant"), _rapport_recu("apres")
    except ReportFormatError as exc:
        return _erreur(str(exc), 422)
    return jsonify(comparer(avant, apres).to_dict())


def _fiche_dict(risk_id: str, complete: bool) -> dict:
    f = get_remediation(risk_id)
    info = load_catalog().get(risk_id, {})
    data = {"risk_id": risk_id, "titre": f.titre, "categorie": info.get("category"), "gravite": f.gravite,
            "impact": f.impact, "effort": f.effort, "mode": f.mode, "mode_libelle": LABELS[f.mode], "famille": f.famille}
    if complete:
        data.update({"danger": f.danger, "actions": list(f.actions), "precautions": list(f.precautions),
                     "verification": f.verification, "projet": f.projet, "depend_de": list(f.depend_de),
                     "pingcastle": {"titre": info.get("title"), "constat": info.get("rationale"),
                                    "modele": info.get("model"), "detail": info.get("detail")}})
    return data


@api.get("/regles")
def regles():
    return jsonify([_fiche_dict(rid, False) for rid in sorted(load_knowledge())])


@api.get("/regles/<path:risk_id>")
def regle(risk_id: str):
    if risk_id.endswith("/script"):
        return script(risk_id[: -len("/script")])
    if get_remediation(risk_id) is None:
        return _erreur(f"Règle inconnue : {risk_id}", 404)
    return jsonify(_fiche_dict(risk_id, True))


def script(risk_id: str):
    if get_remediation(risk_id) is None:
        return _erreur(f"Règle inconnue : {risk_id}", 404)
    s = generer_script_regle(risk_id)
    reponse = Response(s.octets(), mimetype="text/plain; charset=utf-8")
    reponse.headers["Content-Disposition"] = f'attachment; filename="{s.nom_fichier}"'
    return reponse
