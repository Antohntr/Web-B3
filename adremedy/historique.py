"""Historique des rapports PingCastle, par domaine.

Chaque rapport déposé est conservé sur le poste, classé par domaine, pour suivre l'évolution
du niveau de sécurité d'un scan à l'autre :

    <racine>/<domaine>/index.json                 résumé de chaque scan (scores, règles)
    <racine>/<domaine>/<AAAAMMJJ_HHMMSS>_<id>.xml  rapport PingCastle d'origine

Racine : variable ADREMEDY_HISTORIQUE, sinon %LOCALAPPDATA%\\ADRemedy\\historique
(Windows), sinon ~/.adremedy/historique.

Choix assumé : l'historique est stocké EN CLAIR. ADRemedy fonctionne hors ligne sur le poste
personnel de l'administrateur ; la protection repose sur la session Windows et les droits
NTFS du profil utilisateur. Le même rapport déposé deux fois n'est enregistré qu'une fois.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import threading
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional

from .models import AuditReport
from .parser import parse_bytes


def racine_par_defaut() -> Path:
    if os.environ.get("ADREMEDY_HISTORIQUE"):
        return Path(os.environ["ADREMEDY_HISTORIQUE"])
    if os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "ADRemedy" / "historique"
    return Path.home() / ".adremedy" / "historique"


def cle_domaine(fqdn: str) -> str:
    """Nom de dossier sûr pour un domaine (aucun séparateur de chemin, aucun « .. »)."""
    cle = re.sub(r"[^a-z0-9.-]", "_", (fqdn or "").strip().lower()).strip(".")
    cle = re.sub(r"\.{2,}", ".", cle)
    return cle or "domaine-inconnu"


@dataclass
class Scan:
    id: str
    domaine: str
    fichier: str               # nom du XML dans le dossier du domaine
    nom_origine: str           # nom du fichier déposé
    date_rapport: str          # ISO 8601 (date de génération PingCastle, sinon date d'import)
    date_import: str
    scores: dict               # global + 4 catégories
    regles: list = field(default_factory=list)   # [{risk_id, points, categorie}]

    @property
    def date(self) -> datetime:
        return datetime.fromisoformat(self.date_rapport)

    @property
    def nb_regles(self) -> int:
        return len(self.regles)

    @property
    def points(self) -> int:
        return sum(int(r["points"]) for r in self.regles)


class Historique:
    def __init__(self, racine: Optional[Path] = None) -> None:
        self.racine = Path(racine) if racine else racine_par_defaut()
        self._verrou = threading.Lock()

    # --- lecture ---------------------------------------------------------------------------

    def _dossier(self, domaine: str) -> Path:
        return self.racine / cle_domaine(domaine)

    def _index(self, domaine: str) -> list[Scan]:
        chemin = self._dossier(domaine) / "index.json"
        if not chemin.is_file():
            return []
        try:
            donnees = json.loads(chemin.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []
        scans = [Scan(**d) for d in donnees]
        return sorted(scans, key=lambda s: (s.date_rapport, s.date_import))

    def scans(self, domaine: str) -> list[Scan]:
        """Scans d'un domaine, du plus ancien au plus récent."""
        return self._index(domaine)

    def scan(self, domaine: str, id_scan: str) -> Optional[Scan]:
        return next((s for s in self._index(domaine) if s.id == id_scan), None)

    def precedent(self, domaine: str, id_scan: str) -> Optional[Scan]:
        scans = self._index(domaine)
        for i, s in enumerate(scans):
            if s.id == id_scan:
                return scans[i - 1] if i > 0 else None
        return None

    def domaines(self) -> list[dict]:
        """Domaines connus avec leur dernier scan, du plus récemment scanné au plus ancien."""
        resultat = []
        if not self.racine.is_dir():
            return resultat
        for dossier in self.racine.iterdir():
            if dossier.is_dir():
                scans = self._index(dossier.name)
                if scans:
                    resultat.append({"domaine": scans[-1].domaine, "cle": dossier.name,
                                     "nb_scans": len(scans), "dernier": scans[-1], "premier": scans[0]})
        return sorted(resultat, key=lambda d: d["dernier"].date_rapport, reverse=True)

    def rapport(self, domaine: str, id_scan: str) -> Optional[AuditReport]:
        """Relit le rapport XML d'un scan (avec le parser sécurisé)."""
        s = self.scan(domaine, id_scan)
        if s is None:
            return None
        chemin = self._dossier(domaine) / s.fichier
        if not chemin.is_file():
            return None
        return parse_bytes(chemin.read_bytes(), source_name=s.nom_origine)

    # --- écriture --------------------------------------------------------------------------

    def enregistrer(self, contenu: bytes, rapport: AuditReport, nom_origine: str) -> Scan:
        """Ajoute un rapport à l'historique de son domaine (sans doublon) et renvoie son scan."""
        empreinte = hashlib.sha256(contenu).hexdigest()
        id_scan = empreinte[:16]
        domaine = rapport.domain.fqdn or "domaine-inconnu"
        maintenant = datetime.now().replace(microsecond=0)
        date_rapport = (rapport.generation_date or maintenant).replace(microsecond=0, tzinfo=None)
        with self._verrou:
            dossier = self._dossier(domaine)
            dossier.mkdir(parents=True, exist_ok=True)
            scans = self._index(domaine)
            existant = next((s for s in scans if s.id == id_scan), None)
            if existant:
                return existant
            fichier = f"{date_rapport:%Y%m%d_%H%M%S}_{id_scan}.xml"
            (dossier / fichier).write_bytes(contenu)
            scan = Scan(
                id=id_scan, domaine=domaine, fichier=fichier, nom_origine=nom_origine,
                date_rapport=date_rapport.isoformat(), date_import=maintenant.isoformat(),
                scores={"global": rapport.scores.global_score, **rapport.scores.by_category()},
                regles=[{"risk_id": r.risk_id, "points": r.points, "categorie": r.category} for r in rapport.rules],
            )
            scans.append(scan)
            self._ecrire_index(domaine, scans)
            return scan

    def supprimer_domaine(self, domaine: str) -> int:
        """Efface tout l'historique d'un domaine. Renvoie le nombre de scans supprimés."""
        with self._verrou:
            dossier = self._dossier(domaine)
            scans = self._index(domaine)
            if not dossier.is_dir():
                return 0
            for f in dossier.iterdir():
                if f.is_file() and (f.suffix == ".xml" or f.name == "index.json"):
                    f.unlink()
            try:
                dossier.rmdir()
            except OSError:
                pass
            return len(scans)

    def _ecrire_index(self, domaine: str, scans: list[Scan]) -> None:
        chemin = self._dossier(domaine) / "index.json"
        temporaire = chemin.with_suffix(".tmp")
        temporaire.write_text(json.dumps([asdict(s) for s in scans], ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(temporaire, chemin)
