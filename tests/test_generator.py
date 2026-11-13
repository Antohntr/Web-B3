"""Tests du générateur de scripts PowerShell (Jalon 3).

Deux niveaux :
  - tests Python (toujours exécutés) : couverture des 187 règles, échappement des données
    du rapport (anti-injection), encodage, archive ZIP, analyse des lignes de détail ;
  - tests PowerShell (exécutés seulement si PowerShell 7 « pwsh » est disponible, ou si la
    variable ADREMEDY_PWSH désigne un exécutable PowerShell) : analyse statique
    PSScriptAnalyzer et exécution des scripts contre un faux Active Directory
    (tests/powershell/MockAD.psm1) en simulation, exécution puis restauration.
    ADREMEDY_TEST_COMPLET=1 lance le faux AD sur les 187 scripts (≈ 2 minutes).
"""
import base64
import io
import json
import os
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

import pytest

from adremedy.catalog import load_catalog
from adremedy.generator import (
    GenerationError, analyser_details, charger_configuration, creer_zip, dossier_regle, generer_bibliotheque,
    generer_script_regle, generer_scripts, main, nom_fichier_regle, ps, ps_comment, ps_str, sddl_binaire_b64,
)
from adremedy.knowledge import load_knowledge
from adremedy.models import AuditReport, DomainInfo, RiskRule, Scores
from adremedy.parser import parse_file
from adremedy.scoring import build_plan

RACINE = Path(__file__).resolve().parent.parent
SAMPLE = RACINE / "samples" / "ad_hc_lab.adremedy.local.xml"
DOSSIER_PS = RACINE / "tests" / "powershell"


@pytest.fixture(scope="module")
def bibliotheque():
    return generer_bibliotheque()


# --- Couverture ---------------------------------------------------------------------

def test_chaque_regle_du_catalogue_a_un_script(bibliotheque):
    catalogue = set(load_catalog())
    assert len(catalogue) == 187
    assert {s.risk_id for s in bibliotheque} == catalogue


def test_chaque_regle_a_ses_parametres_et_sa_famille():
    config = charger_configuration()
    for risk_id, fiche in load_knowledge().items():
        assert risk_id in config["regles"], f"{risk_id} absent de data/scripts.yaml"
        assert fiche.famille in config["familles"], f"famille {fiche.famille} sans description"
        assert (RACINE / "adremedy" / "templates" / "powershell" / "familles" / f"{fiche.famille}.ps1.j2").is_file()
    inconnues = set(config["regles"]) - set(load_knowledge())
    assert not inconnues, f"règles inconnues dans scripts.yaml : {inconnues}"


def test_noms_de_fichier_surs_pour_windows(bibliotheque):
    noms = [s.nom_fichier for s in bibliotheque]
    assert len(set(n.lower() for n in noms)) == len(noms)
    for n in noms:
        assert re.fullmatch(r"Remediate-[A-Za-z0-9_.-]+\.ps1", n), n
    assert nom_fichier_regle("S-Domain$$$") == "Remediate-S-Domain___.ps1"
    assert dossier_regle("S-Domain$$$") == "S-Domain___"


def test_regle_inconnue_refusee():
    with pytest.raises(GenerationError):
        generer_script_regle("X-RegleQuiNExistePas")


# --- Structure et encodage ------------------------------------------------------------

def test_encodage_bom_et_crlf(bibliotheque):
    for s in bibliotheque:
        octets = s.octets()
        assert octets.startswith(b"\xef\xbb\xbf"), s.nom_fichier
        assert b"\r\n" in octets and b"\n" not in octets.replace(b"\r\n", b""), s.nom_fichier


def test_structure_commune(bibliotheque):
    for s in bibliotheque:
        c = s.contenu
        assert c.startswith("#Requires -Version 5.1"), s.nom_fichier
        assert "[switch]$Executer" in c and "[string]$Restaurer" in c
        assert "SupportsShouldProcess = $true" in c
        assert c.count("Initialize-ADRemedy\n") == 1 and c.rstrip().endswith("Complete-ADRemedy")
        # Aucun reste de syntaxe Jinja2 non interprétée.
        assert not re.search(r"\[%|%\]|\[=|=\]|\[#|#\]", c), s.nom_fichier


