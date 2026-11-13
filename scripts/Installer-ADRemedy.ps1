<#
.SYNOPSIS
    Installe l'outil ADRemedy (site web, API et ligne de commande) sur un poste Windows.

.DESCRIPTION
    Ce script prépare tout ce dont l'outil a besoin pour fonctionner :
      1. vérifie (et installe si besoin, avec votre accord) Python 3.10 ou plus récent ;
      2. crée un environnement virtuel Python dédié, hors de OneDrive ;
      3. installe les bibliothèques du projet (requirements.txt) ;
      4. lance les tests automatisés pour prouver que l'installation fonctionne.

    Il ne modifie rien en dehors de votre profil utilisateur et n'a PAS besoin des droits administrateur.

.PARAMETER CheminVenv
    Emplacement de l'environnement virtuel. Par défaut : %USERPROFILE%\venvs\adremedy

.PARAMETER SansTests
    N'installe pas les outils de test et ne lance pas les tests (installation « utilisateur » plus légère).

.PARAMETER Oui
    Répond automatiquement « oui » aux questions (installation de Python par winget).

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\Installer-ADRemedy.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\Installer-ADRemedy.ps1 -SansTests
#>
[CmdletBinding()]
param(
    [string]$CheminVenv = (Join-Path $env:USERPROFILE 'venvs\adremedy'),
    [switch]$SansTests,
    [switch]$Oui
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'

$VersionMinimale = [version]'3.10'
$ReponseAutomatique = [bool]$Oui
$RacineProjet = Split-Path -Parent $PSScriptRoot

function Write-Etape([string]$Texte) { Write-Host "`n==> $Texte" -ForegroundColor Cyan }
function Write-Ok([string]$Texte)    { Write-Host "    [OK] $Texte" -ForegroundColor Green }
function Write-Alerte([string]$Texte){ Write-Host "    [!]  $Texte" -ForegroundColor Yellow }
function Write-Echec([string]$Texte) { Write-Host "    [X]  $Texte" -ForegroundColor Red }

function Test-Administrateur {
    $identite = [Security.Principal.WindowsIdentity]::GetCurrent()
    return (New-Object Security.Principal.WindowsPrincipal($identite)).IsInRole(
        [Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Import-CheminSession {
    # Après une installation, le PATH n'est relu qu'à l'ouverture d'une nouvelle fenêtre.
    # On le recharge ici pour pouvoir continuer sans fermer PowerShell.
    $machine = [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $utilisateur = [Environment]::GetEnvironmentVariable('Path', 'User')
    $env:Path = "$machine;$utilisateur"
}

function Get-Python {
    <# Renvoie la commande Python à utiliser (lanceur « py » de préférence) et sa version. #>
    $candidats = @(
        @{ Commande = 'py'; Arguments = @('-3') },
        @{ Commande = 'python'; Arguments = @() }
    )
    foreach ($c in $candidats) {
        $exe = Get-Command $c.Commande -ErrorAction SilentlyContinue
        if (-not $exe) { continue }
        # L'alias « python » du Microsoft Store ouvre le Store au lieu d'exécuter Python : on l'écarte.
        if ($exe.Source -like '*WindowsApps*') { continue }
        try {
            # Pas de guillemets doubles dans l'argument : PowerShell 5.1 et 7 les transmettent différemment.
            $sortie = & $c.Commande @($c.Arguments + @('-c', 'import sys; print(''.''.join(map(str, sys.version_info[:3])))')) 2>$null
            if ($LASTEXITCODE -eq 0 -and $sortie) {
                return [pscustomobject]@{ Commande = $c.Commande; Arguments = $c.Arguments; Version = [version]($sortie | Select-Object -Last 1) }
            }
        } catch { continue }
    }
    return $null
}

function Confirm-Action([string]$Question) {
    if ($ReponseAutomatique) { return $true }
    $reponse = Read-Host "$Question [O/n]"
    return ($reponse -eq '' -or $reponse -match '^(o|oui|y|yes)$')
}

# ---------------------------------------------------------------------------
Write-Host "Installation de ADRemedy — générateur de remédiation Active Directory" -ForegroundColor White
Write-Host "Projet : $RacineProjet"

if (-not (Test-Path (Join-Path $RacineProjet 'requirements.txt'))) {
    Write-Echec "requirements.txt introuvable : lancez ce script depuis le dossier scripts du projet."
    exit 1
}

if (Test-Administrateur) {
    Write-Alerte "PowerShell est lancé en ADMINISTRATEUR. Ce n'est pas nécessaire pour installer l'outil,"
    Write-Alerte "et les fichiers créés risquent ensuite d'être inaccessibles depuis une session normale."
    if (-not (Confirm-Action "Continuer quand même ?")) { exit 1 }
}

# 1. Python ---------------------------------------------------------------
Write-Etape "1/4 Vérification de Python (version $VersionMinimale minimum)"
$python = Get-Python
if (-not $python -or $python.Version -lt $VersionMinimale) {
    if ($python) { Write-Alerte "Python $($python.Version) trouvé, trop ancien." } else { Write-Alerte "Python n'est pas installé." }
    $winget = Get-Command winget -ErrorAction SilentlyContinue
    if (-not $winget) {
        Write-Echec "winget est indisponible. Installez Python 3.12 depuis https://www.python.org/downloads/windows/"
        Write-Echec "en cochant « Add python.exe to PATH », puis relancez ce script."
        exit 1
    }
    if (-not (Confirm-Action "Installer Python 3.12 avec winget ?")) { exit 1 }
    winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
    Import-CheminSession
    $python = Get-Python
    if (-not $python) {
        Write-Echec "Python est installé mais pas encore visible. Fermez PowerShell, rouvrez-le et relancez ce script."
        exit 1
    }
}
Write-Ok "Python $($python.Version) ($($python.Commande))"

# 2. Environnement virtuel -------------------------------------------------
Write-Etape "2/4 Environnement virtuel : $CheminVenv"
if ($CheminVenv -like '*OneDrive*') {
    Write-Alerte "L'environnement virtuel est dans OneDrive : la synchronisation risque de ralentir ou de verrouiller des fichiers."
}
$pythonVenv = Join-Path $CheminVenv 'Scripts\python.exe'
if (Test-Path $pythonVenv) {
    Write-Ok "Environnement existant réutilisé."
} else {
    $parent = Split-Path -Parent $CheminVenv
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Path $parent | Out-Null }
    & $python.Commande @($python.Arguments + @('-m', 'venv', $CheminVenv))
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path $pythonVenv)) { Write-Echec "Création de l'environnement virtuel impossible."; exit 1 }
    Write-Ok "Environnement virtuel créé."
}

# 3. Bibliothèques ---------------------------------------------------------
Write-Etape "3/4 Installation des bibliothèques"
& $pythonVenv -m pip install --upgrade pip --quiet --disable-pip-version-check
$fichiers = @('-r', (Join-Path $RacineProjet 'requirements.txt'))
if (-not $SansTests) { $fichiers += @('-r', (Join-Path $RacineProjet 'requirements-dev.txt')) }
& $pythonVenv -m pip install @fichiers --quiet --disable-pip-version-check
if ($LASTEXITCODE -ne 0) {
    Write-Echec "L'installation des bibliothèques a échoué (accès Internet ou proxy ?)."
    Write-Echec "Derrière un proxy d'entreprise : définissez HTTPS_PROXY puis relancez le script."
    exit 1
}
Write-Ok "Bibliothèques installées."

# 4. Tests -----------------------------------------------------------------
if ($SansTests) {
    Write-Etape "4/4 Tests ignorés (-SansTests)"
} else {
    Write-Etape "4/4 Vérification par les tests automatisés"
    Push-Location $RacineProjet
    try {
        & $pythonVenv -m pytest -q -p no:cacheprovider
        $codeTests = $LASTEXITCODE
    } finally { Pop-Location }
    if ($codeTests -ne 0) { Write-Echec "Des tests échouent : l'installation n'est pas fiable. Voir docs\guides\installation.md (Dépannage)."; exit 1 }
    Write-Ok "Tous les tests passent."
}

Write-Host "`nInstallation terminée." -ForegroundColor Green
Write-Host "Pour utiliser l'outil dans une nouvelle fenêtre PowerShell :"
Write-Host "    & `"$CheminVenv\Scripts\Activate.ps1`""
Write-Host "    cd `"$RacineProjet`""
Write-Host "    python -m adremedy.scoring C:\chemin\vers\ad_hc_mondomaine.xml"
Write-Host "`nPour démarrer le site web et l'API (http://127.0.0.1:8080) :"
Write-Host "    powershell -ExecutionPolicy Bypass -File .\scripts\Demarrer-ADRemedy.ps1"
Write-Host "`nÉtape suivante : vérifier le poste qui exécutera les scripts de remédiation :"
Write-Host "    powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1"
exit 0
