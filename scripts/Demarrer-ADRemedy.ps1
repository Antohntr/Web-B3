<#
.SYNOPSIS
    Démarre le site web et l'API d'ADRemedy sur ce poste.

.DESCRIPTION
    Lance le serveur Waitress avec l'environnement virtuel créé par Installer-ADRemedy.ps1,
    puis ouvre le site dans le navigateur. Le site n'écoute que sur ce poste (127.0.0.1)
    sauf si -Reseau est indiqué.

    Arrêt du serveur : Ctrl+C dans cette fenêtre. Les analyses sont gardées en mémoire
    et disparaissent à l'arrêt.

.PARAMETER Port
    Port d'écoute (défaut : 8080).

.PARAMETER Reseau
    Rend le site accessible depuis les autres postes du réseau. Le trafic n'est PAS chiffré :
    à réserver à un réseau d'administration, ou derrière un proxy HTTPS.

.PARAMETER CleApi
    Exige l'en-tête X-API-Key avec cette valeur pour utiliser l'API (recommandé avec -Reseau).

.PARAMETER SansNavigateur
    N'ouvre pas le navigateur.

.PARAMETER CheminVenv
    Environnement virtuel Python. Par défaut : %USERPROFILE%\venvs\adremedy

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\Demarrer-ADRemedy.ps1

.EXAMPLE
    .\scripts\Demarrer-ADRemedy.ps1 -Port 5000 -SansNavigateur
#>
[CmdletBinding()]
param(
    [ValidateRange(1, 65535)][int]$Port = 8080,
    [switch]$Reseau,
    [string]$CleApi,
    [switch]$SansNavigateur,
    [string]$CheminVenv = (Join-Path $env:USERPROFILE 'venvs\adremedy')
)

Set-StrictMode -Version 2.0
# 'Continue' et non 'Stop' : sous Windows PowerShell 5.1, avec 'Stop', le moindre message de
# Python sur la sortie d'erreur (avertissement, module absent) interromprait le script.
# Les erreurs sont contrôlées par $LASTEXITCODE après chaque appel à Python.
$ErrorActionPreference = 'Continue'
$RacineProjet = Split-Path -Parent $PSScriptRoot
$python = Join-Path $CheminVenv 'Scripts\python.exe'

if (-not (Test-Path $python)) {
    Write-Host "[X] Environnement Python introuvable : $CheminVenv" -ForegroundColor Red
    Write-Host "    Installez d'abord l'outil : powershell -ExecutionPolicy Bypass -File .\scripts\Installer-ADRemedy.ps1"
    exit 1
}

$null = & $python -c "import flask, waitress, reportlab" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[!] Bibliothèques du site manquantes (Flask, Waitress, ReportLab) : installation..." -ForegroundColor Yellow
    & $python -m pip install -r (Join-Path $RacineProjet 'requirements.txt') --quiet --disable-pip-version-check 2>&1 | ForEach-Object { "$_" }
    if ($LASTEXITCODE -ne 0) { Write-Host "[X] Installation impossible (accès Internet ou proxy ?)." -ForegroundColor Red; exit 1 }
    Write-Host "[OK] Bibliothèques installées." -ForegroundColor Green
}

$arguments = @('-m', 'adremedy.web', '--port', $Port)
if ($Reseau) { $arguments += @('--hote', '0.0.0.0') }
if (-not $SansNavigateur) { $arguments += '--ouvrir' }
if ($CleApi) { $env:ADREMEDY_CLE_API = $CleApi }

Push-Location $RacineProjet
try {
    & $python @arguments
} finally {
    Pop-Location
    if ($CleApi) { Remove-Item Env:\ADREMEDY_CLE_API -ErrorAction SilentlyContinue }
}
