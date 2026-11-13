<#
.SYNOPSIS
    Construit l'application Windows ADRemedy : ADRemedy.exe puis son installateur.

.DESCRIPTION
    À lancer UNE FOIS sur un poste Windows 10/11 (x64) pour produire les fichiers à distribuer :
      1. prépare un environnement Python dédié à la construction ;
      2. installe les bibliothèques de l'outil + pywebview (fenêtre) + PyInstaller (empaquetage) ;
      3. lance les tests automatisés ;
      4. construit dist\ADRemedy\ADRemedy.exe avec PyInstaller ;
      5. vérifie l'exécutable (ADRemedy.exe --autotest) ;
      6. construit l'installateur dist\ADRemedy-<version>-installation.exe avec Inno Setup
         (proposé à l'installation via winget s'il est absent).

    Aucun droit administrateur n'est nécessaire.

.PARAMETER SansTests
    Ne lance pas les tests automatisés (construction plus rapide).

.PARAMETER SansInstallateur
    S'arrête après ADRemedy.exe (pas d'installateur Inno Setup).

.PARAMETER Oui
    Répond « oui » automatiquement (installation d'Inno Setup par winget).

.PARAMETER CheminVenv
    Environnement Python de construction. Par défaut : %USERPROFILE%\venvs\adremedy-construction

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\packaging\Construire-Application.ps1
#>
[CmdletBinding()]
param(
    [switch]$SansTests,
    [switch]$SansInstallateur,
    [switch]$Oui,
    [string]$CheminVenv = (Join-Path $env:USERPROFILE 'venvs\adremedy-construction')
)

Set-StrictMode -Version 2.0
# 'Continue' : sous Windows PowerShell 5.1, 'Stop' interromprait le script au premier message
# écrit par Python ou pip sur la sortie d'erreur. Chaque étape contrôle $LASTEXITCODE.
$ErrorActionPreference = 'Continue'
$Racine = Split-Path -Parent $PSScriptRoot
$Dist = Join-Path $Racine 'dist'

function Write-Etape([string]$Texte) { Write-Host "`n==> $Texte" -ForegroundColor Cyan }
function Write-Ok([string]$Texte)    { Write-Host "    [OK] $Texte" -ForegroundColor Green }
function Write-Alerte([string]$Texte){ Write-Host "    [!]  $Texte" -ForegroundColor Yellow }
function Write-Echec([string]$Texte)  { Write-Host "    [X]  $Texte" -ForegroundColor Red; exit 1 }

$version = ([regex]::Match((Get-Content (Join-Path $Racine 'adremedy\__init__.py') -Raw), '__version__ = "([^"]+)"')).Groups[1].Value
Write-Host "Construction de ADRemedy $version" -ForegroundColor White
Write-Host "Projet : $Racine"
if ([Environment]::Is64BitOperatingSystem -eq $false) { Write-Echec "Windows 64 bits requis." }

# 1. Environnement Python ---------------------------------------------------------
Write-Etape "1/6 Environnement Python de construction : $CheminVenv"
$python = Join-Path $CheminVenv 'Scripts\python.exe'
if (-not (Test-Path $python)) {
    $lanceur = Get-Command py -ErrorAction SilentlyContinue
    if ($lanceur) { & py -3 -m venv $CheminVenv } else { & python -m venv $CheminVenv }
    if (-not (Test-Path $python)) { Write-Echec "Création impossible : installez d'abord l'outil (scripts\Installer-ADRemedy.ps1), qui installe Python." }
}
Write-Ok (& $python --version)

# 2. Bibliothèques ------------------------------------------------------------------
Write-Etape "2/6 Bibliothèques (outil, fenêtre, empaquetage)"
& $python -m pip install --upgrade pip --quiet --disable-pip-version-check 2>&1 | ForEach-Object { "$_" }
$fichiers = @('-r', (Join-Path $Racine 'requirements.txt'), '-r', (Join-Path $Racine 'packaging\requirements-application.txt'))
if (-not $SansTests) { $fichiers += @('-r', (Join-Path $Racine 'requirements-dev.txt')) }
& $python -m pip install @fichiers --quiet --disable-pip-version-check 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Echec "Installation des bibliothèques impossible (accès Internet ou proxy ?)." }
Write-Ok "Bibliothèques installées."

