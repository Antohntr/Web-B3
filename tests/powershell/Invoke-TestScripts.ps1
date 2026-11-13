<#
.SYNOPSIS
    Exécute des scripts ADRemedy générés contre le faux Active Directory (MockAD.psm1).

.DESCRIPTION
    Pour chaque script :
      - Simulation : exécution sans -Executer ; aucune modification ne doit avoir lieu ;
      - Restauration (-VerifierRestauration) : exécution avec -Executer, puis -Restaurer
        sur la sauvegarde produite ; l'état du faux AD doit redevenir identique à l'origine.
    Écrit un résultat JSON (un objet par script) dans -Resultat.
#>
param(
    [Parameter(Mandatory = $true)][string]$DossierScripts,
    [Parameter(Mandatory = $true)][string]$DossierTravail,
    [Parameter(Mandatory = $true)][string]$Resultat,
    [string[]]$Regles = @(),
    [switch]$VerifierRestauration
)
$ErrorActionPreference = 'Stop'
$ici = Split-Path -Parent $MyInvocation.MyCommand.Path

# Modules vides portant le nom des vrais modules : les scripts les « importent »,
# les commandes viennent en réalité de MockAD.
$modules = Join-Path $DossierTravail 'modules'
foreach ($m in @('ActiveDirectory', 'GroupPolicy', 'DnsServer', 'LAPS', 'WebAdministration', 'NetSecurity')) {
    $d = Join-Path $modules $m
    New-Item -ItemType Directory -Path $d -Force | Out-Null
    Set-Content -Path (Join-Path $d "$m.psm1") -Value '# module factice pour les tests'
}
$env:PSModulePath = $modules + [IO.Path]::PathSeparator + $env:PSModulePath
# Le faux AD ne fournit pas de jeton Windows : le contrôle des droits est désactivé pendant les tests.
$env:ADREMEDY_SANS_CONTROLE_DROITS = '1'
Import-Module (Join-Path $ici 'MockAD.psm1') -Force -DisableNameChecking

function Get-Etat {
    <# Photographie de l'état du faux AD (hors compteurs de version) pour comparer avant/après. #>
    $objets = @{}
    foreach ($o in (Get-MockObjetsTous)) {
        $copie = @{}
        foreach ($k in ($o.Keys | Sort-Object)) {
            if ($k -eq 'versionNumber') { continue }
            # Un annuaire ne garantit ni l'ordre des valeurs multiples ni la forme « tableau d'un élément ».
            $v = $o[$k]
            if ($v -is [byte[]]) { $copie[$k] = [Convert]::ToBase64String($v) }
            else { $copie[$k] = (@($v) | ForEach-Object { [string]$_ } | Sort-Object) -join '|' }
        }
        $objets[[string]$o['distinguishedName']] = $copie
    }
    $gpos = @{}
    foreach ($g in (Get-MockGpos)) {
        $gpos[$g.DisplayName] = @{ Registre = ($g.Registre.Keys | Sort-Object | ForEach-Object { "$_=" + [string]$g.Registre[$_].Value }) -join ';'
            Liens = ($g.Liens | ForEach-Object { $_.Cible }) -join ';'; Perm = ($g.Permissions | ForEach-Object { "$($_.Trustee.Name)=$($_.Permission)" }) -join ';' }
    }
    $fichiers = @{}
    foreach ($f in (Get-ChildItem -Path $script:Sysvol -Recurse -File | Where-Object { $_.Name -ne 'GPT.INI' })) {
        $fichiers[$f.FullName] = [Convert]::ToBase64String([IO.File]::ReadAllBytes($f.FullName))
    }
    $etat = @{ Objets = $objets; Gpos = $gpos; Acls = (Get-MockAclsToutes); Zones = (Get-MockZones | ConvertTo-Json -Compress)
        Machines = (Get-MockMachinesToutes); Fichiers = $fichiers }
    return ($etat | ConvertTo-Json -Depth 8 -Compress)
}

$scripts = Get-ChildItem -Path $DossierScripts -Filter 'Remediate-*.ps1' | Sort-Object Name
if ($Regles.Count -gt 0) { $scripts = $scripts | Where-Object { $Regles -contains ($_.BaseName -replace '^Remediate-', '') } }
$resultats = @()
foreach ($s in $scripts) {
    $r = [ordered]@{ Script = $s.Name; Simulation = $null; Simulees = 0; Execution = $null; Appliquees = 0; ErreursExecution = 0; EtatModifie = $null; Restauration = $null; EtatIdentique = $null; Erreur = ''; Sortie = '' }
    $journaux = Join-Path $DossierTravail ('logs_' + $s.BaseName)
    $script:Sysvol = Join-Path $DossierTravail ('sysvol_' + $s.BaseName)
    $global:LASTEXITCODE = $null
    try {
        Initialize-MockAD -Sysvol $script:Sysvol
        $avant = Get-Etat
        $global:LASTEXITCODE = $null
        $sortie = & $s.FullName -DossierJournaux $journaux -CheminSysvol $script:Sysvol -Force *>&1 | Out-String
        $r.Simulation = $(if ($null -eq $LASTEXITCODE) { 0 } else { $LASTEXITCODE })
        $r.Sortie = $sortie
        if ($sortie -match 'Simulées : (\d+)') { $r.Simulees = [int]$Matches[1] }
        if ((Get-Etat) -ne $avant) { throw 'La SIMULATION a modifié le faux AD.' }
        if ($VerifierRestauration) {
            $global:LASTEXITCODE = $null
            $sortie2 = & $s.FullName -DossierJournaux $journaux -CheminSysvol $script:Sysvol -Force -Executer *>&1 | Out-String
            $r.Execution = $(if ($null -eq $LASTEXITCODE) { 0 } else { $LASTEXITCODE })
            $r.Sortie += "`n----- EXECUTION -----`n" + $sortie2
            if ($sortie2 -match 'Appliquées : (\d+) · Ignorées : \d+ · Erreurs : (\d+)') { $r.Appliquees = [int]$Matches[1]; $r.ErreursExecution = [int]$Matches[2] }
            $r.EtatModifie = ((Get-Etat) -ne $avant)
            $sauvegarde = Get-ChildItem -Path (Join-Path $journaux '*') -Recurse -Filter '*_sauvegarde.json' | Select-Object -First 1
            if ($sauvegarde) {
                $global:LASTEXITCODE = $null
                $sortie3 = & $s.FullName -DossierJournaux $journaux -CheminSysvol $script:Sysvol -Force -Executer -Restaurer $sauvegarde.FullName *>&1 | Out-String
                $r.Restauration = $(if ($null -eq $LASTEXITCODE) { 0 } else { $LASTEXITCODE })
                $r.Sortie += "`n----- RESTAURATION -----`n" + $sortie3
                $apres = Get-Etat
                $r.EtatIdentique = ($apres -eq $avant)
                if (-not $r.EtatIdentique) {
                    # Conservés pour analyser la différence (comparer les deux fichiers).
                    Set-Content -Path (Join-Path $DossierTravail ($s.BaseName + '_etat_avant.json')) -Value $avant -Encoding UTF8
                    Set-Content -Path (Join-Path $DossierTravail ($s.BaseName + '_etat_apres.json')) -Value $apres -Encoding UTF8
                }
            }
        }
    } catch {
        $r.Erreur = $_.Exception.Message + ' @ ' + $_.InvocationInfo.PositionMessage
    }
    $resultats += [pscustomobject]$r
}
$resultats | ConvertTo-Json -Depth 4 | Set-Content -Path $Resultat -Encoding UTF8
