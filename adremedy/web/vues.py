"""Pages du site : dépôt, synthèse, plan sur 4 semaines, fiche action, fiches, comparaison, aide."""
from __future__ import annotations

from pathlib import Path
from typing import Optional

from flask import (Blueprint, Response, abort, current_app, flash, redirect, render_template, request, session,
                   url_for)

from ..catalog import load_catalog
from ..historique import Historique, cle_domaine
from ..generator import charger_configuration, generer_script_regle, nom_fichier_regle
from ..knowledge import GRAVITES, MODES, get_remediation, load_knowledge
from ..models import CATEGORIES
from ..parser import ReportFormatError, parse_bytes
from ..scoring import PROJET, SEMAINES, build_plan
from .comparaison import comparer
from .exports import plan_json, rapport_pdf, zip_scripts
from .securite import nom_affichable, nom_telechargement, verifier_csrf
from .stockage import Analyse, StockageAnalyses

site = Blueprint("site", __name__)

RAPPORT_DEMO = Path(__file__).resolve().parent.parent.parent / "samples" / "ad_hc_lab.adremedy.local.xml"


# --- Outils ------------------------------------------------------------------------------

def _stockage() -> StockageAnalyses:
    return current_app.extensions["adremedy_stockage"]


def _historique() -> Historique:
    return current_app.extensions["adremedy_historique"]


def _analyse_courante() -> Optional[Analyse]:
    return _stockage().obtenir(session.get("analyse"))


def _exiger_analyse() -> Analyse:
    analyse = _analyse_courante()
    if analyse is None:
        abort(redirect(url_for("site.accueil", expiree=1)))
    return analyse


def lire_rapport_envoye(champ: str) -> tuple[bytes, str]:
    """Contenu et nom affichable du fichier envoyé dans le champ `champ`.
    Lève ReportFormatError avec un message clair si l'envoi n'est pas exploitable."""
    fichier = request.files.get(champ)
    if fichier is None or not fichier.filename:
        raise ReportFormatError("Aucun fichier reçu : choisissez le rapport ad_hc_<domaine>.xml.")
    nom = nom_affichable(fichier.filename)
    if not nom.lower().endswith(".xml"):
        raise ReportFormatError(
            f"« {nom} » n'est pas un fichier XML. Déposez le fichier ad_hc_<domaine>.xml produit par PingCastle "
            "(le rapport HTML et les fichiers .pingcastle ne sont pas acceptés)."
        )
    return fichier.read(), nom


def _telechargement(contenu: bytes, nom: str, type_mime: str) -> Response:
    reponse = Response(contenu, mimetype=type_mime)
    reponse.headers["Content-Disposition"] = f'attachment; filename="{nom}"'
    return reponse


def _semaine_valide(valeur: Optional[str]) -> Optional[int]:
    if valeur is None or valeur == "":
        return None
    if valeur.isdigit() and int(valeur) in SEMAINES:
        return int(valeur)
    abort(404)


def _liens_documentation(info: dict) -> list[str]:
    """Liens de documentation du catalogue PingCastle (seulement http/https)."""
    return [l.strip() for l in (info.get("documentation") or "").splitlines() if l.strip().startswith("https://")][:6]


def _irreversible(risk_id: str) -> bool:
    return bool(charger_configuration()["regles"].get(risk_id, {}).get("irreversible"))


# --- 1. Dépôt du rapport -------------------------------------------------------------------

@site.get("/")
def accueil():
    return render_template("accueil.html", analyse=_analyse_courante(), expiree=bool(request.args.get("expiree")))


@site.post("/analyser")
def analyser():
    verifier_csrf()
    try:
        demo = bool(request.form.get("demo"))
        if demo:
            contenu, nom = RAPPORT_DEMO.read_bytes(), RAPPORT_DEMO.name
        else:
            contenu, nom = lire_rapport_envoye("rapport")
        rapport = parse_bytes(contenu, source_name=nom)
        plan = build_plan(rapport)
    except ReportFormatError as exc:
        return render_template("accueil.html", erreur=str(exc), analyse=_analyse_courante()), 400
    domaine = id_scan = ""
    if not demo:                                     # le rapport de démonstration n'entre pas dans l'historique
        scan = _historique().enregistrer(contenu, rapport, nom)
        domaine, id_scan = scan.domaine, scan.id
    del contenu
    _ouvrir_analyse(Analyse(plan, nom, domaine, id_scan))
    return redirect(url_for("site.synthese"))


def _ouvrir_analyse(analyse: Analyse) -> None:
    stockage = _stockage()
    stockage.supprimer(session.get("analyse"))       # une analyse par navigateur
    session["analyse"] = stockage.ajouter(analyse)


def _evolution(analyse: Analyse):
    """Comparaison avec le scan précédent du même domaine (None s'il n'y en a pas)."""
    if not analyse.id_scan:
        return None, None
    hist = _historique()
    precedent = hist.precedent(analyse.domaine, analyse.id_scan)
    if precedent is None:
        return None, None
    avant = hist.rapport(analyse.domaine, precedent.id)
    if avant is None:
        return None, None
    return comparer(avant, analyse.plan.report), precedent


