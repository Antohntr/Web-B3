"""
Jalon 2 — Moteur de priorisation : du rapport PingCastle au plan sur 4 semaines.

Principe : arbitrer entre le GAIN DE SÉCURITÉ d'une correction (sa gravité) et
le RISQUE DE CASSE en production (son impact). On commence par ce qui rapporte
beaucoup sans rien casser, on finit par ce qui demande des tests poussés.

    Matrice gravité × impact :

                     impact faible   impact modéré   impact élevé
      critique        Semaine 1       Semaine 1       Semaine 2
      haute           Semaine 1       Semaine 2       Semaine 3
      moyenne         Semaine 2       Semaine 2       Semaine 3
      faible          Semaine 4       Semaine 4       Semaine 4

    + « Projets structurants » : ce qui ne peut pas tenir en 4 semaines
      (migration de systèmes obsolètes, remplacement de DC…).

Règles complémentaires :
  - la gravité est relevée si PingCastle attribue beaucoup de points
    (une règle à 50 points est au moins « critique ») ;
  - une règle qui dépend d'une autre (ex. exiger la signature SMB après l'avoir
    activée) n'est jamais planifiée avant elle ;
  - les règles à 0 point (informatives) sont planifiées selon leur gravité réelle :
    elles n'ont pas d'effet sur le score mais peuvent être importantes (LLMNR…).

Utilisation :
    python -m adremedy.scoring rapport.xml
    python -m adremedy.scoring rapport.xml --json plan.json
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from .knowledge import GRAVITES, LABELS, Remediation, get_remediation
from .models import CATEGORY_SCORE_CAP, AuditReport, RiskRule, Scores
from .parser import ReportFormatError, _force_utf8_console, parse_file

# --- Paramètres de la matrice ----------------------------------------------

PROJET = 5  # voie « Projets structurants »

SEMAINES = {
    1: ("Semaine 1 — Quick wins", "Gain de sécurité important, risque de casse faible."),
    2: ("Semaine 2 — Consolidation", "Corrections à impact modéré : vérifier les usages avant d'appliquer."),
    3: ("Semaine 3 — Durcissement majeur", "Fort risque de casse : audit préalable et fenêtre de maintenance."),
    4: ("Semaine 4 — Maintenance & nettoyage", "Gains plus faibles, hygiène et bonnes pratiques."),
    PROJET: ("Projets structurants", "Chantiers de fond à planifier au-delà des 4 semaines."),
}

MATRICE = {
    ("critique", "faible"): 1, ("critique", "modere"): 1, ("critique", "eleve"): 2,
    ("haute", "faible"): 1,    ("haute", "modere"): 2,    ("haute", "eleve"): 3,
    ("moyenne", "faible"): 2,  ("moyenne", "modere"): 2,  ("moyenne", "eleve"): 3,
    ("faible", "faible"): 4,   ("faible", "modere"): 4,   ("faible", "eleve"): 4,
}

# Seuils de points PingCastle qui relèvent la gravité (jamais ne l'abaissent).
SEUILS_POINTS = ((50, "critique"), (25, "haute"), (10, "moyenne"))

RANG_GRAVITE = {g: i for i, g in enumerate(GRAVITES)}          # critique=0 … faible=3
RANG_IMPACT = {"faible": 0, "modere": 1, "eleve": 2}


# --- Structures du plan -------------------------------------------------------

@dataclass
class PlannedAction:
    """Une règle du rapport, avec sa fiche et sa place dans le plan."""

    rule: RiskRule
    fiche: Remediation
    semaine: int
    gravite: str                 # gravité effective (après prise en compte des points)
    justification: str           # pourquoi cette semaine (transparence pour le technicien)
    fiche_generique: bool = False
    ordre: int = 0               # position globale dans le plan (1 = première action)

    def to_dict(self) -> dict:
        f = self.fiche
        return {
            "ordre": self.ordre,
            "risk_id": self.rule.risk_id,
            "categorie": self.rule.category,
            "points": self.rule.points,
            "semaine": self.semaine,
            "titre": f.titre,
            "danger": f.danger,
            "gravite": self.gravite,
            "impact": f.impact,
            "effort": f.effort,
            "mode": f.mode,
            "famille": f.famille,
            "actions": list(f.actions),
            "precautions": list(f.precautions),
            "verification": f.verification,
            "constat_pingcastle": self.rule.rationale,
            "objets_concernes": list(self.rule.details),
            "justification": self.justification,
            "fiche_generique": self.fiche_generique,
        }


@dataclass
class Etape:
    """Score attendu après une étape du plan."""

    libelle: str
    scores: Scores


@dataclass
class RemediationPlan:
    report: AuditReport
    actions: list[PlannedAction]
    trajectoire: list[Etape] = field(default_factory=list)

    def par_semaine(self) -> dict[int, list[PlannedAction]]:
        out: dict[int, list[PlannedAction]] = {k: [] for k in SEMAINES}
        for action in self.actions:
            out[action.semaine].append(action)
        return out

    def to_dict(self) -> dict:
        return {
            "domaine": self.report.domain.fqdn,
            "date_rapport": self.report.generation_date.isoformat() if self.report.generation_date else None,
            "score_initial": _scores_dict(self.report.scores),
            "trajectoire": [{"etape": e.libelle, **_scores_dict(e.scores)} for e in self.trajectoire],
            "semaines": [
                {
                    "numero": num,
                    "titre": SEMAINES[num][0],
                    "description": SEMAINES[num][1],
                    "actions": [a.to_dict() for a in actions],
                }
                for num, actions in self.par_semaine().items()
            ],
            "avertissements": list(self.report.warnings),
        }


def _scores_dict(s: Scores) -> dict:
    return {
        "global": s.global_score,
        "objets_obsoletes": s.stale_objects,
        "comptes_privilegies": s.privileged_accounts,
        "approbations": s.trusts,
        "anomalies": s.anomalies,
    }


# --- Logique de priorisation --------------------------------------------------

def gravite_effective(fiche_gravite: str, points: int) -> str:
    """Relève la gravité de la fiche si PingCastle attribue beaucoup de points."""
    gravite = fiche_gravite
    for seuil, niveau in SEUILS_POINTS:
        if points >= seuil and RANG_GRAVITE[niveau] < RANG_GRAVITE[gravite]:
            gravite = niveau
            break
    return gravite


def _fiche_generique(rule: RiskRule) -> Remediation:
    """Fiche par défaut pour une règle inconnue (version de PingCastle plus récente)."""
    return Remediation(
        risk_id=rule.risk_id,
        titre=rule.title or f"Règle {rule.risk_id}",
        danger=rule.rationale or "Règle non référencée dans la base de connaissances.",
        gravite="moyenne",
        impact="modere",          # par prudence : impact inconnu = vérifier avant d'agir
        effort="moyen",
        famille="info",
        mode="manuel",
        actions=("Consulter la description de la règle dans le rapport HTML de PingCastle et appliquer la solution proposée.",),
        verification="Relancer PingCastle ; la règle ne doit plus apparaître.",
    )


def _semaine(gravite: str, fiche: Remediation) -> tuple[int, str]:
    if fiche.projet:
        return PROJET, "Chantier de fond (migration, remplacement) : ne tient pas dans un plan de 4 semaines."
    semaine = MATRICE[(gravite, fiche.impact)]
    return semaine, f"Gravité {LABELS[gravite].lower()} × impact production {LABELS[fiche.impact].lower()} → semaine {semaine}."


def _appliquer_dependances(actions: dict[str, PlannedAction]) -> None:
    """Une règle n'est jamais planifiée avant celles dont elle dépend.
    On répète jusqu'à stabilité (les chaînes de dépendances sont courtes)."""
    changed = True
    while changed:
        changed = False
        for action in actions.values():
            for dep_id in action.fiche.depend_de:
                dep = actions.get(dep_id)
                if dep and dep.semaine > action.semaine:
                    action.semaine = dep.semaine
                    action.justification += f" Reportée en {SEMAINES[dep.semaine][0].split(' —')[0].lower()} car elle dépend de {dep_id}."
                    changed = True


