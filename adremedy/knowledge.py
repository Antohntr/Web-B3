"""
Jalon 2 — Base de connaissances de remédiation.

Chaque règle PingCastle dispose d'une fiche en français (data/remediation/*.yaml) :
titre, danger, gravité, impact production, effort, famille de script, actions,
précautions, vérification. Ce module charge et VALIDE ces fiches : une faute de
frappe dans un fichier YAML est détectée immédiatement (et par les tests).
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from functools import lru_cache
from pathlib import Path
from typing import Optional

import yaml

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent / "data" / "remediation"

GRAVITES = ("critique", "haute", "moyenne", "faible")
IMPACTS = ("faible", "modere", "eleve")
EFFORTS = ("faible", "moyen", "eleve")
MODES = ("auto", "assiste", "manuel")

LABELS = {
    "critique": "Critique", "haute": "Haute", "moyenne": "Moyenne", "faible": "Faible",
    "modere": "Modéré", "eleve": "Élevé", "moyen": "Moyen",
    "auto": "Correction automatique", "assiste": "Correction assistée", "manuel": "Procédure guidée",
}

REQUIRED = ("titre", "danger", "gravite", "impact", "effort", "famille", "mode", "actions", "verification")
OPTIONAL = ("precautions", "projet", "depend_de")


class KnowledgeError(ValueError):
    """Fiche de remédiation invalide."""


@dataclass(frozen=True)
class Explication:
    """Explication détaillée d'une faille (data/explications.yaml)."""
    quoi: str            # ce que c'est
    exploitation: str    # comment un attaquant l'exploite
    consequence: str     # ce qu'il obtient


@dataclass(frozen=True)
class Remediation:
    risk_id: str
    titre: str
    danger: str
    gravite: str
    impact: str
    effort: str
    famille: str
    mode: str
    actions: tuple[str, ...]
    verification: str
    precautions: tuple[str, ...] = ()
    projet: bool = False
    depend_de: tuple[str, ...] = field(default_factory=tuple)
    explication: Optional[Explication] = None


def _validate(risk_id: str, raw: dict, source: str) -> Remediation:
    where = f"{source} / {risk_id}"
    if not isinstance(raw, dict):
        raise KnowledgeError(f"{where} : la fiche doit être un dictionnaire.")
    missing = [k for k in REQUIRED if k not in raw]
    if missing:
        raise KnowledgeError(f"{where} : champ(s) manquant(s) {missing}.")
    unknown = [k for k in raw if k not in REQUIRED + OPTIONAL]
    if unknown:
        raise KnowledgeError(f"{where} : champ(s) inconnu(s) {unknown}.")
    for key, allowed in (("gravite", GRAVITES), ("impact", IMPACTS), ("effort", EFFORTS), ("mode", MODES)):
        if raw[key] not in allowed:
            raise KnowledgeError(f"{where} : {key}={raw[key]!r} invalide (attendu : {allowed}).")
    if not raw["actions"] or not all(isinstance(a, str) and a.strip() for a in raw["actions"]):
        raise KnowledgeError(f"{where} : 'actions' doit être une liste non vide de phrases.")
    return Remediation(
        risk_id=risk_id,
        titre=str(raw["titre"]).strip(),
        danger=str(raw["danger"]).strip(),
        gravite=raw["gravite"],
        impact=raw["impact"],
        effort=raw["effort"],
        famille=str(raw["famille"]),
        mode=raw["mode"],
        actions=tuple(a.strip() for a in raw["actions"]),
        verification=str(raw["verification"]).strip(),
        precautions=tuple(p.strip() for p in raw.get("precautions") or ()),
        projet=bool(raw.get("projet", False)),
        depend_de=tuple(raw.get("depend_de") or ()),
    )


def _charger_explications(chemin: Path) -> Optional[dict[str, Explication]]:
    """Explications détaillées (facultatives : None si le fichier n'existe pas)."""
    if not chemin.is_file():
        return None
    with open(chemin, encoding="utf-8") as fh:
        brut = yaml.safe_load(fh) or {}
    resultat = {}
    for risk_id, e in brut.items():
        if not isinstance(e, dict) or set(e) != {"quoi", "exploitation", "consequence"} \
                or not all(isinstance(v, str) and v.strip() for v in e.values()):
            raise KnowledgeError(f"explications.yaml / {risk_id} : attendu quoi, exploitation et consequence (texte non vide).")
        resultat[risk_id] = Explication(*(" ".join(e[k].split()) for k in ("quoi", "exploitation", "consequence")))
    return resultat


@lru_cache(maxsize=1)
def load_knowledge(directory: Path = KNOWLEDGE_DIR) -> dict[str, Remediation]:
    """Charge toutes les fiches. yaml.safe_load : aucun objet Python arbitraire n'est construit."""
    fiches: dict[str, Remediation] = {}
    for path in sorted(directory.glob("*.yaml")):
        with open(path, encoding="utf-8") as fh:
            content = yaml.safe_load(fh) or {}
        for risk_id, raw in content.items():
            if risk_id in fiches:
                raise KnowledgeError(f"{path.name} / {risk_id} : fiche en double.")
            fiches[risk_id] = _validate(risk_id, raw, path.name)
    explications = _charger_explications(directory.parent / "explications.yaml")
    if explications is not None:
        manquantes = sorted(set(fiches) - set(explications))
        if manquantes:
            raise KnowledgeError(f"explications.yaml : explication manquante pour {manquantes[:10]}.")
        fiches = {rid: replace(f, explication=explications[rid]) for rid, f in fiches.items()}
    for fiche in fiches.values():
        for dep in fiche.depend_de:
            if dep not in fiches:
                raise KnowledgeError(f"{fiche.risk_id} : dépendance inconnue {dep}.")
    return fiches


def get_remediation(risk_id: str) -> Remediation | None:
    return load_knowledge().get(risk_id)