@site.post("/effacer")
def effacer():
    verifier_csrf()
    _stockage().supprimer(session.pop("analyse", None))
    flash("L'analyse a été effacée de la mémoire du serveur.")
    return redirect(url_for("site.accueil"))


# --- 2. Synthèse ---------------------------------------------------------------------------

@site.get("/synthese")
def synthese():
    analyse = _exiger_analyse()
    plan = analyse.plan
    evolution, precedent = _evolution(analyse)
    nb_scans = len(_historique().scans(analyse.domaine)) if analyse.domaine else 0
    return render_template("synthese.html", analyse=analyse, plan=plan, rapport=plan.report,
                           par_semaine=plan.par_semaine(), evolution=evolution, precedent=precedent,
                           nb_scans=nb_scans, cle_domaine=cle_domaine(analyse.domaine) if analyse.domaine else "")


# --- 3. Plan sur 4 semaines -----------------------------------------------------------------

@site.get("/plan")
def plan_semaines():
    analyse = _exiger_analyse()
    plan = analyse.plan
    par_semaine = plan.par_semaine()
    semaine = _semaine_valide(request.args.get("semaine"))
    if semaine is None:
        semaine = next((n for n, actions in par_semaine.items() if actions), 1)
    filtres = {
        "gravite": request.args.get("gravite", ""),
        "mode": request.args.get("mode", ""),
        "categorie": request.args.get("categorie", ""),
    }
    actions = [
        a for a in par_semaine[semaine]
        if (not filtres["gravite"] or a.gravite == filtres["gravite"])
        and (not filtres["mode"] or a.fiche.mode == filtres["mode"])
        and (not filtres["categorie"] or a.rule.category == filtres["categorie"])
    ]
    etape = plan.trajectoire[semaine] if semaine != PROJET and semaine < len(plan.trajectoire) else None
    precedente = plan.trajectoire[semaine - 1] if etape else None
    return render_template("plan.html", analyse=analyse, plan=plan, rapport=plan.report, semaine=semaine,
                           par_semaine=par_semaine, actions=actions, toutes=par_semaine[semaine], filtres=filtres,
                           etape=etape, precedente=precedente, GRAVITES=GRAVITES, MODES=MODES,
                           categories_presentes=sorted({a.rule.category for a in par_semaine[semaine]}))


# --- 4. Fiche action ---------------------------------------------------------------------------

@site.get("/action/<int:ordre>")
def action(ordre: int):
    analyse = _exiger_analyse()
    plan = analyse.plan
    act = next((a for a in plan.actions if a.ordre == ordre), None)
    if act is None:
        abort(404)
    meme_semaine = [a for a in plan.actions if a.semaine == act.semaine]
    position = meme_semaine.index(act) + 1
    suivante = next((a for a in plan.actions if a.ordre == ordre + 1), None)
    precedente = next((a for a in plan.actions if a.ordre == ordre - 1), None)
    script = analyse.script(ordre)
    info = load_catalog().get(act.rule.risk_id, {})
    return render_template("action.html", analyse=analyse, plan=plan, rapport=plan.report, a=act, script=script,
                           position=position, total_semaine=len(meme_semaine), suivante=suivante,
                           precedente=precedente, info=info, liens=_liens_documentation(info),
                           irreversible=_irreversible(act.rule.risk_id))


@site.get("/action/<int:ordre>/script")
def action_script(ordre: int):
    analyse = _exiger_analyse()
    script = analyse.script(ordre)
    if script is None:
        abort(404)
    return _telechargement(script.octets(), script.nom_fichier, "text/plain; charset=utf-8")


# --- Exports ---------------------------------------------------------------------------------

@site.get("/export/plan.json")
def export_json():
    analyse = _exiger_analyse()
    return _telechargement(plan_json(analyse.plan), nom_telechargement(analyse.plan.report.domain.fqdn, "plan.json"),
                           "application/json")


@site.get("/export/plan.pdf")
def export_pdf():
    analyse = _exiger_analyse()
    return _telechargement(rapport_pdf(analyse.plan), nom_telechargement(analyse.plan.report.domain.fqdn, "plan.pdf"),
                           "application/pdf")


@site.get("/export/scripts.zip")
def export_zip():
    analyse = _exiger_analyse()
    semaine = _semaine_valide(request.args.get("semaine"))
    suffixe = "scripts.zip" if semaine is None else ("scripts_projets.zip" if semaine == PROJET else f"scripts_semaine{semaine}.zip")
    return _telechargement(zip_scripts(analyse, semaine), nom_telechargement(analyse.plan.report.domain.fqdn, suffixe),
                           "application/zip")


# --- Fiches de remédiation (base de connaissances) -------------------------------------------

def _resume_fiches() -> list[dict]:
    catalogue = load_catalog()
    return [
        {"risk_id": rid, "fiche": f, "categorie": catalogue.get(rid, {}).get("category", "Unknown")}
        for rid, f in sorted(load_knowledge().items())
    ]