def _cle_tri(action: PlannedAction) -> tuple:
    return (
        action.semaine,
        RANG_GRAVITE[action.gravite],
        -action.rule.points,
        RANG_IMPACT[action.fiche.impact],
        action.rule.risk_id,
    )


def _ordonner(actions: list[PlannedAction]) -> list[PlannedAction]:
    """Tri par semaine puis priorité, en garantissant qu'une dépendance passe avant."""
    restantes = sorted(actions, key=_cle_tri)
    ids = {a.rule.risk_id for a in actions}
    ordonnees: list[PlannedAction] = []
    faites: set[str] = set()
    while restantes:
        for i, action in enumerate(restantes):
            deps = [d for d in action.fiche.depend_de if d in ids]
            if all(d in faites for d in deps):
                ordonnees.append(restantes.pop(i))
                faites.add(action.rule.risk_id)
                break
        else:  # cycle (ne devrait pas arriver) : on garde l'ordre de priorité
            ordonnees.extend(restantes)
            break
    for i, action in enumerate(ordonnees, start=1):
        action.ordre = i
    return ordonnees


def _scores_restants(rules: list[RiskRule]) -> Scores:
    totals = {"StaleObjects": 0, "PrivilegedAccounts": 0, "Trusts": 0, "Anomalies": 0}
    for r in rules:
        if r.category in totals:
            totals[r.category] += r.points
    capped = {k: min(v, CATEGORY_SCORE_CAP) for k, v in totals.items()}
    return Scores(
        global_score=max(capped.values()),
        stale_objects=capped["StaleObjects"],
        privileged_accounts=capped["PrivilegedAccounts"],
        trusts=capped["Trusts"],
        anomalies=capped["Anomalies"],
    )


