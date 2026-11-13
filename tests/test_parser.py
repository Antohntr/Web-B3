"""Tests du Jalon 1 : lecture des rapports PingCastle (python -m pytest)."""
import json
from datetime import timedelta
from pathlib import Path

import pytest

from adremedy.catalog import load_catalog
from adremedy.parser import ReportFormatError, main, parse_bytes, parse_dotnet_date, parse_file

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "ad_hc_lab.adremedy.local.xml"


def make_report(rules_xml: str, scores=(0, 0, 0, 0, 0), extra: str = "") -> bytes:
    g, s, p, t, a = scores
    return f"""<?xml version="1.0" encoding="utf-8"?>
<HealthcheckData>
  <DomainFQDN>test.local</DomainFQDN>{extra}
  <GlobalScore>{g}</GlobalScore><StaleObjectsScore>{s}</StaleObjectsScore>
  <PrivilegiedGroupScore>{p}</PrivilegiedGroupScore><TrustScore>{t}</TrustScore>
  <AnomalyScore>{a}</AnomalyScore>
  <RiskRules>{rules_xml}</RiskRules>
</HealthcheckData>""".encode()


def rule(risk_id="S-Inactive", category="StaleObjects", points=10, details=("x",)):
    det = "".join(f"<string>{d}</string>" for d in details)
    det = f"<Details>{det}</Details>" if details else ""
    return (f"<HealthcheckRiskRule><Points>{points}</Points><Category>{category}</Category>"
            f"<Model>InactiveUserOrComputer</Model><RiskId>{risk_id}</RiskId>"
            f"<Rationale>constat</Rationale>{det}</HealthcheckRiskRule>")


# --- Rapport d'exemple complet --------------------------------------------

def test_sample_report_is_parsed_completely():
    report = parse_file(SAMPLE)
    assert report.domain.fqdn == "lab.adremedy.local"
    assert report.domain.netbios_name == "LAB"
    assert report.domain.number_of_dc == 2
    assert len(report.rules) == 25
    assert all(r.known for r in report.rules)
    assert report.scores.global_score == 100
    assert report.warnings == []  # rapport cohérent : aucun avertissement


def test_rules_are_sorted_by_points_descending():
    points = [r.points for r in parse_file(SAMPLE).rules]
    assert points == sorted(points, reverse=True)


def test_details_and_titles_are_extracted():
    report = parse_file(SAMPLE)
    kerb = next(r for r in report.rules if r.risk_id == "P-Kerberoasting")
    assert "svc_sql" in kerb.details[0]
    assert kerb.title.startswith("Check if admin accounts")
    assert kerb.category_label == "Comptes à privilèges"


def test_recomputed_scores_match_pingcastle_formula():
    report = parse_file(SAMPLE)
    assert report.recomputed_scores() == report.scores


# --- Sécurité ------------------------------------------------------------

def test_xxe_external_entity_is_refused():
    evil = b"""<?xml version="1.0"?>
<!DOCTYPE r [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>
<HealthcheckData><DomainFQDN>&xxe;</DomainFQDN></HealthcheckData>"""
    with pytest.raises(ReportFormatError, match="interdites"):
        parse_bytes(evil)


def test_billion_laughs_is_refused():
    bomb = b"""<?xml version="1.0"?>
<!DOCTYPE l [<!ENTITY a "aaaaaaaaaa"><!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;&a;&a;">]>
<HealthcheckData><DomainFQDN>&b;</DomainFQDN></HealthcheckData>"""
    with pytest.raises(ReportFormatError):
        parse_bytes(bomb)


def test_oversized_file_is_refused(monkeypatch):
    monkeypatch.setattr("adremedy.parser.MAX_FILE_SIZE", 100)
    with pytest.raises(ReportFormatError, match="volumineux"):
        parse_bytes(b"<HealthcheckData>" + b" " * 200 + b"</HealthcheckData>")


# --- Mauvais fichiers ----------------------------------------------------

