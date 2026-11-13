"""Cohérence entre les fiches, data/prerequis.yaml, les scripts PowerShell et la documentation."""
import re
from pathlib import Path

import pytest
import yaml

from adremedy.knowledge import load_knowledge

ROOT = Path(__file__).resolve().parent.parent
PREREQUIS = yaml.safe_load((ROOT / "data" / "prerequis.yaml").read_text(encoding="utf-8"))
SCRIPTS_PS = sorted((ROOT / "scripts").glob("*.ps1"))


def test_every_family_has_prerequisites():
    familles_utilisees = {f.famille for f in load_knowledge().values()}
    decrites = set(PREREQUIS["familles"])
    assert sorted(familles_utilisees - decrites) == [], "familles sans prérequis"
    assert sorted(decrites - familles_utilisees) == [], "prérequis décrits pour une famille inutilisée"


def test_prerequisites_reference_known_components_rights_and_places():
    composants, droits = set(PREREQUIS["composants"]), set(PREREQUIS["droits"])
    for nom, p in PREREQUIS["familles"].items():
        assert set(p["modules"]) <= composants, nom
        assert p["droits"] in droits, nom
        assert p["lieu"] in {"poste_admin", "dc", "serveur"}, nom


def test_check_script_knows_every_rsat_component():
    script = (ROOT / "scripts" / "Test-PrerequisAD.ps1").read_text(encoding="utf-8-sig")
    for nom, c in PREREQUIS["composants"].items():
        if c["client"].startswith("Rsat."):
            assert c["client"] in script, f"{nom} : capacité {c['client']} absente du script"
            for feature in c["serveur"].split(", "):
                assert f"'{feature}'" in script, f"{nom} : fonctionnalité {feature} absente du script"


def test_installation_guide_mentions_every_rsat_component():
    guide = (ROOT / "docs" / "guides" / "installation.md").read_text(encoding="utf-8")
    for c in PREREQUIS["composants"].values():
        if c["client"].startswith("Rsat."):
            assert c["client"] in guide


@pytest.mark.parametrize("script", SCRIPTS_PS, ids=lambda p: p.name)
def test_powershell_scripts_are_utf8_with_bom_and_crlf(script):
    # Windows PowerShell 5.1 lit un .ps1 sans BOM en ANSI : les accents seraient corrompus.
    raw = script.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf"), "BOM UTF-8 manquant"
    assert b"\n" not in raw.replace(b"\r\n", b""), "fins de ligne non CRLF"
    raw.decode("utf-8-sig")


@pytest.mark.parametrize("script", SCRIPTS_PS, ids=lambda p: p.name)
def test_powershell_scripts_have_help_block(script):
    text = script.read_text(encoding="utf-8-sig")
    assert re.search(r"\.SYNOPSIS", text) and re.search(r"\.EXAMPLE", text)
