"""Comparaison de deux rapports PingCastle du même domaine (avant / après remédiation)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ..knowledge import get_remediation
from ..models import CATEGORIES, AuditReport, RiskRule


@dataclass
class LigneRegle:
    risk_id: str
    titre: str
    categorie: str
    points_avant: int | None
    points_apres: int | None

    @property
    def ecart(self) -> int:
        return (self.points_apres or 0) - (self.points_avant or 0)


@dataclass
class Comparaison:
    avant: AuditReport
    apres: AuditReport
    scores: list[dict]
    corrigees: list[LigneRegle]
    nouvelles: list[LigneRegle]
    persistantes: list[LigneRegle]
    alertes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        def lignes(liste):
            return [{"risk_id": l.risk_id, "titre": l.titre, "categorie": l.categorie,
                     "points_avant": l.points_avant, "points_apres": l.points_apres} for l in liste]
        return {
            "domaine_avant": self.avant.domain.fqdn,
            "domaine_apres": self.apres.domain.fqdn,
            "date_avant": self.avant.generation_date.isoformat() if self.avant.generation_date else None,
            "date_apres": self.apres.generation_date.isoformat() if self.apres.generation_date else None,
            "scores": self.scores,
            "regles_corrigees": lignes(self.corrigees),
            "regles_nouvelles": lignes(self.nouvelles),
            "regles_persistantes": lignes(self.persistantes),
            "alertes": self.alertes,
        }


def _titre(rule: RiskRule) -> str:
    fiche = get_remediation(rule.risk_id)
    return fiche.titre if fiche else (rule.title or rule.risk_id)


def comparer(avant: AuditReport, apres: AuditReport) -> Comparaison:
    alertes = []
    if (avant.domain.fqdn or "").lower() != (apres.domain.fqdn or "").lower():
        alertes.append(f"Les deux rapports ne concernent pas le même domaine ({avant.domain.fqdn or '?'} / "
                       f"{apres.domain.fqdn or '?'}) : la comparaison n'a pas de sens.")
    if avant.generation_date and apres.generation_date and \
            avant.generation_date.replace(tzinfo=None) > apres.generation_date.replace(tzinfo=None):
        alertes.append("Le rapport « avant » est plus récent que le rapport « après » : les fichiers sont peut-être inversés.")

    scores = []
    libelles = {"global": "Score global", **{k: CATEGORIES[k] for k in avant.scores.by_category()}}
    valeurs_avant = {"global": avant.scores.global_score, **avant.scores.by_category()}
    valeurs_apres = {"global": apres.scores.global_score, **apres.scores.by_category()}
    for cle, libelle in libelles.items():
        scores.append({"cle": cle, "libelle": libelle, "avant": valeurs_avant[cle], "apres": valeurs_apres[cle],
                       "ecart": valeurs_apres[cle] - valeurs_avant[cle]})

    r_avant = {r.risk_id: r for r in avant.rules}
    r_apres = {r.risk_id: r for r in apres.rules}

    def ligne(rid: str) -> LigneRegle:
        ref = r_apres.get(rid) or r_avant[rid]
        return LigneRegle(rid, _titre(ref), CATEGORIES.get(ref.category, ref.category),
                          r_avant[rid].points if rid in r_avant else None,
                          r_apres[rid].points if rid in r_apres else None)

    def tri(liste: list[LigneRegle]) -> list[LigneRegle]:
        return sorted(liste, key=lambda l: (-max(l.points_avant or 0, l.points_apres or 0), l.risk_id))

    return Comparaison(
        avant, apres, scores,
        corrigees=tri([ligne(r) for r in r_avant if r not in r_apres]),
        nouvelles=tri([ligne(r) for r in r_apres if r not in r_avant]),
        persistantes=tri([ligne(r) for r in r_avant if r in r_apres]),
        alertes=alertes,
    )
