"""Exports téléchargeables : plan JSON, archives ZIP de scripts, rapport PDF."""
from __future__ import annotations

import io
import json
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

from .. import __version__
from ..generator import creer_zip, nom_fichier_regle
from ..knowledge import LABELS
from ..models import CATEGORIES
from ..scoring import SEMAINES, RemediationPlan
from .stockage import Analyse


def plan_json(plan: RemediationPlan) -> bytes:
    data = {"genere_par": f"ADRemedy {__version__}", "genere_le": datetime.now().isoformat(timespec="seconds"),
            **plan.to_dict()}
    return json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")


def zip_scripts(analyse: Analyse, semaine: int | None = None) -> bytes:
    """Archive de tous les scripts du plan, ou de ceux d'une semaine."""
    plan, scripts = analyse.plan, analyse.scripts()
    if semaine is not None:
        garder = [i for i, a in enumerate(plan.actions) if a.semaine == semaine]
        plan = RemediationPlan(plan.report, [plan.actions[i] for i in garder], plan.trajectoire)
        scripts = [scripts[i] for i in garder]
    return creer_zip(plan, scripts)


# --- PDF ----------------------------------------------------------------------------------
# Polices standard PDF (Helvetica, encodage WinAnsi) : on remplace les rares caractères
# hors de cet encodage plutôt que d'embarquer une police.
_REMPLACEMENTS = {"→": "->", "←": "<-", "≈": "~", "≥": ">=", "≤": "<=", "✓": "OK", "…": "...", " ": " "}

COULEURS = {"critique": colors.HexColor("#9b1c1c"), "haute": colors.HexColor("#b45309"),
            "moyenne": colors.HexColor("#1d4ed8"), "faible": colors.HexColor("#4b5563")}


MODES_COURTS = {"auto": "auto", "assiste": "assisté", "manuel": "guidé"}


def _t(texte) -> str:
    texte = str(texte or "")
    for a, b in _REMPLACEMENTS.items():
        texte = texte.replace(a, b)
    return escape(texte)


def _styles():
    base = getSampleStyleSheet()
    return {
        "titre": ParagraphStyle("titre", parent=base["Title"], fontSize=20, leading=24, alignment=TA_LEFT, spaceAfter=4),
        "h1": ParagraphStyle("h1", parent=base["Heading1"], fontSize=15, leading=19, spaceBefore=10, spaceAfter=6),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], fontSize=11.5, leading=14, spaceBefore=8, spaceAfter=3),
        "texte": ParagraphStyle("texte", parent=base["BodyText"], fontSize=9.5, leading=12.5),
        "petit": ParagraphStyle("petit", parent=base["BodyText"], fontSize=8.5, leading=11, textColor=colors.HexColor("#374151")),
        "regle": ParagraphStyle("regle", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=10),
        "code": ParagraphStyle("code", parent=base["Code"], fontSize=8, leading=10, textColor=colors.HexColor("#111827")),
        "puce": ParagraphStyle("puce", parent=base["BodyText"], fontSize=9.5, leading=12.5, leftIndent=12, bulletIndent=2),
    }


def _pied(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#6b7280"))
    canvas.drawString(18 * mm, 10 * mm, "ADRemedy - document confidentiel : il décrit les faiblesses d'un domaine Active Directory.")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def _tableau(lignes, largeurs, entete=True):
    t = Table(lignes, colWidths=largeurs, repeatRows=1 if entete else 0)
    style = [("FONT", (0, 0), (-1, -1), "Helvetica", 9), ("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#d1d5db")),
             ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if entete:
        style += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                  ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 9)]
    t.setStyle(TableStyle(style))
    return t