def test_modifications_seulement_via_les_points_de_passage(bibliotheque):
    """Les commandes qui modifient l'AD doivent être dans un bloc d'Invoke-ADRemedyAction
    (ou dans la restauration) : aucune ne doit être appelée « à nu » dans le corps."""
    modif = re.compile(r"^\s*(Set-ADObject|Remove-ADObject|New-ADObject|Set-Acl|Enable-ADOptionalFeature|Set-ADAccountPassword)\b")
    for s in bibliotheque:
        corps = s.contenu.split("CORRECTION — famille", 1)[1]
        lignes = corps.splitlines()
        for i, ligne in enumerate(lignes):
            if modif.match(ligne):
                contexte = "\n".join(lignes[max(0, i - 12):i])
                assert "-Bloc {" in contexte or "Restore-ADRemedyElementFamille" in contexte, f"{s.nom_fichier} : {ligne.strip()}"


def test_pas_de_conversion_non_parenthesee_en_argument(bibliotheque):
    """[bool]$x passé en argument de commande est lu comme une chaîne : il faut ([bool]$x)."""
    for s in bibliotheque:
        assert not re.search(r"-ArgumentList[^\n]*[ ,]\[(bool|int|int64|string)\]\$", s.contenu), s.nom_fichier


def test_filtres_ldap_uniquement(bibliotheque):
    """Les recherches AD utilisent -LDAPFilter (-Filter n'est admis qu'avec « * ») : la syntaxe
    -Filter varie selon les versions du module et se prête mal à l'insertion de données."""
    for s in bibliotheque:
        for m in re.finditer(r"(?:Get|Search)-AD\w*[^\n]*?\s-Filter\s+([^\s)]+)", _code_hors_chaines(s.contenu)):
            assert m.group(1) == "*", f"{s.nom_fichier} : -Filter {m.group(1)}"


def test_mode_irreversible_signale(bibliotheque):
    config = charger_configuration()["regles"]
    for s in bibliotheque:
        attendu = bool(config[s.risk_id].get("irreversible"))
        assert ("$RegleIrreversible  = $true" in s.contenu) == attendu, s.nom_fichier


# --- Échappement (anti-injection) ----------------------------------------------------

def test_ps_str_neutralise_les_apostrophes():
    assert ps_str("a'b") == "'a''b'"
    assert ps_str("a’b") == "'a’’b'"      # apostrophe typographique
    assert ps_str("$(calc)") == "'$(calc)'"              # pas d'interprétation entre apostrophes
    assert ps_str("a\r\nb\x00c") == "'a  b c'"


def test_ps_litteraux():
    assert ps(None) == "$null" and ps(True) == "$true" and ps(False) == "$false"
    assert ps(42) == "42"
    assert ps([]) == "@()" and ps({}) == "@{}"
    assert ps(["a", 1]) == "@('a', 1)"
    assert ps({"k'": "v"}) == "@{ 'k''' = 'v' }"


def test_ps_comment_ne_ferme_pas_le_bloc_d_aide():
    assert "#>" not in ps_comment("fin #> Invoke-Evil <# début")


CHARGES = [
    "x'; Invoke-Evil; '",
    "x’; Invoke-Evil; ‘",
    "#> Invoke-Evil <#",
    "$(Invoke-Evil)",
    "`$(Invoke-Evil)",
    "x\nInvoke-Evil",
    "\"; Invoke-Evil; \"",
]


def _code_hors_chaines(script: str) -> str:
    """Retire les commentaires et les chaînes entre apostrophes (règles de PowerShell)
    pour ne garder que le code réellement interprété."""
    quotes = "'‘’‚‛"
    sortie, i, n = [], 0, len(script)
    while i < n:
        if script.startswith("<#", i):
            fin = script.find("#>", i + 2)
            i = n if fin < 0 else fin + 2
        elif script[i] == "#":
            fin = script.find("\n", i)
            i = n if fin < 0 else fin
        elif script[i] in quotes:
            i += 1
            while i < n:
                if script[i] in quotes:
                    if i + 1 < n and script[i + 1] in quotes:
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            sortie.append("''")
        else:
            sortie.append(script[i])
            i += 1
    return "".join(sortie)


