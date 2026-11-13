"""Tests du moteur de priorisation (Jalon 2)."""
import json
from pathlib import Path

import pytest

from adremedy.catalog import load_catalog
from adremedy.knowledge import load_knowledge
from adremedy.models import AuditReport, DomainInfo, RiskRule, Scores
from adremedy.parser import parse_file
from adremedy.scoring import MATRICE, PROJET, build_plan, gravite_effective, main

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "ad_hc_lab.adremedy.local.xml"


def report_with(*rules: RiskRule) -> AuditReport:
    return AuditReport(domain=DomainInfo(fqdn="t.local"), scores=Scores(), rules=list(rules))


def rule(risk_id: str, points: int = 0, category: str = "Anomalies") -> RiskRule:
    return RiskRule(risk_id=risk_id, category=category, model="x", points=points)


def week_of(plan, risk_id):
    return next(a.semaine for a in plan.actions if a.rule.risk_id == risk_id)


# --- Matrice ---------------------------------------------------------------

def test_matrix_covers_every_combination():
    for g in ("critique", "haute", "moyenne", "faible"):
        for i in ("faible", "modere", "eleve"):
            assert MATRICE[(g, i)] in (1, 2, 3, 4)


@pytest.mark.parametrize("risk_id, expected_week", [
    ("A-PwdGPO", 1),          # critique, impact faible -> quick win
    ("A-NoGPOLLMNR", 1),      # 0 point mais gravité haute : planifiée quand même en S1
    ("A-MinPwdLen", 2),       # haute, impact modéré
    ("S-OldNtlm", 3),         # haute, impact élevé (NTLMv1)
    ("S-DC-SubnetMissing", 4),  # faible
    ("S-OS-XP", PROJET),      # migration de parc : projet structurant
])
def test_rules_land_in_expected_week(risk_id, expected_week):
    assert week_of(build_plan(report_with(rule(risk_id))), risk_id) == expected_week


def test_points_raise_gravity_but_never_lower_it():
    assert gravite_effective("moyenne", 50) == "critique"
    assert gravite_effective("faible", 25) == "haute"
    assert gravite_effective("critique", 0) == "critique"
    assert gravite_effective("haute", 10) == "haute"


def test_high_points_move_rule_earlier():
    # S-C-Inactive : gravité moyenne -> S2 ; avec 30 points -> haute -> S1
    assert week_of(build_plan(report_with(rule("S-C-Inactive", 5))), "S-C-Inactive") == 2
    assert week_of(build_plan(report_with(rule("S-C-Inactive", 30))), "S-C-Inactive") == 1


# --- Dépendances -----------------------------------------------------------

def test_dependent_rule_is_never_planned_before_its_dependency():
    # A-SMB2SignatureNotRequired (S2) dépend de A-SMB2SignatureNotEnabled (S1) : ordre respecté
    plan = build_plan(report_with(rule("A-SMB2SignatureNotRequired"), rule("A-SMB2SignatureNotEnabled")))
    order = [a.rule.risk_id for a in plan.actions]
    assert order.index("A-SMB2SignatureNotEnabled") < order.index("A-SMB2SignatureNotRequired")


def test_dependency_pushes_rule_to_later_week():
    # A-NullSession seule : haute × faible -> semaine 1
    assert week_of(build_plan(report_with(rule("A-NullSession"))), "A-NullSession") == 1
    # Elle dépend de A-AnonymousAuthorizedGPO (moyenne × faible -> semaine 2) : elle est reportée
    plan = build_plan(report_with(rule("A-NullSession"), rule("A-AnonymousAuthorizedGPO")))
    assert week_of(plan, "A-NullSession") == 2
    action = next(a for a in plan.actions if a.rule.risk_id == "A-NullSession")
    assert "dépend de A-AnonymousAuthorizedGPO" in action.justification


def test_dependency_order_within_same_week():
    plan = build_plan(report_with(rule("S-KerberosArmoring"), rule("S-KerberosArmoringDC")))
    order = [a.rule.risk_id for a in plan.actions]
    assert order.index("S-KerberosArmoringDC") < order.index("S-KerberosArmoring")


def test_dependency_in_project_lane_pushes_dependent_to_project():
    plan = build_plan(report_with(rule("S-FunctionalLevel1"), rule("S-DC-2008")))
    assert week_of(plan, "S-FunctionalLevel1") == PROJET


# --- Règles inconnues, rapport complet --------------------------------------

def test_unknown_rule_gets_a_cautious_generic_sheet():
    plan = build_plan(report_with(RiskRule("Z-Nouvelle", "Anomalies", "x", 15, rationale="constat", known=False)))
    action = plan.actions[0]
    assert action.fiche_generique and action.fiche.mode == "manuel" and action.fiche.impact == "modere"
    assert action.gravite == "moyenne" and action.semaine == 2


def test_plan_handles_all_187_rules_at_once():
    catalog = load_catalog()
    rules = [rule(rid, max(r["possible_points"] or [0]), r["category"]) for rid, r in catalog.items()]
    plan = build_plan(report_with(*rules))
    assert len(plan.actions) == 187
    assert [a.ordre for a in plan.actions] == list(range(1, 188))
    assert all(1 <= a.semaine <= PROJET for a in plan.actions)
    assert not any(a.fiche_generique for a in plan.actions)
    # aucune règle planifiée avant une de ses dépendances
    position = {a.rule.risk_id: a.ordre for a in plan.actions}
    for a in plan.actions:
        for dep in a.fiche.depend_de:
            assert position[dep] < a.ordre, f"{a.rule.risk_id} avant {dep}"


# --- Trajectoire du score ----------------------------------------------------

def test_score_trajectory_decreases_week_after_week():
    plan = build_plan(parse_file(SAMPLE))
    scores = [e.scores.global_score for e in plan.trajectoire]
    assert scores[0] == 100
    assert scores == sorted(scores, reverse=True)
    assert scores[-1] == 0  # le rapport d'exemple ne contient aucun projet structurant


def test_project_rules_remain_in_final_score():
    report = report_with(rule("S-OS-XP", 20, "StaleObjects"), rule("A-PwdGPO", 20))
    report.scores = Scores(global_score=20, stale_objects=20, anomalies=20)
    final = build_plan(report).trajectoire[-1].scores
    assert final.stale_objects == 20 and final.anomalies == 0


def test_trajectory_never_exceeds_initial_score():
    # Rapport incohérent : scores annoncés plus bas que la somme des points
    report = report_with(rule("S-OS-XP", 60, "StaleObjects"))
    report.scores = Scores(global_score=30, stale_objects=30)
    assert all(e.scores.global_score <= 30 for e in build_plan(report).trajectoire)


def test_every_action_explains_its_week():
    for a in build_plan(parse_file(SAMPLE)).actions:
        assert "semaine" in a.justification.lower() or "chantier" in a.justification.lower()


# --- Ligne de commande -------------------------------------------------------

def test_cli_json_export(tmp_path, capsys):
    out = tmp_path / "plan.json"
    assert main([str(SAMPLE), "--json", str(out)]) == 0
    assert "Semaine 1" in capsys.readouterr().out
    data = json.loads(out.read_text(encoding="utf-8"))
    assert sum(len(s["actions"]) for s in data["semaines"]) == 25
    assert data["trajectoire"][0]["global"] == 100
