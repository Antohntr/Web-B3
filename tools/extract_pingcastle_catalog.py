r"""
Outil de développement : extrait le catalogue officiel des règles PingCastle
depuis le code source (https://github.com/netwrix/pingcastle).

Usage :
    git clone --depth 1 https://github.com/netwrix/pingcastle.git $env:TEMP\pingcastle
    python tools\extract_pingcastle_catalog.py $env:TEMP\pingcastle data\pingcastle_catalog.json

Le fichier produit sert de référence : il liste les ~190 règles connues
(identifiant, catégorie, modèle de risque, points possibles, références
ANSSI/MITRE, textes officiels en anglais). Les textes restent la propriété
de PingCastle (licence Non-Profit OSL) et sont cités à titre de référence.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET  # fichier de confiance (dépôt officiel), pas une entrée utilisateur
from datetime import date
from pathlib import Path

RE_MODEL = re.compile(r'\[RuleModel\("([^"]+)",\s*RiskRuleCategory\.(\w+),\s*RiskModelCategory\.(\w+)\)\]')
RE_COMPUT = re.compile(r'\[RuleComputation\(RuleComputationType\.(\w+),\s*(\d+)(?:,\s*Threshold:\s*(\d+))?')
RE_MATURITY = re.compile(r'\[RuleMaturityLevel\((\d)\)\]')
RE_ANSSI = re.compile(r'\[RuleANSSI\("([^"]+)"')
RE_DURANSSI = re.compile(r'\[RuleDurANSSI\((\d),\s*"([^"]+)"')
RE_MITRE_T = re.compile(r'\[RuleMitreAttackTechnique\(MitreAttackTechnique\.(\w+)\)\]')
RE_MITRE_M = re.compile(r'\[RuleMitreAttackMitigation\(MitreAttackMitigation\.(\w+)\)\]')
RE_CLASS = re.compile(r'class\s+(\w+)\s*:')

TEXT_FIELDS = ["Title", "Description", "Rationale", "Solution", "TechnicalExplanation", "Documentation", "Detail"]


def load_texts(resx_path: Path) -> dict:
    texts = {}
    for data in ET.parse(resx_path).getroot().findall("data"):
        value = data.find("value")
        texts[data.get("name")] = (value.text or "").strip() if value is not None else ""
    return texts


def main(repo: Path, out: Path) -> None:
    rules_dir = repo / "PingCastleCommon" / "Healthcheck" / "Rules"
    texts = load_texts(rules_dir / "RuleDescription.resx")
    catalog = {}
    for cs in sorted(rules_dir.glob("*.cs")):
        src = cs.read_text(encoding="utf-8-sig")
        m = RE_MODEL.search(src)
        if not m:
            continue
        risk_id, category, model = m.groups()
        key = risk_id.replace("-", "_").replace("$", "_")
        computations = [
            {"type": t, "points": int(p), "threshold": int(th) if th else None}
            for t, p, th in RE_COMPUT.findall(src)
        ]
        entry = {
            "risk_id": risk_id,
            "category": category,
            "model": model,
            "possible_points": sorted({c["points"] for c in computations}, reverse=True),
            "maturity_level": int(RE_MATURITY.search(src).group(1)) if RE_MATURITY.search(src) else None,
            "anssi": RE_ANSSI.findall(src) + [f"{lvl}:{name}" for lvl, name in RE_DURANSSI.findall(src)],
            "mitre_techniques": RE_MITRE_T.findall(src),
            "mitre_mitigations": RE_MITRE_M.findall(src),
            "source_class": RE_CLASS.search(src).group(1),
        }
        for field in TEXT_FIELDS:
            entry[field.lower()] = texts.get(f"{key}_{field}", "")
        catalog[risk_id] = entry

    payload = {
        "source": "https://github.com/netwrix/pingcastle",
        "license_note": "Textes officiels PingCastle (Non-Profit OSL), cités à titre de référence.",
        "extracted_on": date.today().isoformat(),
        "rule_count": len(catalog),
        "rules": dict(sorted(catalog.items())),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(catalog)} règles extraites -> {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
