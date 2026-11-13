<#
.SYNOPSIS
    Vérifie qu'un poste Windows peut exécuter les scripts de remédiation ADRemedy.

.DESCRIPTION
    Les scripts de remédiation agissent sur Active Directory, les GPO, le DNS et les contrôleurs
    de domaine. Ce script contrôle, sans rien modifier :
      - la version de Windows PowerShell et la politique d'exécution ;
      - l'appartenance du poste au domaine et l'accès à un contrôleur de domaine ;
      - la présence des modules RSAT (ActiveDirectory, GroupPolicy, DnsServer) et du module LAPS ;
      - les outils en ligne de commande (repadmin, dcdiag, netdom) ;
      - les droits du compte utilisé (Admins du domaine, Administrateurs de l'entreprise) ;
      - l'accès à distance (WinRM) aux contrôleurs de domaine ;
      - la possibilité d'écrire les journaux dans C:\Logs_Remediation_AD.

    Avec -Installer, il installe les modules RSAT manquants (droits administrateur requis).

.PARAMETER Installer
    Installe les composants RSAT manquants (Add-WindowsCapability sur Windows 10/11,
    Install-WindowsFeature sur Windows Server). Nécessite une session administrateur.

.PARAMETER SansTestDC
    Ne teste pas l'accès WinRM aux contrôleurs de domaine (plus rapide).

.PARAMETER CheminJournaux
    Dossier des journaux de remédiation. Par défaut : C:\Logs_Remediation_AD

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1

.EXAMPLE
    # Dans un PowerShell lancé en administrateur :
    powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1 -Installer
#>
[CmdletBinding()]
param(
    [switch]$Installer,
    [switch]$SansTestDC,
    [string]$CheminJournaux = 'C:\Logs_Remediation_AD'
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Continue'

# Composants RSAT : nom de capacité (Windows 10/11) et nom de fonctionnalité (Windows Server).
# Liste identique à data\prerequis.yaml (vérifié par les tests du projet).
$Composants = @(
    [pscustomobject]@{ Module = 'ActiveDirectory'; Obligatoire = $true
        Client = 'Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0'; Serveur = @('RSAT-AD-PowerShell', 'RSAT-ADDS-Tools')
        Usage = 'Comptes, groupes, ACL, délégations, approbations (la majorité des scripts)' },
    [pscustomobject]@{ Module = 'GroupPolicy'; Obligatoire = $true
        Client = 'Rsat.GroupPolicy.Management.Tools~~~~0.0.1.0'; Serveur = @('GPMC')
        Usage = 'Création et modification des GPO de durcissement' },
    [pscustomobject]@{ Module = 'DnsServer'; Obligatoire = $false
        Client = 'Rsat.Dns.Tools~~~~0.0.1.0'; Serveur = @('RSAT-DNS-Server')
        Usage = 'Sécurisation des zones DNS (règles A-DnsZone*)' },
    [pscustomobject]@{ Module = 'CertificateServices'; Obligatoire = $false
        Client = 'Rsat.CertificateServices.Tools~~~~0.0.1.0'; Serveur = @('RSAT-ADCS-Mgmt')
        Usage = 'Consoles de l''autorité de certification (règles A-Cert*)' }
)
$Outils = @('repadmin.exe', 'dcdiag.exe', 'netdom.exe', 'nltest.exe', 'ksetup.exe')

$Resultats = New-Object System.Collections.Generic.List[object]
function Add-Resultat {
    param([string]$Statut, [string]$Element, [string]$Detail)
    $Resultats.Add([pscustomobject]@{ Statut = $Statut; Element = $Element; Detail = $Detail })
}

function Test-Administrateur {
    $p = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
    return $p.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Test-ComposantPresent($Composant) {
    if ($Composant.Module -eq 'CertificateServices') {
        return [bool](Test-Path (Join-Path $env:SystemRoot 'System32\certtmpl.msc'))
    }
    return [bool](Get-Module -ListAvailable -Name $Composant.Module)
}

$EstServeur = (Get-CimInstance Win32_OperatingSystem).ProductType -ne 1
$EstAdmin = Test-Administrateur

Write-Host "Vérification des prérequis des scripts de remédiation Active Directory" -ForegroundColor White
Write-Host ("Poste : {0} ({1})  —  Compte : {2}`n" -f $env:COMPUTERNAME, $(if ($EstServeur) { 'Windows Server' } else { 'Windows client' }), [Security.Principal.WindowsIdentity]::GetCurrent().Name)

# --- 1. Installation des composants manquants (optionnel) -----------------
if ($Installer) {
    if (-not $EstAdmin) {
        Write-Host "[X] -Installer nécessite un PowerShell lancé en administrateur." -ForegroundColor Red
        exit 1
    }
    foreach ($c in $Composants) {
        if (Test-ComposantPresent $c) { continue }
        Write-Host "Installation de $($c.Module)…" -ForegroundColor Cyan
        try {
            if ($EstServeur) {
                Install-WindowsFeature -Name $c.Serveur -ErrorAction Stop | Out-Null
            } else {
                Add-WindowsCapability -Online -Name $c.Client -ErrorAction Stop | Out-Null
            }
            Write-Host "    [OK] $($c.Module) installé." -ForegroundColor Green
        } catch {
            Write-Host "    [X] Échec : $($_.Exception.Message)" -ForegroundColor Red
            Write-Host "        Voir docs\guides\installation.md, section Dépannage (erreur 0x800f0954 avec WSUS)." -ForegroundColor Yellow
        }
    }
    Write-Host ""
}

# --- 2. Système et PowerShell ---------------------------------------------
$v = $PSVersionTable.PSVersion
if ($v.Major -gt 5 -or ($v.Major -eq 5 -and $v.Minor -ge 1)) {
    Add-Resultat -Statut 'OK' -Element 'PowerShell' -Detail "Version $v"
} else {
    Add-Resultat -Statut 'MANQUANT' -Element 'PowerShell' -Detail "Version $v : Windows PowerShell 5.1 minimum (Windows Management Framework 5.1)."
}

# On ignore la portée « Process » : elle vaut souvent Bypass parce que ce script a été lancé
# avec -ExecutionPolicy Bypass, ce qui ne dit rien du réglage permanent du poste.
# Valeur par défaut de Windows si rien n'est défini : RemoteSigned sur serveur, Restricted sur poste client.
$politique = $(if ($EstServeur) { 'RemoteSigned' } else { 'Restricted' })
foreach ($portee in @('MachinePolicy', 'UserPolicy', 'CurrentUser', 'LocalMachine')) {
    $valeur = Get-ExecutionPolicy -Scope $portee
    if ($valeur -ne 'Undefined') { $politique = "$valeur"; break }
}
if ($politique -in @('Restricted', 'AllSigned', 'Undefined')) {
    Add-Resultat -Statut 'ATTENTION' -Element 'Politique d''exécution' -Detail "« $politique » bloquera les scripts de remédiation : Set-ExecutionPolicy -Scope CurrentUser RemoteSigned"
} else {
    Add-Resultat -Statut 'OK' -Element 'Politique d''exécution' -Detail "$politique (penser à Unblock-File sur les scripts téléchargés)"
}

if ($EstAdmin) {
    Add-Resultat -Statut 'OK' -Element 'Session administrateur' -Detail 'Oui (nécessaire pour les actions locales et -Installer)'
} else {
    Add-Resultat -Statut 'ATTENTION' -Element 'Session administrateur' -Detail 'Non : lancer PowerShell en administrateur pour exécuter les scripts de remédiation'
}

# --- 3. Modules RSAT et outils --------------------------------------------
foreach ($c in $Composants) {
    if (Test-ComposantPresent $c) {
        Add-Resultat -Statut 'OK' -Element "Module $($c.Module)" -Detail $c.Usage
    } else {
        $statut = $(if ($c.Obligatoire) { 'MANQUANT' } else { 'ATTENTION' })
        $commande = $(if ($EstServeur) { "Install-WindowsFeature $($c.Serveur -join ', ')" } else { "Add-WindowsCapability -Online -Name $($c.Client)" })
        Add-Resultat -Statut $statut -Element "Module $($c.Module)" -Detail "Absent. $($c.Usage). Installer : $commande (ou relancer ce script avec -Installer)"
    }
}

if (Get-Module -ListAvailable -Name LAPS) {
    Add-Resultat -Statut 'OK' -Element 'Module LAPS (Windows LAPS)' -Detail 'Déploiement et lecture des mots de passe administrateur local'
} else {
    Add-Resultat -Statut 'ATTENTION' -Element 'Module LAPS (Windows LAPS)' -Detail 'Absent : appliquer les mises à jour Windows (avril 2023 ou plus récentes). Utile pour A-LAPS-Not-Installed.'
}

$manquants = @($Outils | Where-Object { -not (Get-Command $_ -ErrorAction SilentlyContinue) })
if ($manquants.Count -eq 0) {
    Add-Resultat -Statut 'OK' -Element 'Outils en ligne de commande' -Detail ($Outils -join ', ')
} else {
    Add-Resultat -Statut 'ATTENTION' -Element 'Outils en ligne de commande' -Detail "Absents : $($manquants -join ', ') (fournis avec les outils RSAT AD DS)"
}

# --- 4. Domaine et contrôleurs de domaine ---------------------------------
$domaine = $null
$cs = Get-CimInstance Win32_ComputerSystem
if (-not $cs.PartOfDomain) {
    Add-Resultat -Statut 'MANQUANT' -Element 'Poste joint au domaine' -Detail 'Ce poste n''est pas membre d''un domaine Active Directory.'
} else {
    Add-Resultat -Statut 'OK' -Element 'Poste joint au domaine' -Detail $cs.Domain
    if (Get-Module -ListAvailable -Name ActiveDirectory) {
        try {
            Import-Module ActiveDirectory -ErrorAction Stop -WarningAction SilentlyContinue
            $domaine = Get-ADDomain -ErrorAction Stop
            $dc = Get-ADDomainController -Discover -ErrorAction Stop
            Add-Resultat -Statut 'OK' -Element 'Accès à Active Directory' -Detail "Domaine $($domaine.DNSRoot), DC joint : $($dc.HostName)"
        } catch {
            Add-Resultat -Statut 'MANQUANT' -Element 'Accès à Active Directory' -Detail "Impossible d'interroger l'annuaire : $($_.Exception.Message)"
        }
    }
}

# --- 5. Droits du compte -----------------------------------------------------
$groupes = @([Security.Principal.WindowsIdentity]::GetCurrent().Groups | ForEach-Object { $_.Value })
$estDA = [bool]($groupes | Where-Object { $_ -match '-512$' })
$estEA = [bool]($groupes | Where-Object { $_ -match '-519$' })
if ($estDA) {
    Add-Resultat -Statut 'OK' -Element 'Droits « Admins du domaine »' -Detail 'Suffisants pour la plupart des scripts'
} else {
    Add-Resultat -Statut 'ATTENTION' -Element 'Droits « Admins du domaine »' -Detail 'Non : seuls les scripts de diagnostic (lecture) fonctionneront. Utiliser un compte d''administration dédié.'
}
if ($estEA) {
    Add-Resultat -Statut 'OK' -Element 'Droits « Administrateurs de l''entreprise »' -Detail 'Suffisants pour les réglages de forêt (dSHeuristics, PKI, approbations)'
} else {
    Add-Resultat -Statut 'ATTENTION' -Element 'Droits « Administrateurs de l''entreprise »' -Detail 'Non : requis seulement pour les familles foret, dsheuristics, pki et trust'
}

# --- 6. Accès WinRM aux contrôleurs de domaine ------------------------------
if ($SansTestDC) {
    Add-Resultat -Statut 'INFO' -Element 'WinRM vers les DC' -Detail 'Test ignoré (-SansTestDC)'
} elseif ($domaine) {
    $dcs = @(Get-ADDomainController -Filter * -ErrorAction SilentlyContinue | Select-Object -First 10 -ExpandProperty HostName)
    $injoignables = @()
    foreach ($nom in $dcs) {
        try { Test-WSMan -ComputerName $nom -ErrorAction Stop | Out-Null } catch { $injoignables += $nom }
    }
    if ($dcs.Count -eq 0) {
        Add-Resultat -Statut 'ATTENTION' -Element 'WinRM vers les DC' -Detail 'Aucun contrôleur de domaine listé.'
    } elseif ($injoignables.Count -eq 0) {
        Add-Resultat -Statut 'OK' -Element 'WinRM vers les DC' -Detail "$($dcs.Count) contrôleur(s) joignable(s) en PowerShell à distance"
    } else {
        Add-Resultat -Statut 'ATTENTION' -Element 'WinRM vers les DC' -Detail "Injoignables : $($injoignables -join ', '). Vérifier le pare-feu (TCP 5985) et Enable-PSRemoting sur ces DC."
    }
}

# --- 7. Dossier des journaux --------------------------------------------------
try {
    if (-not (Test-Path $CheminJournaux)) { New-Item -ItemType Directory -Path $CheminJournaux -ErrorAction Stop | Out-Null }
    $test = Join-Path $CheminJournaux ('.test_ecriture_{0}.tmp' -f [guid]::NewGuid())
    Set-Content -Path $test -Value 'test' -ErrorAction Stop
    Remove-Item $test -ErrorAction SilentlyContinue
    Add-Resultat -Statut 'OK' -Element 'Dossier des journaux' -Detail "$CheminJournaux accessible en écriture"
} catch {
    Add-Resultat -Statut 'MANQUANT' -Element 'Dossier des journaux' -Detail "Écriture impossible dans $CheminJournaux : $($_.Exception.Message)"
}

# --- Synthèse -----------------------------------------------------------------
$couleurs = @{ OK = 'Green'; ATTENTION = 'Yellow'; MANQUANT = 'Red'; INFO = 'Gray' }
foreach ($r in $Resultats) {
    Write-Host ("[{0,-9}] " -f $r.Statut) -ForegroundColor $couleurs[$r.Statut] -NoNewline
    Write-Host ("{0,-44} {1}" -f $r.Element, $r.Detail)
}

$bloquants = @($Resultats | Where-Object { $_.Statut -eq 'MANQUANT' })
$alertes = @($Resultats | Where-Object { $_.Statut -eq 'ATTENTION' })
Write-Host ""
if ($bloquants.Count -eq 0) {
    Write-Host "Poste prêt pour les scripts de remédiation ($($alertes.Count) point(s) d'attention)." -ForegroundColor Green
    exit 0
}
Write-Host "$($bloquants.Count) prérequis bloquant(s) à corriger avant d'exécuter les scripts." -ForegroundColor Red
exit 2
