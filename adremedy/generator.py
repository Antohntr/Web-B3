"""
Jalon 3 — Générateur de scripts PowerShell de remédiation.

Pour chaque règle du plan, un script autonome `Remediate-<règle>.ps1` est produit
à partir d'un modèle Jinja2 par famille (adremedy/templates/powershell/familles/)
et des paramètres propres à la règle (data/scripts.yaml).

Principes de sécurité des scripts générés (voir le bloc commun _commun.ps1) :
  - simulation par défaut, modification seulement avec -Executer ;
  - confirmation explicite des corrections assistées ou irréversibles ;
  - journal CSV horodaté et sauvegarde JSON de l'état d'origine (-Restaurer).

Principe de sécurité du GÉNÉRATEUR : les valeurs issues du rapport (noms de comptes,
de GPO, DN…) sont des données utilisateur. Elles ne sont jamais insérées telles
quelles dans le code : les filtres `ps_str`, `ps` et `ps_comment` les échappent,
pour qu'un rapport piégé ne puisse pas injecter de commande dans un script.

Utilisation :
    python -m adremedy.generator rapport.xml --sortie scripts\\
    python -m adremedy.generator rapport.xml --zip scripts.zip
    python -m adremedy.generator --toutes-les-regles --sortie bibliotheque\\
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import textwrap
import zipfile
from dataclasses import dataclass
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Any, Optional

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

from . import __version__
from .catalog import load_catalog
from .knowledge import LABELS, get_remediation, load_knowledge
from .models import AuditReport, RiskRule
from .parser import ReportFormatError, _force_utf8_console, parse_file
from .scoring import SEMAINES, PlannedAction, RemediationPlan, build_plan

RACINE = Path(__file__).resolve().parent.parent
TEMPLATES = Path(__file__).resolve().parent / "templates" / "powershell"
FICHIER_SCRIPTS = RACINE / "data" / "scripts.yaml"
FICHIER_PREREQUIS = RACINE / "data" / "prerequis.yaml"

# Composants de prerequis.yaml qui correspondent à un module PowerShell importable.
MODULES_POWERSHELL = ("ActiveDirectory", "GroupPolicy", "DnsServer", "LAPS")

# Guillemets que PowerShell traite comme des apostrophes dans une chaîne '...'.
_APOSTROPHES = "'\u2018\u2019\u201a\u201b"
_CONTROLE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


class GenerationError(ValueError):
    """Impossible de générer un script (configuration manquante ou invalide)."""


# --- Échappement : la frontière entre données du rapport et code PowerShell ------

def _nettoyer(texte: Any) -> str:
    return _CONTROLE.sub(" ", str(texte)).replace("\r", " ").replace("\n", " ")


def ps_str(valeur: Any) -> str:
    """Chaîne PowerShell entre apostrophes : aucune interprétation ($, `, sous-expressions).
    Les apostrophes (y compris typographiques, que PowerShell reconnaît aussi) sont doublées."""
    texte = _nettoyer(valeur)
    for a in _APOSTROPHES:
        texte = texte.replace(a, a + a)
    return f"'{texte}'"


def ps(valeur: Any) -> str:
    """Convertit une valeur Python en littéral PowerShell sûr."""
    if valeur is None:
        return "$null"
    if isinstance(valeur, bool):
        return "$true" if valeur else "$false"
    if isinstance(valeur, int):
        return str(valeur)
    if isinstance(valeur, float):
        return repr(valeur)
    if isinstance(valeur, dict):
        if not valeur:
            return "@{}"
        paires = "; ".join(f"{ps_str(k)} = {ps(v)}" for k, v in valeur.items())
        return f"@{{ {paires} }}"
    if isinstance(valeur, (list, tuple)):
        if not valeur:
            return "@()"
        return "@(" + ", ".join(ps(v) for v in valeur) + ")"
    return ps_str(valeur)


def ps_comment(valeur: Any) -> str:
    """Texte inséré dans le bloc d'aide <# ... #> : on neutralise toute fermeture du commentaire."""
    texte = _nettoyer(valeur)
    return texte.replace("#>", "# >").replace("<#", "< #")


def ps_comment_bloc(valeur: Any, retrait: int = 4) -> str:
    """Paragraphe de commentaire replié à 92 colonnes avec un retrait."""
    lignes = textwrap.wrap(ps_comment(valeur), width=92 - retrait) or [""]
    return "\n".join(" " * retrait + l for l in lignes)


def nom_fichier_regle(risk_id: str) -> str:
    """Remediate-<règle>.ps1, avec un nom sûr pour Windows (S-Domain$$$ -> S-Domain___)."""
    return f"Remediate-{dossier_regle(risk_id)}.ps1"


def dossier_regle(risk_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]", "_", risk_id)


# --- Descripteur de sécurité binaire (pour les valeurs de registre REG_BINARY) ------

_ALIAS_SID = {"BA": "S-1-5-32-544", "SY": "S-1-5-18", "IU": "S-1-5-4", "SU": "S-1-5-6", "BU": "S-1-5-32-545",
              "SO": "S-1-5-32-549", "PU": "S-1-5-32-547", "AU": "S-1-5-11", "WD": "S-1-1-0"}


def _sid_binaire(sid: str) -> bytes:
    sid = _ALIAS_SID.get(sid, sid)
    morceaux = sid.split("-")
    if len(morceaux) < 3 or morceaux[0] != "S":
        raise GenerationError(f"SID invalide : {sid}")
    autorite = int(morceaux[2])
    sous = [int(x) for x in morceaux[3:]]
    return (bytes([int(morceaux[1]), len(sous)]) + autorite.to_bytes(6, "big")
            + b"".join(x.to_bytes(4, "little") for x in sous))


def sddl_binaire_b64(sddl: str) -> str:
    """Convertit un SDDL simple (propriétaire, groupe, ACE « autoriser ») en descripteur de
    sécurité auto-relatif (format MS-DTYP 2.4.6), encodé en Base64.
    Utilisé pour les valeurs REG_BINARY de durcissement (ex. NetCease)."""
    import base64
    m = re.fullmatch(r"O:(\w+(?:-\d+)*)G:(\w+(?:-\d+)*)D:((?:\(A;;0x[0-9A-Fa-f]+;;;[\w-]+\))+)", sddl)
    if not m:
        raise GenerationError(f"SDDL non pris en charge : {sddl}")
    proprietaire, groupe = _sid_binaire(m.group(1)), _sid_binaire(m.group(2))
    aces = b""
    nb = 0
    for masque, sid in re.findall(r"\(A;;0x([0-9A-Fa-f]+);;;([\w-]+)\)", m.group(3)):
        sid_b = _sid_binaire(sid)
        taille = 8 + len(sid_b)
        aces += bytes([0x00, 0x00]) + taille.to_bytes(2, "little") + int(masque, 16).to_bytes(4, "little") + sid_b
        nb += 1
    dacl = bytes([2, 0]) + (8 + len(aces)).to_bytes(2, "little") + nb.to_bytes(2, "little") + b"\x00\x00" + aces
    entete = 20
    off_dacl = entete
    off_proprietaire = off_dacl + len(dacl)
    off_groupe = off_proprietaire + len(proprietaire)
    controle = 0x8000 | 0x0004   # SE_SELF_RELATIVE | SE_DACL_PRESENT
    sd = (bytes([1, 0]) + controle.to_bytes(2, "little") + off_proprietaire.to_bytes(4, "little")
          + off_groupe.to_bytes(4, "little") + (0).to_bytes(4, "little") + off_dacl.to_bytes(4, "little")
          + dacl + proprietaire + groupe)
    return base64.b64encode(sd).decode("ascii")


# --- Lecture structurée des objets signalés par PingCastle ------------------------

def _cle(label: str) -> str:
    mots = re.findall(r"[A-Za-z0-9]+", label)
    return "".join(m[:1].upper() + m[1:] for m in mots) or "Valeur"


@lru_cache(maxsize=None)
def _regex_detail(modele: str) -> Optional[tuple[re.Pattern, tuple[str, ...]]]:
    """Construit une expression régulière à partir du modèle officiel du détail
    (ex. 'User: {0} Groups: {1} SPNs: {2}') pour en extraire des champs nommés."""
    morceaux = re.split(r"\{(\d+)\}", modele)
    if len(morceaux) < 3:
        return None
    motif, cles = "^", []
    for i, morceau in enumerate(morceaux):
        if i % 2 == 0:
            motif += re.escape(morceau.strip()).replace(r"\ ", r"\s*") + r"\s*"
        else:
            label = morceaux[i - 1].strip().rstrip(":").strip() or f"Champ{morceau}"
            cle = _cle(label)
            while cle in cles:
                cle += "_"
            cles.append(cle)
            dernier = i == len(morceaux) - 2
            motif += "(.*)" if dernier else "(.*?)"
    return re.compile(motif + r"\s*$", re.S), tuple(cles)


def analyser_details(risk_id: str, lignes: list[str]) -> list[dict[str, str]]:
    """Transforme les lignes de détail du rapport en dictionnaires {champ: valeur}."""
    modele = (load_catalog().get(risk_id) or {}).get("detail", "")
    regex = _regex_detail(modele) if modele else None
    objets = []
    for ligne in lignes:
        objet = {"Ligne": ligne}
        if regex:
            m = regex[0].match(ligne)
            if m:
                objet.update({cle: valeur.strip() for cle, valeur in zip(regex[1], m.groups())})
        objets.append(objet)
    return objets


# --- Configuration des scripts ------------------------------------------------------

@lru_cache(maxsize=1)
def charger_configuration() -> dict:
    with open(FICHIER_SCRIPTS, encoding="utf-8") as fh:
        config = yaml.safe_load(fh)
    with open(FICHIER_PREREQUIS, encoding="utf-8") as fh:
        config["prerequis"] = yaml.safe_load(fh)
    return config


@lru_cache(maxsize=1)
def _environnement() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        block_start_string="[%", block_end_string="%]",
        variable_start_string="[=", variable_end_string="=]",
        comment_start_string="[#", comment_end_string="#]",
        trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True,
        undefined=StrictUndefined,   # une variable oubliée fait échouer la génération
        autoescape=False,            # l'échappement est explicite via les filtres ps_*
    )
    env.filters.update(ps=ps, ps_str=ps_str, ps_comment=ps_comment, ps_comment_bloc=ps_comment_bloc,
                       sddl_binaire_b64=sddl_binaire_b64)
    return env


def _texte_prerequis(famille: str) -> tuple[list[str], str]:
    prerequis = charger_configuration()["prerequis"]
    p = prerequis["familles"][famille]
    modules = [m for m in p["modules"] if m in MODULES_POWERSHELL]
    droits = prerequis["droits"][p["droits"]]
    lieu = {"poste_admin": "poste d'administration joint au domaine",
            "dc": "poste d'administration avec accès WinRM aux contrôleurs de domaine",
            "serveur": "poste d'administration avec accès WinRM au serveur concerné"}[p["lieu"]]
    texte = f"{', '.join(p['modules']) or 'aucun module RSAT'} ; droits : {droits} ; exécution : {lieu}."
    return modules, texte


# --- Génération ---------------------------------------------------------------------

@dataclass
class ScriptGenere:
    risk_id: str
    nom_fichier: str
    famille: str
    mode: str
    semaine: Optional[int]
    contenu: str

    def octets(self) -> bytes:
        """UTF-8 AVEC BOM et fins de ligne CRLF : indispensable pour Windows PowerShell 5.1."""
        texte = self.contenu.replace("\r\n", "\n").replace("\n", "\r\n")
        return b"\xef\xbb\xbf" + texte.encode("utf-8")


def _commun() -> str:
    return (TEMPLATES / "_commun.ps1").read_text(encoding="utf-8")


def generer_script(action: PlannedAction, report: Optional[AuditReport] = None) -> ScriptGenere:
    """Génère le script d'une action du plan (avec les objets signalés par le rapport)."""
    rule, fiche = action.rule, action.fiche
    config = charger_configuration()
    if fiche.famille not in config["familles"]:
        raise GenerationError(f"{rule.risk_id} : famille « {fiche.famille} » sans modèle de script.")
    cfg_regle = config["regles"].get(rule.risk_id)
    if cfg_regle is None and not action.fiche_generique:
        raise GenerationError(f"{rule.risk_id} : paramètres de script absents de data/scripts.yaml.")
    cfg_regle = cfg_regle or {}
    modules, prerequis_texte = _texte_prerequis(fiche.famille)
    nom = nom_fichier_regle(rule.risk_id)
    contexte = {
        "risk_id": rule.risk_id,
        "nom_fichier": nom,
        "dossier_regle": dossier_regle(rule.risk_id),
        "fiche": fiche,
        "famille": fiche.famille,
        "cfg": cfg_regle,
        "libelles": {k: LABELS[getattr(fiche, k)] for k in ("gravite", "impact", "effort", "mode")},
        "irreversible": bool(cfg_regle.get("irreversible", False)),
        "droits": config["prerequis"]["familles"][fiche.famille]["droits"],
        "semaine": SEMAINES[action.semaine][0] if report is not None else "",
        "justification": action.justification if report is not None else "",
        "constat": rule.rationale,
        "lignes_signalees": list(rule.details),
        "objets_signales": analyser_details(rule.risk_id, list(rule.details)),
        "modules": modules,
        "prerequis_texte": prerequis_texte,
        "description_famille": config["familles"][fiche.famille]["description"],
        "commun": _commun(),
        "version": __version__,
        "date_generation": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "source": report.source_file if report is not None else "",
        "domaine": report.domain.fqdn if report is not None else "",
    }
    modele = _environnement().get_template(f"familles/{fiche.famille}.ps1.j2")
    return ScriptGenere(rule.risk_id, nom, fiche.famille, fiche.mode,
                        action.semaine if report is not None else None, modele.render(**contexte))


def generer_scripts(plan: RemediationPlan) -> list[ScriptGenere]:
    return [generer_script(a, plan.report) for a in plan.actions]


def generer_script_regle(risk_id: str) -> ScriptGenere:
    """Script générique d'une règle, sans rapport (détection uniquement en direct)."""
    fiche = get_remediation(risk_id)
    if fiche is None:
        raise GenerationError(f"Règle inconnue : {risk_id}")
    info = load_catalog().get(risk_id, {})
    rule = RiskRule(risk_id, info.get("category", "Unknown"), info.get("model", ""), 0)
    action = PlannedAction(rule=rule, fiche=fiche, semaine=1, gravite=fiche.gravite, justification="")
    return generer_script(action, None)


def generer_bibliotheque() -> list[ScriptGenere]:
    """Les 187 scripts génériques (un par règle connue)."""
    return [generer_script_regle(rid) for rid in sorted(load_knowledge())]


# --- Assemblage : dossier ou archive ZIP --------------------------------------------

def _lisezmoi(plan: RemediationPlan, scripts: list[ScriptGenere]) -> str:
    par_id = {s.risk_id: s for s in scripts}
    lignes = [
        f"ADRemedy {__version__} — scripts de remédiation pour {plan.report.domain.fqdn or 'le domaine audité'}",
        f"Générés le {datetime.now().strftime('%d/%m/%Y %H:%M')} depuis {plan.report.source_file or 'le rapport PingCastle'}.",
        "",
        "AVANT DE COMMENCER",
        "  1. Disposer d'une sauvegarde récente de l'Active Directory.",
        "  2. Vérifier le poste : scripts\\Test-PrerequisAD.ps1 (dépôt ADRemedy).",
        "  3. Débloquer les scripts téléchargés après les avoir lus : Get-ChildItem *.ps1 | Unblock-File",
        "",
        "UTILISATION D'UN SCRIPT",
        "  .\\Remediate-<règle>.ps1                 simulation (rien n'est modifié)",
        "  .\\Remediate-<règle>.ps1 -Executer       application des corrections",
        "  .\\Remediate-<règle>.ps1 -Restaurer <fichier_sauvegarde.json> -Executer   retour arrière",
        "  Journaux et sauvegardes : C:\\Logs_Remediation_AD\\<règle>\\",
        "",
        "ORDRE D'EXÉCUTION RECOMMANDÉ",
    ]
    for num, actions in plan.par_semaine().items():
        if not actions:
            continue
        lignes += ["", f"{SEMAINES[num][0]} — {SEMAINES[num][1]}"]
        for a in actions:
            s = par_id[a.rule.risk_id]
            lignes.append(f"  {a.ordre:>3}. {s.nom_fichier:<45} {a.fiche.titre}  [{LABELS[a.fiche.mode]}]")
    return "\r\n".join(lignes) + "\r\n"


def creer_zip(plan: RemediationPlan, scripts: Optional[list[ScriptGenere]] = None) -> bytes:
    """Archive prête à télécharger : scripts, ordre d'exécution et plan JSON.
    `scripts` évite de régénérer des scripts déjà produits (interface web)."""
    if scripts is None:
        scripts = generer_scripts(plan)
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for s in scripts:
            dossier = "Projets" if s.semaine == 5 else f"Semaine{s.semaine}"
            z.writestr(f"{dossier}/{s.nom_fichier}", s.octets())
        z.writestr("LISEZMOI.txt", b"\xef\xbb\xbf" + _lisezmoi(plan, scripts).encode("utf-8"))
        z.writestr("plan.json", json.dumps(plan.to_dict(), ensure_ascii=False, indent=2).encode("utf-8"))
    return tampon.getvalue()


def ecrire_scripts(scripts: list[ScriptGenere], dossier: Path) -> None:
    dossier.mkdir(parents=True, exist_ok=True)
    for s in scripts:
        (dossier / s.nom_fichier).write_bytes(s.octets())


# --- Ligne de commande -------------------------------------------------------------

def main(argv: Optional[list[str]] = None) -> int:
    _force_utf8_console()
    ap = argparse.ArgumentParser(prog="python -m adremedy.generator",
                                 description="Génère les scripts PowerShell de remédiation d'un rapport PingCastle.")
    ap.add_argument("rapport", nargs="?", help="fichier ad_hc_<domaine>.xml produit par PingCastle")
    ap.add_argument("--sortie", metavar="DOSSIER", help="dossier où écrire les scripts")
    ap.add_argument("--zip", metavar="FICHIER", help="archive ZIP (scripts + ordre d'exécution + plan.json)")
    ap.add_argument("--toutes-les-regles", action="store_true",
                    help="génère les 187 scripts génériques (sans rapport)")
    args = ap.parse_args(argv)

    if args.toutes_les_regles:
        scripts = generer_bibliotheque()
        ecrire_scripts(scripts, Path(args.sortie or "bibliotheque-scripts"))
        print(f"{len(scripts)} scripts écrits dans {args.sortie or 'bibliotheque-scripts'}")
        return 0
    if not args.rapport or not (args.sortie or args.zip):
        ap.error("indiquez un rapport et --sortie ou --zip (ou --toutes-les-regles)")
    try:
        plan = build_plan(parse_file(args.rapport))
    except ReportFormatError as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 2
    if args.sortie:
        scripts = generer_scripts(plan)
        ecrire_scripts(scripts, Path(args.sortie))
        Path(args.sortie, "LISEZMOI.txt").write_bytes(b"\xef\xbb\xbf" + _lisezmoi(plan, scripts).encode("utf-8"))
        print(f"{len(scripts)} scripts écrits dans {args.sortie} (ordre d'exécution : LISEZMOI.txt)")
    if args.zip:
        Path(args.zip).write_bytes(creer_zip(plan))
        print(f"Archive écrite : {args.zip}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
