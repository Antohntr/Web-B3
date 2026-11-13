r"""
Génère un rapport PingCastle FICTIF (domaine lab.adremedy.local) au format
XML officiel, pour les tests et les démonstrations sans données réelles.

Les règles, catégories, points et modèles de phrases viennent du catalogue
officiel ; les noms de comptes, serveurs et GPO sont inventés.

Usage :
    python tools\generate_sample_report.py samples\ad_hc_lab.adremedy.local.xml
"""
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
CATALOG = json.loads((ROOT / "data" / "pingcastle_catalog.json").read_text(encoding="utf-8"))["rules"]

DOMAIN = "lab.adremedy.local"
DN = "DC=lab,DC=adremedy,DC=local"

# Règles typiques d'un audit de PME, avec les objets concernés.
# Chaque détail fournit les valeurs des {0}, {1}... du modèle officiel.
SCENARIO = {
    "S-Inactive":               {"count": 18, "threshold": 15},
    "S-PwdNeverExpires":        {"details": [[f"CN={u},OU=Utilisateurs,{DN}"] for u in ("jdupont", "mking", "compta2", "scanner")]},
    "S-DesEnabled":             {"details": [[f"CN=svc_legacy,OU=Services,{DN}"]]},
    "S-SMB-v1":                 {"details": [["DC01"]]},
    "S-OldNtlm":                {"details": [["Default Domain Controllers Policy", "2"]]},
    "S-NoPreAuth":              {"details": [["test_user", "2019-03-11", "2021-06-02"]]},
    "S-DC-SubnetMissing":       {"details": [["DC02", "10.20.0.12"]]},
    "P-Kerberoasting":          {"details": [["svc_sql", "Domain Admins", "MSSQLSvc/SQL01.lab.adremedy.local:1433"]]},
    "P-UnconstrainedDelegation": {"details": [[f"CN=APP01,OU=Serveurs,{DN}", "APP01"]]},
    "P-ServiceDomainAdmin":     {"details": [[f"CN=svc_backup,OU=Services,{DN}"]]},
    "P-ProtectedUsers":         {"details": [["Administrateur"], ["adm_jdupont"]]},
    "P-SchemaAdmin":            {},
    "P-RecycleBin":             {},
    "P-Delegated":              {"details": [[f"CN=adm_jdupont,OU=Admins,{DN}", "Not sensitive"]]},
    "A-Krbtgt":                 {"count": 1460, "points": 50},
    "A-LAPS-Not-Installed":     {},
    "A-MinPwdLen":              {"details": [["Default Domain Policy"]]},
    "A-AuditDC":                {"details": [["Simple", "Audit Logon", "Not enabled", "Detect brute force", "DC01"]]},
    "A-DCLdapSign":             {"details": [["DC01"], ["DC02"]]},
    "A-NullSession":            {"details": [["DC02"]]},
    "A-LMHashAuthorized":       {"details": [["Default Domain Policy", "NoLMHash"]]},
    "A-BackupMetadata":         {"count": 210},
    "A-PwdGPO":                 {"details": [["Mappage lecteurs", "admin_local", "********"]]},
    "A-ReversiblePwd":          {"details": [["Ancienne politique MDP"]]},
    "A-SMB2SignatureNotRequired": {"details": [["DC02"]]},
}


def fill(template: str, values: dict) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(values.get(m.group(1), "?")), template)


def rule_xml(risk_id: str, cfg: dict) -> tuple[str, str, int]:
    info = CATALOG[risk_id]
    points = cfg.get("points", info["possible_points"][0] if info["possible_points"] else 0)
    defaults = {"count": len(cfg.get("details", [])) or 1, "threshold": 10, "0": len(cfg.get("details", [])) or 1}
    rationale = fill(info["rationale"], {**defaults, **cfg})
    lines = [
        "    <HealthcheckRiskRule>",
        f"      <Points>{points}</Points>",
        f"      <Category>{info['category']}</Category>",
        f"      <Model>{info['model']}</Model>",
        f"      <RiskId>{escape(risk_id)}</RiskId>",
        f"      <Rationale>{escape(rationale)}</Rationale>",
    ]
    if cfg.get("details"):
        lines.append("      <Details>")
        for values in cfg["details"]:
            text = fill(info["detail"], {str(i): v for i, v in enumerate(values)})
            lines.append(f"        <string>{escape(text)}</string>")
        lines.append("      </Details>")
    lines.append("    </HealthcheckRiskRule>")
    return "\n".join(lines), info["category"], points


def main(out: Path) -> None:
    totals = {"StaleObjects": 0, "PrivilegedAccounts": 0, "Trusts": 0, "Anomalies": 0}
    blocks = []
    for risk_id, cfg in SCENARIO.items():
        xml, cat, pts = rule_xml(risk_id, cfg)
        blocks.append(xml)
        totals[cat] += pts
    capped = {k: min(v, 100) for k, v in totals.items()}

    doc = f"""<?xml version="1.0" encoding="utf-8"?>
<HealthcheckData xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <EngineVersion>3.4.0.0 (RAPPORT FICTIF)</EngineVersion>
  <GenerationDate>2026-10-14T09:12:45.1234567+02:00</GenerationDate>
  <IsPrivilegedMode>false</IsPrivilegedMode>
  <MaturityLevel>1</MaturityLevel>
  <DomainFQDN>{DOMAIN}</DomainFQDN>
  <NetBIOSName>LAB</NetBIOSName>
  <ForestFQDN>{DOMAIN}</ForestFQDN>
  <DomainSid>S-1-5-21-1111111111-2222222222-3333333333</DomainSid>
  <DomainFunctionalLevel>7</DomainFunctionalLevel>
  <ForestFunctionalLevel>7</ForestFunctionalLevel>
  <NumberOfDC>2</NumberOfDC>
  <GlobalScore>{max(capped.values())}</GlobalScore>
  <StaleObjectsScore>{capped['StaleObjects']}</StaleObjectsScore>
  <PrivilegiedGroupScore>{capped['PrivilegedAccounts']}</PrivilegiedGroupScore>
  <TrustScore>{capped['Trusts']}</TrustScore>
  <AnomalyScore>{capped['Anomalies']}</AnomalyScore>
  <RiskRules>
{chr(10).join(blocks)}
  </RiskRules>
</HealthcheckData>
"""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"Rapport fictif écrit : {out} ({len(SCENARIO)} règles, score global {max(capped.values())})")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "samples" / f"ad_hc_{DOMAIN}.xml")