# 3. Tests ------------------------------------------------------------------------------
if ($SansTests) {
    Write-Etape "3/6 Tests ignorés (-SansTests)"
} else {
    Write-Etape "3/6 Tests automatisés"
    Push-Location $Racine
    & $python -m pytest -q -p no:cacheprovider
    $code = $LASTEXITCODE
    Pop-Location
    if ($code -ne 0) { Write-Echec "Des tests échouent : construction annulée." }
    Write-Ok "Tous les tests passent."
}

# 4. PyInstaller --------------------------------------------------------------------------
Write-Etape "4/6 Construction de ADRemedy.exe (PyInstaller, 1 à 3 minutes)"
$travail = Join-Path $env:TEMP 'adremedy-construction'
Push-Location $Racine
& $python -m PyInstaller --noconfirm --clean --log-level WARN --distpath $Dist --workpath $travail (Join-Path $Racine 'packaging\adremedy.spec') 2>&1 | ForEach-Object { "$_" }
$code = $LASTEXITCODE
Pop-Location
$exe = Join-Path $Dist 'ADRemedy\ADRemedy.exe'
if ($code -ne 0 -or -not (Test-Path $exe)) { Write-Echec "PyInstaller a échoué (voir les messages ci-dessus)." }
Write-Ok "Exécutable : $exe"

# 5. Vérification de l'exécutable ------------------------------------------------------------
Write-Etape "5/6 Vérification de l'exécutable (--autotest)"
$rapport = Join-Path $env:LOCALAPPDATA 'ADRemedy\autotest.txt'
if (Test-Path $rapport) { Remove-Item $rapport -Force }      # pas de faux positif avec un ancien résultat
$processus = $null
try {
    $processus = Start-Process -FilePath $exe -ArgumentList '--autotest' -Wait -PassThru -WindowStyle Hidden -ErrorAction Stop
} catch {
    Write-Alerte "Windows a bloqué le lancement de ADRemedy.exe pour l'autotest ($($_.Exception.Message))."
    Write-Alerte "C'est le Contrôle intelligent des applications (exécutable non signé) : la construction continue,"
    Write-Alerte "et l'application s'ouvrira par ses raccourcis (scripts\Creer-Raccourcis.ps1)."
}
if ($processus) {
    if (Test-Path $rapport) { Get-Content $rapport -Encoding UTF8 | ForEach-Object { Write-Host "    $_" } }
    if ($processus.ExitCode -ne 0) { Write-Echec "L'exécutable ne fonctionne pas correctement (code $($processus.ExitCode))." }
    Write-Ok "L'exécutable fonctionne."
}

# 6. Installateur ------------------------------------------------------------------------------
if ($SansInstallateur) {
    Write-Etape "6/6 Installateur ignoré (-SansInstallateur)"
} else {
    Write-Etape "6/6 Installateur (Inno Setup)"
    $candidats = @(
        (Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6\ISCC.exe'),
        (Join-Path $env:ProgramFiles 'Inno Setup 6\ISCC.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Inno Setup 6\ISCC.exe')
    )
    $iscc = $candidats | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
    if (-not $iscc) {
        Write-Alerte "Inno Setup 6 (gratuit) n'est pas installé : il fabrique le programme d'installation."
        $accord = $Oui
        if (-not $accord) { $accord = (Read-Host "    L'installer maintenant avec winget ? (O/N)") -match '^[oOyY]' }
        if ($accord -and (Get-Command winget -ErrorAction SilentlyContinue)) {
            & winget install -e --id JRSoftware.InnoSetup --accept-package-agreements --accept-source-agreements
            $iscc = $candidats | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
        }
    }
    if (-not $iscc) {
        Write-Alerte "Installateur non construit. Installez Inno Setup 6 (https://jrsoftware.org/isdl.php) puis relancez,"
        Write-Alerte "ou distribuez directement le dossier dist\ADRemedy (ADRemedy.exe s'y lance par double-clic)."
    } else {
        & $iscc "/DVersion=$version" /Q (Join-Path $Racine 'packaging\ADRemedy.iss')
        $setup = Join-Path $Dist "ADRemedy-$version-installation.exe"
        if ($LASTEXITCODE -ne 0 -or -not (Test-Path $setup)) { Write-Echec "Inno Setup a échoué (voir les messages ci-dessus)." }
        Write-Ok "Installateur : $setup"
    }
}

Write-Host "`nConstruction terminée." -ForegroundColor Green
Write-Host "  Application : $exe"
Write-Host "  À distribuer : le fichier dist\ADRemedy-$version-installation.exe (ou le dossier dist\ADRemedy)."
exit 0