def _trajectoire(report: AuditReport, actions: list[PlannedAction]) -> list[Etape]:
    """Score PingCastle attendu après chaque semaine (si toutes ses actions sont faites).
    On part des scores annoncés par le rapport et on retire les points corrigés."""
    initial = report.scores
    etapes = [Etape("Situation initiale", initial)]
    for semaine in (1, 2, 3, 4):
        restantes = _scores_restants([a.rule for a in actions if a.semaine > semaine])
        # Si le rapport est incohérent (règles personnalisées, rapport retouché), on ne
        # promet jamais un score supérieur au score de départ.
        borne = Scores(
            stale_objects=min(restantes.stale_objects, initial.stale_objects),
            privileged_accounts=min(restantes.privileged_accounts, initial.privileged_accounts),
            trusts=min(restantes.trusts, initial.trusts),
            anomalies=min(restantes.anomalies, initial.anomalies),
        )
        borne.global_score = max(borne.by_category().values())
        etapes.append(Etape(f"Après la semaine {semaine}", borne))
    return etapes


def build_plan(report: AuditReport) -> RemediationPlan:
    """Construit le plan de remédiation complet à partir d'un rapport analysé."""
    planned: dict[str, PlannedAction] = {}
    for rule in report.rules:
        fiche = get_remediation(rule.risk_id)
        generique = fiche is None
        if generique:
            fiche = _fiche_generique(rule)
        gravite = gravite_effective(fiche.gravite, rule.points)
        semaine, justification = _semaine(gravite, fiche)
        if gravite != fiche.gravite:
            justification = f"Gravité relevée à « {gravite} » ({rule.points} points PingCastle). " + justification
        planned[rule.risk_id] = PlannedAction(rule, fiche, semaine, gravite, justification, generique)

    _appliquer_dependances(planned)
    actions = _ordonner(list(planned.values()))
    return RemediationPlan(report=report, actions=actions, trajectoire=_trajectoire(report, actions))


# --- Interface en ligne de commande ------------------------------------------

def _print_plan(plan: RemediationPlan) -> None:
    r = plan.report
    print("=" * 78)
    print(f" Plan de remédiation — {r.domain.fqdn or '?'}")
    print("=" * 78)
    print(" Trajectoire du score PingCastle (0 = parfait) :")
    for etape in plan.trajectoire:
        s = etape.scores
        print(f"   {etape.libelle:<22} global {s.global_score:>3}/100   "
              f"(obsolètes {s.stale_objects}, privilèges {s.privileged_accounts}, "
              f"approbations {s.trusts}, anomalies {s.anomalies})")
    print()
    for num, actions in plan.par_semaine().items():
        if not actions:
            continue
        titre, desc = SEMAINES[num]
        print(f"### {titre} — {len(actions)} action(s)")
        print(f"    {desc}")
        for a in actions:
            print(f"  {a.ordre:>3}. [{a.gravite[:4].upper():<4}|impact {a.fiche.impact:<6}] "
                  f"{a.rule.risk_id:<30} {a.fiche.titre[:60]}")
        print()
    if r.warnings:
        print("Avertissements :")
        for w in r.warnings:
            print(f"  ! {w}")


def main(argv: Optional[list[str]] = None) -> int:
    _force_utf8_console()
    ap = argparse.ArgumentParser(prog="python -m adremedy.scoring",
                                 description="Génère le plan de remédiation priorisé d'un rapport PingCastle.")
    ap.add_argument("rapport", help="fichier ad_hc_<domaine>.xml produit par PingCastle")
    ap.add_argument("--json", metavar="FICHIER", help="exporter le plan complet en JSON")
    args = ap.parse_args(argv)
    try:
        plan = build_plan(parse_file(args.rapport))
    except ReportFormatError as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 2
    _print_plan(plan)
    if args.json:
        Path(args.json).write_text(json.dumps(plan.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nPlan JSON écrit dans {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