@site.get("/fiches")
def fiches():
    filtres = {k: request.args.get(k, "") for k in ("q", "categorie", "gravite", "mode")}
    liste = _resume_fiches()
    q = filtres["q"].strip().lower()
    liste = [
        x for x in liste
        if (not q or q in x["risk_id"].lower() or q in x["fiche"].titre.lower())
        and (not filtres["categorie"] or x["categorie"] == filtres["categorie"])
        and (not filtres["gravite"] or x["fiche"].gravite == filtres["gravite"])
        and (not filtres["mode"] or x["fiche"].mode == filtres["mode"])
    ]
    return render_template("fiches.html", liste=liste, total=len(load_knowledge()), filtres=filtres,
                           GRAVITES=GRAVITES, MODES=MODES, analyse=_analyse_courante())


@site.get("/fiches/<path:risk_id>")
def fiche(risk_id: str):
    f = get_remediation(risk_id)
    if f is None:
        abort(404)
    info = load_catalog().get(risk_id, {})
    return render_template("fiche.html", risk_id=risk_id, f=f, info=info, nom_script=nom_fichier_regle(risk_id),
                           liens=_liens_documentation(info), irreversible=_irreversible(risk_id),
                           analyse=_analyse_courante())


@site.get("/fiches/<path:risk_id>/script")
def fiche_script(risk_id: str):
    if get_remediation(risk_id) is None:
        abort(404)
    script = generer_script_regle(risk_id)
    return _telechargement(script.octets(), script.nom_fichier, "text/plain; charset=utf-8")


# --- Comparaison avant / après ------------------------------------------------------------------

@site.get("/comparer")
def comparer_formulaire():
    return render_template("comparer.html", analyse=_analyse_courante())


@site.post("/comparer")
def comparer_rapports():
    verifier_csrf()
    try:
        avant_xml, nom_avant = lire_rapport_envoye("avant")
        apres_xml, nom_apres = lire_rapport_envoye("apres")
        avant = parse_bytes(avant_xml, source_name=nom_avant)
        apres = parse_bytes(apres_xml, source_name=nom_apres)
        del avant_xml, apres_xml
    except ReportFormatError as exc:
        return render_template("comparer.html", erreur=str(exc), analyse=_analyse_courante()), 400
    return render_template("comparaison.html", c=comparer(avant, apres), analyse=_analyse_courante())


# --- Historique par domaine ----------------------------------------------------------------------

def _cle_connue(cle: str) -> str:
    if cle != cle_domaine(cle) or not _historique().scans(cle):
        abort(404)
    return cle


@site.get("/historique")
def historique():
    return render_template("historique.html", domaines=_historique().domaines(), analyse=_analyse_courante())


@site.get("/historique/<cle>")
def historique_domaine(cle: str):
    cle = _cle_connue(cle)
    scans = _historique().scans(cle)
    lignes = []
    for i, s in enumerate(scans):
        avant = scans[i - 1] if i > 0 else None
        ids_avant = {r["risk_id"] for r in avant.regles} if avant else set()
        ids = {r["risk_id"] for r in s.regles}
        lignes.append({"scan": s, "ecart": (s.scores["global"] - avant.scores["global"]) if avant else None,
                       "corrigees": len(ids_avant - ids) if avant else None,
                       "nouvelles": len(ids - ids_avant) if avant else None})
    return render_template("historique_domaine.html", cle=cle, domaine=scans[-1].domaine, lignes=lignes,
                           maximum=max([100] + [s.scores["global"] for s in scans]), analyse=_analyse_courante())


@site.post("/historique/<cle>/ouvrir/<id_scan>")
def historique_ouvrir(cle: str, id_scan: str):
    verifier_csrf()
    cle = _cle_connue(cle)
    hist = _historique()
    scan = hist.scan(cle, id_scan)
    rapport = hist.rapport(cle, id_scan) if scan else None
    if rapport is None:
        abort(404)
    _ouvrir_analyse(Analyse(build_plan(rapport), scan.nom_origine, scan.domaine, scan.id))
    return redirect(url_for("site.synthese"))


@site.get("/historique/<cle>/evolution/<id_scan>")
def historique_evolution(cle: str, id_scan: str):
    cle = _cle_connue(cle)
    hist = _historique()
    precedent = hist.precedent(cle, id_scan)
    if hist.scan(cle, id_scan) is None or precedent is None:
        abort(404)
    avant, apres = hist.rapport(cle, precedent.id), hist.rapport(cle, id_scan)
    if avant is None or apres is None:
        abort(404)
    return render_template("comparaison.html", c=comparer(avant, apres), analyse=_analyse_courante())


@site.post("/historique/<cle>/effacer")
def historique_effacer(cle: str):
    verifier_csrf()
    cle = _cle_connue(cle)
    n = _historique().supprimer_domaine(cle)
    flash(f"Historique de {cle} effacé ({n} scan{'s' if n > 1 else ''}).")
    return redirect(url_for("site.historique"))


# --- Aide et documentation de l'API -------------------------------------------------------------

@site.get("/aide")
def aide():
    return render_template("aide.html", analyse=_analyse_courante(), categories=CATEGORIES)
