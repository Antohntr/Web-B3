"""Conservation temporaire des analyses, EN MÉMOIRE uniquement.

Le site enchaîne plusieurs écrans (synthèse, plan, fiche action, téléchargements) à
partir d'un seul dépôt de rapport. Plutôt que de demander le fichier à chaque page,
le plan calculé est gardé en mémoire vive :
  - jamais sur le disque (le rapport XML lui-même n'est pas conservé, seul le plan) ;
  - accessible uniquement par un identifiant aléatoire de 256 bits stocké dans le
    cookie de session signé du navigateur qui a déposé le rapport ;
  - supprimé automatiquement après une période d'inactivité, au bouton « Effacer
    l'analyse », ou à l'arrêt du serveur ;
  - en nombre limité (les plus anciennes analyses sont évincées).
"""
from __future__ import annotations

import secrets
import threading
import time
from dataclasses import dataclass, field
from typing import Optional

from ..generator import ScriptGenere, generer_scripts
from ..scoring import RemediationPlan


@dataclass
class Analyse:
    plan: RemediationPlan
    nom_fichier: str
    domaine: str = ""          # domaine dans l'historique (vide : rapport de démonstration)
    id_scan: str = ""          # identifiant du scan dans l'historique
    cree: float = field(default_factory=time.time)
    vu: float = field(default_factory=time.time)
    _scripts: Optional[list[ScriptGenere]] = None

    def scripts(self) -> list[ScriptGenere]:
        """Scripts PowerShell du plan, générés à la première demande."""
        if self._scripts is None:
            self._scripts = generer_scripts(self.plan)
        return self._scripts

    def script(self, ordre: int) -> Optional[ScriptGenere]:
        for action, script in zip(self.plan.actions, self.scripts()):
            if action.ordre == ordre:
                return script
        return None


class StockageAnalyses:
    def __init__(self, duree_vie: int = 3600, maximum: int = 20) -> None:
        self.duree_vie = duree_vie
        self.maximum = maximum
        self._analyses: dict[str, Analyse] = {}
        self._verrou = threading.Lock()

    def _expiree(self, analyse: Analyse, maintenant: float) -> bool:
        # « >= » et non « > » : l'horloge de Windows avance par pas d'environ 15 ms, deux
        # instants proches peuvent donc être égaux ; une durée de vie de 0 doit tout expirer.
        return maintenant - analyse.vu >= self.duree_vie

    def _purger(self) -> None:
        maintenant = time.time()
        for cle in [c for c, a in self._analyses.items() if self._expiree(a, maintenant)]:
            del self._analyses[cle]
        while len(self._analyses) >= self.maximum:
            plus_ancienne = min(self._analyses, key=lambda c: self._analyses[c].vu)
            del self._analyses[plus_ancienne]

    def ajouter(self, analyse: Analyse) -> str:
        cle = secrets.token_urlsafe(32)
        with self._verrou:
            self._purger()
            self._analyses[cle] = analyse
        return cle

    def obtenir(self, cle: Optional[str]) -> Optional[Analyse]:
        if not cle:
            return None
        with self._verrou:
            analyse = self._analyses.get(cle)
            if analyse is None:
                return None
            if self._expiree(analyse, time.time()):
                del self._analyses[cle]
                return None
            analyse.vu = time.time()
            return analyse

    def supprimer(self, cle: Optional[str]) -> None:
        if cle:
            with self._verrou:
                self._analyses.pop(cle, None)

    def __len__(self) -> int:
        with self._verrou:
            return len(self._analyses)