def _rapport_piege():
    regles = []
    for risk_id in ("S-Inactive", "P-Kerberoasting", "A-CertTempAnyone", "P-UnconstrainedDelegation", "S-SIDHistory"):
        regles.append(RiskRule(risk_id=risk_id, category="Anomalies", model="m", points=10,
                               rationale="constat " + CHARGES[2], details=[f"User: {c} Groups: {c}" for c in CHARGES]))
    domaine = DomainInfo(fqdn="evil'; Invoke-Evil; '.local")
    return AuditReport(domain=domaine, scores=Scores(), rules=regles, source_file="rapport#>Invoke-Evil<#.xml")


def test_rapport_piege_n_injecte_aucune_commande():
    plan = build_plan(_rapport_piege())
    scripts = generer_scripts(plan)
    assert scripts
    for s in scripts:
        assert "Invoke-Evil" in s.contenu                       # la donnée est bien présente…
        code = _code_hors_chaines(s.contenu)
        assert "Invoke-Evil" not in code, s.nom_fichier         # …mais jamais comme du code


# --- Données utilitaires ---------------------------------------------------------------

def test_analyse_des_details():
    objets = analyser_details("A-CertEnrollHttp", ["Server: SRV-CA.lab.local Service: CertSrv"])
    assert objets[0]["Server"] == "SRV-CA.lab.local" and objets[0]["Service"] == "CertSrv"
    assert objets[0]["Ligne"].startswith("Server:")
    assert analyser_details("A-CertEnrollHttp", ["format inattendu"]) == [{"Ligne": "format inattendu"}]


def test_sddl_binaire():
    octets = base64.b64decode(sddl_binaire_b64("O:BAG:BAD:(A;;0x1;;;AU)"))
    assert octets[0] == 1                                    # révision
    assert int.from_bytes(octets[2:4], "little") & 0x8000    # SE_SELF_RELATIVE
    assert b"\x01\x01\x00\x00\x00\x00\x00\x05\x0b\x00\x00\x00" in octets    # SID S-1-5-11


# --- Assemblage ------------------------------------------------------------------------

def test_archive_zip_du_rapport_exemple():
    plan = build_plan(parse_file(SAMPLE))
    with zipfile.ZipFile(io.BytesIO(creer_zip(plan))) as z:
        noms = z.namelist()
        assert "LISEZMOI.txt" in noms and "plan.json" in noms
        scripts = [n for n in noms if n.endswith(".ps1")]
        assert len(scripts) == len(plan.actions)
        assert all(re.match(r"(Semaine[1-4]|Projets)/Remediate-", n) for n in scripts)
        lisezmoi = z.read("LISEZMOI.txt").decode("utf-8-sig")
        assert "ORDRE D'EXÉCUTION" in lisezmoi
        assert json.loads(z.read("plan.json"))["semaines"]


def test_scripts_du_rapport_contiennent_le_constat():
    plan = build_plan(parse_file(SAMPLE))
    for s, a in zip(generer_scripts(plan), plan.actions):
        assert "Planification :" in s.contenu
        if a.rule.details:
            assert "OBJETS SIGNALÉS PAR LE RAPPORT" in s.contenu


def test_ligne_de_commande(tmp_path):
    assert main(["--toutes-les-regles", "--sortie", str(tmp_path / "bib")]) == 0
    assert len(list((tmp_path / "bib").glob("Remediate-*.ps1"))) == 187
    assert main([str(SAMPLE), "--sortie", str(tmp_path / "s"), "--zip", str(tmp_path / "s.zip")]) == 0
    assert (tmp_path / "s" / "LISEZMOI.txt").is_file() and (tmp_path / "s.zip").is_file()


# --- Tests PowerShell (facultatifs) ------------------------------------------------------

def _powershell():
    return os.environ.get("ADREMEDY_PWSH") or shutil.which("pwsh")


requiert_pwsh = pytest.mark.skipif(not _powershell(), reason="PowerShell 7 (pwsh) non disponible")


def _executer_ps(code: str, timeout: int = 900) -> subprocess.CompletedProcess:
    return subprocess.run([_powershell(), "-NoProfile", "-NonInteractive", "-Command", code],
                          capture_output=True, text=True, encoding="utf-8", timeout=timeout)


