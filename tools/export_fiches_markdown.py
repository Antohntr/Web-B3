r"""
Génère docs/annexes/fiches-remediation.md : les 187 fiches de remédiation en un seul
document lisible (annexe du rapport de projet).

Usage :
    python tools\export_fiches_markdown.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from adremedy.catalog import load_catalog  # noqa: E402
from adremedy.knowledge import LABELS, load_knowledge  # noqa: E402
from adremedy.models import CATEGORIES  # noqa: E402
from adremedy.scoring import MATRICE, PROJET, SEMAINES  # noqa: E402


def md(text: str) -> str:
    """Échappe les caractères que Markdown interpréterait (balises <...>, barres de tableau)."""
    return text.replace("\\", "\\\\").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")


def semaine_par_defaut(fiche) -> str:
    if fiche.projet:
        return SEMAINES[PROJET][0]
    return SEMAINES[MATRICE[(fiche.gravite, fiche.impact)]][0].split(" —")[0]


def main() -> None:
    kb, catalog = load_knowledge(), load_catalog()
    lines = [
        "# Fiches de remédiation PingCastle",
        "",
        f"{len(kb)} règles couvertes. Document généré automatiquement depuis `data/remediation/*.yaml` "
        "et `data/explications.yaml` par `tools/export_fiches_markdown.py` : ne pas modifier à la main.",
        "",
        "La semaine indiquée est celle par défaut ; elle peut avancer si PingCastle attribue beaucoup "
        "de points, ou reculer pour respecter une dépendance.",
        "",
    ]
    for cat_key, cat_label in CATEGORIES.items():
        ids = sorted(rid for rid in kb if catalog.get(rid, {}).get("category") == cat_key)
        if not ids:
            continue
        lines += [f"## {cat_label} ({len(ids)} règles)", "", "| Règle | Titre | Gravité | Impact | Mode | Semaine |", "|---|---|---|---|---|---|"]
        for rid in ids:
            f = kb[rid]
            lines.append(f"| [`{rid}`](#{rid.lower().replace('$', '')}) | {md(f.titre)} | {LABELS[f.gravite]} | "
                         f"{LABELS[f.impact]} | {LABELS[f.mode]} | {semaine_par_defaut(f)} |")
        lines.append("")
        for rid in ids:
            f = kb[rid]
            lines += [f"### {rid}", "", f"**{md(f.titre)}**", "", f"*En bref :* {md(f.danger)}", ""]
            if f.explication:
                lines += ["**Comprendre la faille**", "",
                          f"- *Ce que c'est :* {md(f.explication.quoi)}",
                          f"- *Comment un attaquant l'exploite :* {md(f.explication.exploitation)}",
                          f"- *Ce qu'il obtient :* {md(f.explication.consequence)}", ""]
            lines += [
                      f"Gravité **{LABELS[f.gravite]}** · Impact production **{LABELS[f.impact]}** · "
                      f"Effort **{LABELS[f.effort]}** · {LABELS[f.mode]} · Semaine par défaut : {semaine_par_defaut(f)}", "",
                      "**Actions :**", ""]
            lines += [f"{i}. {md(a)}" for i, a in enumerate(f.actions, 1)]
            if f.precautions:
                lines += ["", "**Précautions :**", ""] + [f"- {md(p)}" for p in f.precautions]
            lines += ["", f"**Vérification :** {md(f.verification)}", ""]
            if f.depend_de:
                lines += [f"**À traiter après :** {', '.join(f.depend_de)}", ""]
    out = ROOT / "docs" / "annexes" / "fiches-remediation.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(kb)} fiches exportées -> {out}")


if __name__ == "__main__":
    main()
