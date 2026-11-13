"""Tests de la base de connaissances (Jalon 2)."""
import pytest

from adremedy.catalog import load_catalog
from adremedy.knowledge import (EFFORTS, GRAVITES, IMPACTS, MODES, KnowledgeError, _validate,
                                    load_knowledge)


def test_every_pingcastle_rule_has_a_remediation_sheet():
    kb, catalog = load_knowledge(), load_catalog()
    assert sorted(set(catalog) - set(kb)) == [], "règles PingCastle sans fiche"
    assert sorted(set(kb) - set(catalog)) == [], "fiches sans règle PingCastle"
    assert len(kb) == 187


def test_sheets_use_only_allowed_values():
    for fiche in load_knowledge().values():
        assert fiche.gravite in GRAVITES
        assert fiche.impact in IMPACTS
        assert fiche.effort in EFFORTS
        assert fiche.mode in MODES
        assert fiche.titre and fiche.danger and fiche.verification and fiche.actions


def test_dependencies_reference_existing_rules():
    kb = load_knowledge()
    for fiche in kb.values():
        for dep in fiche.depend_de:
            assert dep in kb and dep != fiche.risk_id


def test_sheets_are_written_in_french():
    # Contrôle simple : aucun titre ne reprend tel quel le titre anglais officiel.
    kb, catalog = load_knowledge(), load_catalog()
    same = [rid for rid, f in kb.items() if f.titre == catalog[rid]["title"]]
    assert same == []


@pytest.mark.parametrize("raw, message", [
    ({"titre": "x"}, "manquant"),
    ({**dict.fromkeys(("titre", "danger", "famille", "verification"), "x"),
      "gravite": "extrême", "impact": "faible", "effort": "faible", "mode": "auto", "actions": ["a"]}, "gravite"),
    ({**dict.fromkeys(("titre", "danger", "famille", "verification"), "x"),
      "gravite": "haute", "impact": "faible", "effort": "faible", "mode": "auto", "actions": []}, "actions"),
    ({**dict.fromkeys(("titre", "danger", "famille", "verification", "inventé"), "x"),
      "gravite": "haute", "impact": "faible", "effort": "faible", "mode": "auto", "actions": ["a"]}, "inconnu"),
])
def test_invalid_sheets_are_rejected(raw, message):
    with pytest.raises(KnowledgeError, match=message):
        _validate("X-Test", raw, "test.yaml")


def test_explications_completes():
    """Chaque fiche a ses trois rubriques d'explication, assez développées sans être un roman."""
    from adremedy.knowledge import load_knowledge
    for rid, f in load_knowledge().items():
        e = f.explication
        assert e is not None, rid
        for texte in (e.quoi, e.exploitation, e.consequence):
            assert 30 <= len(texte) <= 600, (rid, texte)


def test_explications_affichees():
    from adremedy.generator import generer_script_regle
    from adremedy.web import create_app
    page = create_app({"TESTING": True}).test_client().get("/fiches/S-OldNtlm").get_data(as_text=True)
    assert "Comment un attaquant l" in page and "PetitPotam" in page
    assert "CE QU'IL OBTIENT" in generer_script_regle("S-OldNtlm").contenu
