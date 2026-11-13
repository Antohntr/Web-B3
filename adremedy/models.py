"""
Modèle de données normalisé.

Le parser transforme le XML PingCastle en ces objets Python. Les étapes
suivantes (priorisation, génération de scripts, interface web) ne manipulent
plus jamais le XML : elles ne dépendent que de ce modèle. Si PingCastle change
un jour son format, seul le parser est à adapter.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Optional

# Catégories officielles PingCastle (enum RiskRuleCategory du code source).
CATEGORIES = {
    "StaleObjects": "Objets obsolètes",
    "PrivilegedAccounts": "Comptes à privilèges",
    "Trusts": "Relations d'approbation",
    "Anomalies": "Anomalies",
    "Unknown": "Inconnue",
}

# Score maximal par catégorie (PingCastle plafonne chaque catégorie à 100).
CATEGORY_SCORE_CAP = 100


@dataclass
class DomainInfo:
    """Informations générales sur le domaine audité."""

    fqdn: str = ""
    netbios_name: str = ""
    forest_fqdn: str = ""
    domain_sid: str = ""
    domain_functional_level: Optional[int] = None
    forest_functional_level: Optional[int] = None
    number_of_dc: Optional[int] = None


@dataclass
class Scores:
    """Scores PingCastle : 0 = parfait, 100 = critique."""

    global_score: int = 0
    stale_objects: int = 0
    privileged_accounts: int = 0
    trusts: int = 0
    anomalies: int = 0

    def by_category(self) -> dict[str, int]:
        return {
            "StaleObjects": self.stale_objects,
            "PrivilegedAccounts": self.privileged_accounts,
            "Trusts": self.trusts,
            "Anomalies": self.anomalies,
        }


@dataclass
class RiskRule:
    """Une règle PingCastle déclenchée (= une faiblesse détectée)."""

    risk_id: str                       # ex : "S-Inactive"
    category: str                      # ex : "StaleObjects"
    model: str                         # ex : "InactiveUserOrComputer"
    points: int                        # points de risque attribués par PingCastle
    rationale: str = ""                # phrase de constat produite par PingCastle
    details: list[str] = field(default_factory=list)  # objets AD concernés (lignes brutes)
    title: str = ""                    # titre officiel (depuis le catalogue)
    known: bool = True                 # False si la règle est absente du catalogue

    @property
    def category_label(self) -> str:
        return CATEGORIES.get(self.category, self.category)


@dataclass
class AuditReport:
    """Rapport PingCastle complet, normalisé."""

    domain: DomainInfo
    scores: Scores
    rules: list[RiskRule]
    engine_version: str = ""
    generation_date: Optional[datetime] = None
    maturity_level: Optional[int] = None
    source_file: str = ""
    warnings: list[str] = field(default_factory=list)

    # --- Requêtes utiles pour la suite du projet -------------------------

    def rules_by_category(self) -> dict[str, list[RiskRule]]:
        grouped: dict[str, list[RiskRule]] = {}
        for rule in self.rules:
            grouped.setdefault(rule.category, []).append(rule)
        for rules in grouped.values():
            rules.sort(key=lambda r: (-r.points, r.risk_id))
        return grouped

    def recomputed_scores(self) -> Scores:
        """Recalcule les scores à partir des règles (même formule que PingCastle :
        somme des points par catégorie plafonnée à 100, score global = maximum).
        Sert à vérifier la cohérence du rapport, puis à estimer le score résiduel."""
        totals = {cat: 0 for cat in ("StaleObjects", "PrivilegedAccounts", "Trusts", "Anomalies")}
        for rule in self.rules:
            if rule.category in totals:
                totals[rule.category] += rule.points
        capped = {cat: min(v, CATEGORY_SCORE_CAP) for cat, v in totals.items()}
        return Scores(
            global_score=max(capped.values()),
            stale_objects=capped["StaleObjects"],
            privileged_accounts=capped["PrivilegedAccounts"],
            trusts=capped["Trusts"],
            anomalies=capped["Anomalies"],
        )

    def has_details(self) -> bool:
        return any(rule.details for rule in self.rules)

    def to_dict(self) -> dict:
        data = asdict(self)
        data["generation_date"] = self.generation_date.isoformat() if self.generation_date else None
        return data