def rapport_pdf(plan: RemediationPlan) -> bytes:
    """Synthèse + plan semaine par semaine + fiche de chaque règle déclenchée."""
    st = _styles()
    r = plan.report
    tampon = io.BytesIO()
    doc = SimpleDocTemplate(tampon, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                            bottomMargin=18 * mm, title=f"Plan de remédiation - {r.domain.fqdn}", author="ADRemedy")
    h = []
    h.append(Paragraph("Plan de remédiation Active Directory", st["titre"]))
    date = r.generation_date.strftime("%d/%m/%Y") if r.generation_date else "date inconnue"
    h.append(Paragraph(_t(f"Domaine {r.domain.fqdn or '(inconnu)'} - rapport PingCastle du {date} - "
                          f"généré par ADRemedy {__version__} le {datetime.now():%d/%m/%Y %H:%M}"), st["petit"]))
    h.append(Spacer(1, 6 * mm))

    # Synthèse
    h.append(Paragraph("1. Synthèse", st["h1"]))
    h.append(Paragraph(_t("Score PingCastle : 0 = parfait, 100 = critique. Le score global est celui de la pire catégorie."), st["petit"]))
    s = r.scores
    lignes = [["Catégorie", "Score /100"], ["Score global", str(s.global_score)]]
    for cle, valeur in s.by_category().items():
        lignes.append([_t(CATEGORIES.get(cle, cle)), str(valeur)])
    h.append(Spacer(1, 2 * mm))
    h.append(_tableau(lignes, [110 * mm, 40 * mm]))
    h.append(Spacer(1, 4 * mm))
    h.append(Paragraph("Trajectoire si le plan est suivi (objectif, pas garantie)", st["h2"]))
    traj = [["Étape", "Global", "Obsolètes", "Privilèges", "Approbations", "Anomalies"]]
    for e in plan.trajectoire:
        sc = e.scores
        traj.append([_t(e.libelle), sc.global_score, sc.stale_objects, sc.privileged_accounts, sc.trusts, sc.anomalies])
    h.append(_tableau(traj, [48 * mm, 22 * mm, 24 * mm, 24 * mm, 26 * mm, 24 * mm]))
    if r.warnings:
        h.append(Paragraph("Avertissements de lecture du rapport", st["h2"]))
        for w in r.warnings:
            h.append(Paragraph(_t(w), st["puce"], bulletText="-"))

    # Plan
    h.append(Paragraph("2. Plan d'action", st["h1"]))
    for num, actions in plan.par_semaine().items():
        if not actions:
            continue
        h.append(Paragraph(_t(f"{SEMAINES[num][0]} ({len(actions)} action(s))"), st["h2"]))
        h.append(Paragraph(_t(SEMAINES[num][1]), st["petit"]))
        lignes = [["#", "Règle", "Titre", "Gravité", "Impact", "Mode", "Pts"]]
        for a in actions:
            lignes.append([a.ordre, Paragraph(_t(a.rule.risk_id), st["regle"]), Paragraph(_t(a.fiche.titre), st["petit"]),
                           LABELS[a.gravite], LABELS[a.fiche.impact], MODES_COURTS[a.fiche.mode], a.rule.points])
        h.append(_tableau(lignes, [8 * mm, 42 * mm, 62 * mm, 17 * mm, 15 * mm, 17 * mm, 10 * mm]))

    # Fiches
    h.append(PageBreak())
    h.append(Paragraph("3. Fiches des règles déclenchées", st["h1"]))
    for a in plan.actions:
        f = a.fiche
        bloc = [Paragraph(_t(f"{a.ordre}. {a.rule.risk_id} - {f.titre}"), st["h2"]),
                Paragraph(_t(f"Gravité {LABELS[a.gravite]} - impact production {LABELS[f.impact]} - effort {LABELS[f.effort]} - "
                             f"{LABELS[f.mode]} - {a.rule.points} point(s) - {SEMAINES[a.semaine][0]}"), st["petit"]),
                Paragraph(_t(a.justification), st["petit"])]
        if a.rule.rationale:
            bloc.append(Paragraph("<b>Constat PingCastle :</b> " + _t(a.rule.rationale), st["texte"]))
        bloc.append(Paragraph("<b>Pourquoi c'est dangereux :</b> " + _t(f.danger), st["texte"]))
        if f.explication:
            for libelle, texte in (("Ce que c'est", f.explication.quoi),
                                   ("Comment un attaquant l'exploite", f.explication.exploitation),
                                   ("Ce qu'il obtient", f.explication.consequence)):
                bloc.append(Paragraph(f"<b>{libelle} :</b> " + _t(texte), st["texte"]))
        h.append(KeepTogether(bloc))
        if a.rule.details:
            h.append(Paragraph(_t(f"Objets signalés ({len(a.rule.details)}) :"), st["texte"]))
            for d in a.rule.details[:15]:
                h.append(Paragraph(_t(d), st["code"], bulletText="-"))
            if len(a.rule.details) > 15:
                h.append(Paragraph(_t(f"... et {len(a.rule.details) - 15} autre(s) (voir l'export JSON)."), st["petit"]))
        h.append(Paragraph("<b>Étapes :</b>", st["texte"]))
        for i, etape in enumerate(f.actions, 1):
            h.append(Paragraph(_t(etape), st["puce"], bulletText=f"{i}."))
        if f.precautions:
            h.append(Paragraph("<b>Précautions :</b>", st["texte"]))
            for p in f.precautions:
                h.append(Paragraph(_t(p), st["puce"], bulletText="-"))
        h.append(Paragraph("<b>Vérification :</b> " + _t(f.verification), st["texte"]))
        h.append(Paragraph(_t(f"Script : {nom_fichier_regle(a.rule.risk_id)} (simulation par défaut, -Executer pour appliquer)."), st["petit"]))
        h.append(Spacer(1, 3 * mm))

    doc.build(h, onFirstPage=_pied, onLaterPages=_pied)
    return tampon.getvalue()