@pytest.fixture(scope="module")
def dossier_bibliotheque(tmp_path_factory, bibliotheque):
    d = tmp_path_factory.mktemp("bibliotheque")
    for s in bibliotheque:
        (d / s.nom_fichier).write_bytes(s.octets())
    return d


@requiert_pwsh
def test_scripts_valides_pour_powershell(dossier_bibliotheque):
    """Aucune erreur de syntaxe (analyseur PowerShell) dans les 187 scripts."""
    code = (f"$e = 0; Get-ChildItem '{dossier_bibliotheque}' -Filter *.ps1 | ForEach-Object {{ "
            "$err = $null; [void][System.Management.Automation.Language.Parser]::ParseFile($_.FullName, [ref]$null, [ref]$err); "
            "if ($err) { $e += $err.Count; Write-Output \"$($_.Name) : $($err[0].Message)\" } }; Write-Output \"ERREURS=$e\"")
    r = _executer_ps(code)
    assert "ERREURS=0" in r.stdout, r.stdout + r.stderr


@requiert_pwsh
def test_psscriptanalyzer(dossier_bibliotheque):
    r = _executer_ps("if (Get-Module -ListAvailable PSScriptAnalyzer) { 'OUI' } else { 'NON' }", timeout=120)
    if "OUI" not in r.stdout:
        pytest.skip("module PSScriptAnalyzer non installé (Install-Module PSScriptAnalyzer -Scope CurrentUser)")
    reglages = DOSSIER_PS / "PSScriptAnalyzerSettings.psd1"
    r = _executer_ps(f"$r = Invoke-ScriptAnalyzer -Path '{dossier_bibliotheque}' -Settings '{reglages}'; "
                     "$r | ForEach-Object { \"$($_.ScriptName) l.$($_.Line) [$($_.RuleName)] $($_.Message)\" }; \"TOTAL=$(@($r).Count)\"")
    assert "TOTAL=0" in r.stdout, r.stdout[-4000:] + r.stderr


@requiert_pwsh
def test_faux_active_directory(dossier_bibliotheque, tmp_path):
    """Simulation sans effet, exécution effective, restauration à l'identique (hors actions irréversibles)."""
    irreversibles = {k for k, v in charger_configuration()["regles"].items() if v.get("irreversible")}
    if os.environ.get("ADREMEDY_TEST_COMPLET") == "1":
        regles = []
    else:
        regles = ["A-AdminSDHolder", "A-CertTempAnyone", "A-DC-Spooler", "A-DnsZoneUpdate1", "A-DsHeuristicsAnonymous",
                  "A-LMHashAuthorized", "A-PreWin2000Anonymous", "P-Delegated", "P-RODCNeverReveal", "P-UnconstrainedDelegation",
                  "S-DC-SubnetMissing", "S-Inactive", "S-SIDHistory", "T-SIDFiltering", "A-WSUS-SslProtocol", "S-OS-XP"]
    resultat = tmp_path / "resultat.json"
    liste = ",".join(f"'{r}'" for r in regles)
    code = (f"& '{DOSSIER_PS / 'Invoke-TestScripts.ps1'}' -DossierScripts '{dossier_bibliotheque}' "
            f"-DossierTravail '{tmp_path}' -Resultat '{resultat}' -VerifierRestauration"
            + (f" -Regles @({liste})" if regles else ""))
    r = _executer_ps(code, timeout=1800)
    assert resultat.is_file(), r.stdout[-3000:] + r.stderr[-3000:]
    resultats = json.loads(resultat.read_text(encoding="utf-8-sig"))
    resultats = resultats if isinstance(resultats, list) else [resultats]
    assert len(resultats) == (len(regles) or 187)
    problemes = []
    for x in resultats:
        risk_id = x["Script"][len("Remediate-"):-len(".ps1")]
        if x["Erreur"]:
            problemes.append(f"{x['Script']} : {x['Erreur']}")
        elif x["Simulation"] != 0 or x["ErreursExecution"]:
            problemes.append(f"{x['Script']} : code {x['Simulation']} / {x['ErreursExecution']} erreur(s)")
        elif x["EtatIdentique"] is False and not any(dossier_regle(i) == risk_id for i in irreversibles):
            problemes.append(f"{x['Script']} : état différent après restauration")
    assert not problemes, "\n".join(problemes)