@pytest.mark.parametrize("content, message", [
    (b"", "vide"),
    (b"pas du xml", "XML invalide"),
    (b"<!DOCTYPE html><html><body>rapport</body></html>", "rapport HTML"),
    (b"<CloudHealthCheck></CloudHealthCheck>", "racine"),
])
def test_invalid_files_give_clear_french_errors(content, message):
    with pytest.raises(ReportFormatError, match=message):
        parse_bytes(content)


def test_missing_file():
    with pytest.raises(ReportFormatError, match="introuvable"):
        parse_file("/chemin/inexistant.xml")


# --- Robustesse face aux versions de PingCastle ---------------------------

def test_unknown_rule_is_kept_and_flagged():
    report = parse_bytes(make_report(rule("Z-FuturRule"), scores=(10, 10, 0, 0, 0)))
    assert report.rules[0].risk_id == "Z-FuturRule"
    assert report.rules[0].known is False
    assert any("absente du catalogue" in w for w in report.warnings)


def test_unknown_category_becomes_unknown():
    report = parse_bytes(make_report(rule(category="Quantum")))
    assert report.rules[0].category == "Unknown"
    assert any("catégorie inconnue" in w for w in report.warnings)


def test_non_numeric_points_do_not_crash():
    report = parse_bytes(make_report(rule(points="beaucoup")))
    assert report.rules[0].points == 0
    assert any("non numérique" in w for w in report.warnings)


def test_report_without_details_is_flagged():
    report = parse_bytes(make_report(rule(details=()), scores=(10, 10, 0, 0, 0)))
    assert any("niveau de détail réduit" in w for w in report.warnings)


def test_score_mismatch_is_flagged():
    report = parse_bytes(make_report(rule(points=10), scores=(50, 50, 0, 0, 0)))
    assert any("ne correspondent pas" in w for w in report.warnings)


def test_report_without_rules_section():
    report = parse_bytes(b"<HealthcheckData><DomainFQDN>a.local</DomainFQDN></HealthcheckData>")
    assert report.rules == []
    assert any("RiskRules" in w for w in report.warnings)


def test_namespaced_xml_is_accepted():
    xml = make_report(rule(), scores=(10, 10, 0, 0, 0)).replace(
        b"<HealthcheckData>", b'<HealthcheckData xmlns="urn:pingcastle">')
    assert parse_bytes(xml).domain.fqdn == "test.local"


def test_scores_are_capped_at_100_per_category():
    rules = "".join(rule(f"S-R{i}", points=40) for i in range(4))  # 160 points
    report = parse_bytes(make_report(rules))
    assert report.recomputed_scores().stale_objects == 100


def test_dotnet_dates_with_seven_decimals():
    d = parse_dotnet_date("2026-10-14T09:12:45.1234567+02:00")
    assert (d.year, d.hour, d.microsecond) == (2026, 9, 123456)
    assert d.utcoffset() == timedelta(hours=2)
    assert parse_dotnet_date("2026-10-14T09:12:45Z").utcoffset() == timedelta(0)
    assert parse_dotnet_date("n'importe quoi") is None


# --- Catalogue et ligne de commande --------------------------------------

def test_catalog_contains_official_rules():
    catalog = load_catalog()
    assert len(catalog) >= 180
    assert catalog["S-OldNtlm"]["category"] == "StaleObjects"


def test_cli_success_and_json_export(tmp_path, capsys):
    out = tmp_path / "rapport.json"
    assert main([str(SAMPLE), "--details", "--json", str(out)]) == 0
    assert "lab.adremedy.local" in capsys.readouterr().out
    data = json.loads(out.read_text(encoding="utf-8"))
    assert len(data["rules"]) == 25


def test_cli_error_returns_code_2(tmp_path, capsys):
    bad = tmp_path / "bad.xml"
    bad.write_text("<html></html>", encoding="utf-8")
    assert main([str(bad)]) == 2
    assert "Erreur" in capsys.readouterr().err
