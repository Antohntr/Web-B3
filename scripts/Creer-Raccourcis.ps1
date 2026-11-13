<#
.SYNOPSIS
    Crée les raccourcis « ADRemedy » (menu Démarrer et Bureau) qui ouvrent l'application
    à partir du code source, sans exécutable à signer.

.DESCRIPTION
    Sur un poste où le Contrôle intelligent des applications (Smart App Control) est actif,
    un ADRemedy.exe non signé est bloqué. Ces raccourcis lancent la même application avec
    l'interpréteur Python de l'environnement de construction (pythonw.exe, signé par la
    Python Software Foundation) : Windows l'accepte, sans réduire la protection du poste.

    Avantages pour le développement : les modifications du code (VS Code) sont prises en
    compte au prochain lancement, sans reconstruire l'exécutable.

    Prérequis : avoir lancé une fois packaging\Construire-Application.ps1 (ou installé
    requirements.txt et packaging\requirements-application.txt dans l'environnement).

.PARAMETER CheminVenv
    Environnement Python à utiliser. Par défaut : %USERPROFILE%\venvs\adremedy-construction

.PARAMETER SansBureau
    Ne crée pas de raccourci sur le Bureau.

.PARAMETER Supprimer
    Supprime les raccourcis créés par ce script.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\Creer-Raccourcis.ps1
#>
[CmdletBinding()]
param(
    [string]$CheminVenv = (Join-Path $env:USERPROFILE 'venvs\adremedy-construction'),
    [switch]$SansBureau,
    [switch]$Supprimer
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Continue'
$Racine = Split-Path -Parent $PSScriptRoot
$DossierMenu = Join-Path ([Environment]::GetFolderPath('Programs')) 'ADRemedy (sources)'
$RaccourciMenu = Join-Path $DossierMenu 'ADRemedy.lnk'
$RaccourciBureau = Join-Path ([Environment]::GetFolderPath('Desktop')) 'ADRemedy.lnk'

function Write-Ok([string]$Texte)    { Write-Host "    [OK] $Texte" -ForegroundColor Green }
function Write-Echec([string]$Texte) { Write-Host "    [X]  $Texte" -ForegroundColor Red }

if ($Supprimer) {
    foreach ($f in @($RaccourciMenu, $RaccourciBureau)) {
        if (Test-Path $f) { Remove-Item -LiteralPath $f -Force; Write-Ok "Supprimé : $f" }
    }
    if ((Test-Path $DossierMenu) -and -not (Get-ChildItem $DossierMenu)) { Remove-Item -LiteralPath $DossierMenu -Force }
    exit 0
}

# 1. Vérifications -----------------------------------------------------------------
$pythonw = Join-Path $CheminVenv 'Scripts\pythonw.exe'
$python = Join-Path $CheminVenv 'Scripts\python.exe'
if (-not (Test-Path $pythonw)) {
    Write-Echec "Environnement introuvable : $CheminVenv"
    Write-Host  "    Lancez d'abord : powershell -ExecutionPolicy Bypass -File .\packaging\Construire-Application.ps1 -SansInstallateur"
    exit 1
}
Push-Location $Racine
$null = & $python -c "import webview, waitress, flask, adremedy.bureau" 2>&1
$code = $LASTEXITCODE
Pop-Location
if ($code -ne 0) {
    Write-Echec "Bibliothèques manquantes dans $CheminVenv (pywebview, Flask…)."
    Write-Host  "    Lancez : & `"$python`" -m pip install -r requirements.txt -r packaging\requirements-application.txt"
    exit 1
}
Write-Ok "Python et bibliothèques présents."

# 2. Raccourcis ----------------------------------------------------------------------
$shell = New-Object -ComObject WScript.Shell
function New-Raccourci([string]$Chemin) {
    $dossier = Split-Path -Parent $Chemin
    if (-not (Test-Path $dossier)) { New-Item -ItemType Directory -Path $dossier -Force | Out-Null }
    $lnk = $shell.CreateShortcut($Chemin)
    $lnk.TargetPath = $pythonw
    $lnk.Arguments = '-m adremedy.bureau'
    $lnk.WorkingDirectory = $Racine
    $lnk.IconLocation = (Join-Path $Racine 'packaging\adremedy.ico') + ',0'
    $lnk.Description = 'ADRemedy — plan de remédiation Active Directory'
    $lnk.Save()
    Write-Ok "Raccourci : $Chemin"
}
New-Raccourci $RaccourciMenu
if (-not $SansBureau) { New-Raccourci $RaccourciBureau }

Write-Host "`nADRemedy s'ouvre maintenant par double-clic sur le raccourci (menu Démarrer : « ADRemedy (sources) »)." -ForegroundColor Green
Write-Host "Si le dossier du projet est déplacé, relancez ce script. Suppression : -Supprimer"
exit 0
