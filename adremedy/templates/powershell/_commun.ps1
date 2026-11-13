# =============================================================================
#  BLOC COMMUN ADREMEDY — identique dans tous les scripts générés
#  Simulation par défaut, journal CSV, sauvegarde JSON, restauration.
# =============================================================================
Set-StrictMode -Version 1.0
$ErrorActionPreference = 'Stop'

$script:Simulation   = (-not $Executer) -or [bool]$WhatIfPreference
$script:Horodatage   = Get-Date -Format 'yyyyMMdd_HHmmss'
$script:DossierRegle = Join-Path $DossierJournaux $RegleFichier
$script:Journal      = Join-Path $script:DossierRegle ($script:Horodatage + '_journal.csv')
$script:FichierSauvegarde = Join-Path $script:DossierRegle ($script:Horodatage + '_sauvegarde.json')
$script:Elements     = New-Object System.Collections.Generic.List[object]
$script:Compteurs    = @{ Constat = 0; Conforme = 0; Simule = 0; Applique = 0; Ignore = 0; Erreur = 0 }
$script:Domaine      = $null
$script:ParamServeur = @{}
if ($Serveur) { $script:ParamServeur = @{ Server = $Serveur } }

# --- Affichage et journal ------------------------------------------------------

function Write-ADRemedyTitre([string]$Texte) {
    Write-Host ''
    Write-Host "=== $Texte ===" -ForegroundColor Cyan
}

function Write-ADRemedyInfo([string]$Texte) { Write-Host "    $Texte" -ForegroundColor Gray }

function Write-ADRemedyAlerte([string]$Texte) { Write-Host "  [!] $Texte" -ForegroundColor Yellow }

function Write-ADRemedyLog {
    <# Écrit une ligne dans le journal CSV et à l'écran.
       Resultat : Constat (écart trouvé), Conforme (déjà en place), Simulé, Appliqué, Ignoré, Erreur. #>
    param([string]$Cible, [string]$Action, [string]$Resultat, [string]$Message = '')
    $couleurs = @{ 'Constat' = 'White'; 'Conforme' = 'DarkGreen'; 'Simulé' = 'Yellow'; 'Appliqué' = 'Green'; 'Ignoré' = 'DarkGray'; 'Erreur' = 'Red' }
    $cle = @{ 'Constat' = 'Constat'; 'Conforme' = 'Conforme'; 'Simulé' = 'Simule'; 'Appliqué' = 'Applique'; 'Ignoré' = 'Ignore'; 'Erreur' = 'Erreur' }[$Resultat]
    if ($cle) { $script:Compteurs[$cle]++ }
    $ligne = "  [{0,-8}] {1} — {2}" -f $Resultat, $Cible, $Action
    if ($Message) { $ligne += " ($Message)" }
    $couleur = $couleurs[$Resultat]
    if (-not $couleur) { $couleur = 'White' }
    Write-Host $ligne -ForegroundColor $couleur
    $entree = [pscustomobject]@{
        Date      = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
        Regle     = $RegleId
        Mode      = $(if ($script:Simulation) { 'Simulation' } else { 'Execution' })
        Operateur = [Environment]::UserName
        Cible     = $Cible
        Action    = $Action
        Resultat  = $Resultat
        Message   = $Message
    }
    $entree | Export-Csv -Path $script:Journal -Append -NoTypeInformation -Encoding UTF8 -Delimiter ';'
}

# --- Sauvegarde et exécution contrôlée -----------------------------------------

function Add-ADRemedySauvegarde {
    <# Mémorise l'état d'origine d'un élément AVANT sa modification (utilisé par -Restaurer). #>
    param([string]$Type, [string]$Cible, [hashtable]$Donnees)
    $script:Elements.Add([pscustomobject]@{ Type = $Type; Cible = $Cible; Donnees = $Donnees })
}

function Invoke-ADRemedyAction {
    <#
    Point de passage OBLIGATOIRE de toute modification :
      - en simulation : rien n'est modifié, l'action est seulement journalisée ;
      - en exécution : l'état d'origine est sauvegardé, puis l'action est appliquée
        (sauf refus via -Confirm), et le résultat est journalisé.
    #>
    [CmdletBinding(SupportsShouldProcess = $true)]
    [OutputType([bool])]
    param(
        [Parameter(Mandatory = $true)][string]$Cible,
        [Parameter(Mandatory = $true)][string]$Action,
        [Parameter(Mandatory = $true)][scriptblock]$Bloc,
        [string]$TypeSauvegarde,
        [hashtable]$Avant
    )
    if ($script:Simulation) {
        Write-ADRemedyLog -Cible $Cible -Action $Action -Resultat 'Simulé'
        return $false
    }
    if (-not $PSCmdlet.ShouldProcess($Cible, $Action)) {
        Write-ADRemedyLog -Cible $Cible -Action $Action -Resultat 'Ignoré' -Message 'refusé par l''opérateur'
        return $false
    }
    try {
        if ($TypeSauvegarde) { Add-ADRemedySauvegarde -Type $TypeSauvegarde -Cible $Cible -Donnees $Avant }
        & $Bloc
        Write-ADRemedyLog -Cible $Cible -Action $Action -Resultat 'Appliqué'
        return $true
    } catch {
        Write-ADRemedyLog -Cible $Cible -Action $Action -Resultat 'Erreur' -Message $_.Exception.Message
        return $false
    }
}

function Write-ADRemedyConstat([string]$Cible, [string]$Message) {
    Write-ADRemedyLog -Cible $Cible -Action 'Constat' -Resultat 'Constat' -Message $Message
}

function Write-ADRemedyConforme([string]$Cible, [string]$Action) {
    <# Élément déjà dans l'état attendu : rien à modifier. #>
    Write-ADRemedyLog -Cible $Cible -Action $Action -Resultat 'Conforme'
}

function Export-ADRemedyInventaire {
    <# Exporte un inventaire (diagnostic) en CSV dans le dossier de la règle. #>
    param([object[]]$Objets, [string]$Nom)
    if (-not $Objets -or @($Objets).Count -eq 0) { return }
    $chemin = Join-Path $script:DossierRegle ($script:Horodatage + "_$Nom.csv")
    @($Objets) | Export-Csv -Path $chemin -NoTypeInformation -Encoding UTF8 -Delimiter ';'
    Write-ADRemedyInfo "Inventaire exporté : $chemin"
}

# --- Initialisation et prérequis -------------------------------------------------

function Initialize-ADRemedyModule([string[]]$Modules) {
    foreach ($m in $Modules) {
        if (-not (Get-Module -Name $m)) {
            if (-not (Get-Module -ListAvailable -Name $m)) {
                Write-Host "[X] Module PowerShell « $m » introuvable." -ForegroundColor Red
                Write-Host '    Lancez scripts\Test-PrerequisAD.ps1 -Installer (voir docs\guides\installation.md).' -ForegroundColor Yellow
                exit 2
            }
            Import-Module $m -ErrorAction Stop -WarningAction SilentlyContinue -Verbose:$false
        }
    }
}

function Initialize-ADRemedy {
    if (-not (Test-Path $script:DossierRegle)) { New-Item -ItemType Directory -Path $script:DossierRegle -Force | Out-Null }
    Write-Host ''
    Write-Host "ADRemedy — $RegleId : $RegleTitre" -ForegroundColor White
    Write-Host ("Gravité {0} · Impact production {1} · {2}" -f $RegleGravite, $RegleImpact, $RegleModeLibelle) -ForegroundColor Gray
    if ($Restaurer) {
        Write-Host 'MODE RESTAURATION' -ForegroundColor Magenta
    }
    if ($script:Simulation) {
        Write-Host 'MODE SIMULATION : aucune modification ne sera faite. Ajoutez -Executer pour appliquer.' -ForegroundColor Yellow
    } else {
        Write-Host 'MODE EXÉCUTION : les modifications vont être appliquées.' -ForegroundColor Red
    }
    Write-Host "Journal : $script:Journal" -ForegroundColor Gray
    Initialize-ADRemedyModule $ModulesRequis
    if ($ModulesRequis -contains 'ActiveDirectory') {
        $script:Domaine = Get-ADDomain @script:ParamServeur
        $script:DomaineSid = [string]$script:Domaine.DomainSID.Value
        $script:RootDse = Get-ADRootDSE @script:ParamServeur
        $script:ConfigNC = [string]$script:RootDse.configurationNamingContext
        $script:SchemaNC = [string]$script:RootDse.schemaNamingContext
        Write-Host ("Domaine : {0} ({1})" -f $script:Domaine.DNSRoot, $script:Domaine.DistinguishedName) -ForegroundColor Gray
    }
}

function Confirm-ADRemedyExecution {
    <# Corrections assistées ou irréversibles : confirmation explicite avant toute modification. #>
    if ($script:Simulation -or $Force) { return }
    if ($RegleMode -ne 'assiste' -and -not $RegleIrreversible) { return }
    Write-Host ''
    if ($RegleIrreversible) {
        Write-Host '  ATTENTION : cette correction contient des actions IRRÉVERSIBLES (pas de retour arrière possible).' -ForegroundColor Red
    }
    Write-Host '  Correction assistée : relisez la simulation et les précautions avant de continuer.' -ForegroundColor Yellow
    foreach ($p in $ReglePrecautions) { Write-Host "   - $p" -ForegroundColor Yellow }
    $reponse = Read-Host "  Tapez OUI pour appliquer les modifications de la règle $RegleId"
    if ($reponse -cne 'OUI') {
        Write-Host '  Annulé : aucune modification.' -ForegroundColor Yellow
        exit 0
    }
}

function Stop-ADRemedyDroits([string[]]$Lignes) {
    Write-Host ''
    foreach ($l in $Lignes) { Write-Host "  [X] $l" -ForegroundColor Red }
    Write-Host '      Aucune modification n''a été faite.' -ForegroundColor Red
    exit 3
}

function Assert-ADRemedyDroits {
    <#
    Vérifie AVANT toute modification que la session a les droits exigés par la règle
    ($RegleDroits, issu de data/prerequis.yaml : 'domaine' = Admins du domaine, 'foret' =
    Administrateurs de l'entreprise, 'lecture' = diagnostic seul). Les groupes sont reconnus par leur SID (indépendant de la langue).
    En simulation, un simple avertissement est affiché.
    #>
    if ($RegleDroits -eq 'lecture' -or $env:ADREMEDY_SANS_CONTROLE_DROITS -eq '1') { return }
    if (-not $script:Domaine) { return }
    if ([Environment]::OSVersion.Platform -ne 'Win32NT') { return }
    $sidRacine = $script:DomaineSid
    try {
        $foret = Get-ADForest @script:ParamServeur
        if ([string]$foret.RootDomain -ne [string]$script:Domaine.DNSRoot) {
            $sidRacine = [string](Get-ADDomain -Identity $foret.RootDomain -Server $foret.RootDomain).DomainSID.Value
        }
    } catch { Write-Verbose 'domaine racine de la forêt non résolu' }
    if ($RegleDroits -eq 'foret') {
        $requis = @("$sidRacine-519")
        $libelle = 'Administrateurs de l''entreprise (Enterprise Admins)'
    } else {
        $requis = @("$($script:DomaineSid)-512", "$sidRacine-519")
        $libelle = 'Admins du domaine (Domain Admins) ou Administrateurs de l''entreprise'
    }
    $jeton = [Security.Principal.WindowsIdentity]::GetCurrent()
    $actifs = @($jeton.Groups | ForEach-Object { $_.Value })
    if (@($requis | Where-Object { $actifs -contains $_ }).Count -gt 0) { return }

    $estDc = $false
    try { $estDc = ([int](Get-CimInstance -ClassName Win32_ComputerSystem -Verbose:$false).DomainRole -ge 4) } catch { Write-Verbose 'rôle de la machine inconnu' }
    $refuses = @($jeton.Claims | Where-Object { $_.Type -eq [Security.Claims.ClaimTypes]::DenyOnlySid } | ForEach-Object { $_.Value })
    if (@($requis | Where-Object { $refuses -contains $_ }).Count -gt 0) {
        # Groupe présent mais filtré par le contrôle de compte (UAC). Depuis un poste d'administration,
        # LDAP et SYSVOL utilisent le ticket Kerberos complet : pas de blocage. Sur un DC, si.
        if (-not $estDc) { return }
        $message = @("Console PowerShell non élevée : sur un contrôleur de domaine, vos droits de « $libelle » sont désactivés.",
                     'Relancez PowerShell avec « Exécuter en tant qu''administrateur », puis ce script.')
    } else {
        $membre = $false
        foreach ($sid in $requis) {
            try {
                $parametres = @{}
                if ($sid -like "$sidRacine-*" -and $sidRacine -ne $script:DomaineSid) { $parametres = @{ Server = [string]$foret.RootDomain } } else { $parametres = $script:ParamServeur }
                if (@(Get-ADGroupMember -Identity $sid -Recursive @parametres | Where-Object { [string]$_.SID.Value -eq [string]$jeton.User.Value }).Count -gt 0) { $membre = $true }
            } catch { Write-Verbose "membres de $sid illisibles" }
        }
        if ($membre) {
            $message = @("Votre compte a été ajouté à « $libelle » après l'ouverture de votre session Windows : ce droit n'est pas encore actif.",
                         'Fermez la session Windows, rouvrez-la, puis relancez ce script.')
        } else {
            $message = @("Droits insuffisants : la règle $RegleId exige d'être membre de « $libelle ».",
                         "Compte actuel : $($jeton.Name). Lancez le script avec un compte membre de ce groupe.")
        }
    }
    if ($script:Simulation) {
        Write-ADRemedyAlerte 'Droits : en exécution, ce script s''arrêterait avant toute modification.'
        foreach ($l in $message) { Write-ADRemedyAlerte $l }
        return
    }
    Stop-ADRemedyDroits $message
}

function Complete-ADRemedy {
    # La sauvegarde n'a de sens que si au moins une modification a réellement été appliquée.
    if (-not $script:Simulation -and $script:Elements.Count -gt 0 -and $script:Compteurs.Applique -gt 0) {
        $contenu = [pscustomobject]@{
            Regle     = $RegleId
            Date      = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
            Domaine   = $(if ($script:Domaine) { [string]$script:Domaine.DNSRoot } else { '' })
            Operateur = [Environment]::UserName
            Elements  = $script:Elements.ToArray()
        }
        $contenu | ConvertTo-Json -Depth 10 | Set-Content -Path $script:FichierSauvegarde -Encoding UTF8
        Write-Host ''
        Write-Host "Sauvegarde de l'état d'origine : $script:FichierSauvegarde" -ForegroundColor Green
        if ($RegleIrreversible) {
            Write-Host 'Retour arrière : partiel — les actions irréversibles de cette règle ne peuvent pas être annulées.' -ForegroundColor Yellow
        }
        Write-Host "Retour arrière : .\$RegleFichierScript -Restaurer `"$script:FichierSauvegarde`" -Executer" -ForegroundColor Green
    }
    $c = $script:Compteurs
    Write-ADRemedyTitre 'Synthèse'
    Write-Host ("  Constats : {0} · Conformes : {1} · Simulées : {2} · Appliquées : {3} · Ignorées : {4} · Erreurs : {5}" -f $c.Constat, $c.Conforme, $c.Simule, $c.Applique, $c.Ignore, $c.Erreur)
    if ($c.Conforme -gt 0 -and ($c.Constat + $c.Simule + $c.Applique + $c.Ignore + $c.Erreur) -eq 0) {
        Write-Host '  Rien à faire : la correction est déjà en place.' -ForegroundColor Green
    }
    if ($script:Simulation -and $c.Simule -gt 0) {
        Write-Host "  Relancez avec -Executer pour appliquer ces $($c.Simule) modification(s)." -ForegroundColor Yellow
    }
    Write-Host "  Vérification : $RegleVerification" -ForegroundColor Gray
    if ($c.Erreur -gt 0) { exit 1 }
}

# --- Restauration (retour arrière) ---------------------------------------------

function ConvertFrom-ADRemedyValeur($Valeur) {
    <# Reconstitue une valeur sauvegardée avec son type (entier, booléen, binaire, texte).
       Renvoie TOUJOURS un tableau (la virgule empêche PowerShell de le « dérouler »). #>
    if ($null -eq $Valeur) { return $null }
    $type = [string]$Valeur.Type
    $vals = @($Valeur.Valeurs)
    switch ($type) {
        'int'    { return , @($vals | ForEach-Object { [int64]$_ }) }
        'bool'   { return , @($vals | ForEach-Object { [bool]::Parse([string]$_) }) }
        'bytes'  { $liste = New-Object System.Collections.ArrayList; foreach ($v in $vals) { [void]$liste.Add([Convert]::FromBase64String([string]$v)) }; return , $liste.ToArray() }
        default  { return , @($vals | ForEach-Object { [string]$_ }) }
    }
}

function Get-ADRemedyValeurSimple($Liste) {
    <# Une seule valeur => la valeur elle-même ; plusieurs => le tableau. #>
    if ($Liste.Count -eq 1) { return , $Liste[0] }
    return , $Liste
}

function ConvertTo-ADRemedyValeur($Valeur) {
    <# Prépare une valeur d'attribut pour la sauvegarde JSON. $null = attribut absent. #>
    if ($null -eq $Valeur) { return $null }
    $liste = @($Valeur)
    if ($liste.Count -eq 0) { return $null }
    $premier = $liste[0]
    if ($premier -is [byte[]]) { return @{ Type = 'bytes'; Valeurs = @($liste | ForEach-Object { [Convert]::ToBase64String($_) }) } }
    if ($premier -is [byte]) { return @{ Type = 'bytes'; Valeurs = @([Convert]::ToBase64String([byte[]]$liste)) } }
    if ($premier -is [bool]) { return @{ Type = 'bool'; Valeurs = @($liste | ForEach-Object { [string]$_ }) } }
    if ($premier -is [int] -or $premier -is [int64] -or $premier -is [uint32] -or $premier -is [long]) {
        return @{ Type = 'int'; Valeurs = @($liste | ForEach-Object { [string]$_ }) }
    }
    return @{ Type = 'string'; Valeurs = @($liste | ForEach-Object { [string]$_ }) }
}

function Restore-ADRemedyElement($Element) {
    $d = $Element.Donnees
    switch ([string]$Element.Type) {
        'ADAttributs' {
            foreach ($prop in $d.Attributs.PSObject.Properties) {
                $valeur = ConvertFrom-ADRemedyValeur $prop.Value
                if ($null -eq $valeur) {
                    Set-ADObject -Identity $d.DN -Clear $prop.Name @script:ParamServeur
                } else {
                    Set-ADObject -Identity $d.DN -Replace @{ $prop.Name = (Get-ADRemedyValeurSimple $valeur) } @script:ParamServeur
                }
            }
        }
        'MembreGroupe' {
            if ($d.Operation -eq 'Retire') {
                Set-ADObject -Identity $d.Groupe -Add @{ member = $d.Membre } @script:ParamServeur
            } else {
                Set-ADObject -Identity $d.Groupe -Remove @{ member = $d.Membre } @script:ParamServeur
            }
        }
        'ACL' {
            $acl = Get-Acl -Path ('AD:\' + $d.DN)
            $acl.SetSecurityDescriptorSddlForm([string]$d.SDDL)
            Set-Acl -Path ('AD:\' + $d.DN) -AclObject $acl
        }
        'ACLFichier' {
            $acl = Get-Acl -Path $d.Chemin
            $acl.SetSecurityDescriptorSddlForm([string]$d.SDDL)
            Set-Acl -Path $d.Chemin -AclObject $acl
        }
        'ObjetCree'       { Remove-ADObject -Identity $d.DN -Recursive -Confirm:$false @script:ParamServeur }
        'GPOCree'         { Remove-GPO -Guid $d.Id -Domain $d.Domaine -Confirm:$false }
        'GPOLien'         { Remove-GPLink -Guid $d.Id -Target $d.Cible -Domain $d.Domaine -Confirm:$false | Out-Null }
        'GPOValeurRegistre' {
            if ($d.Existait) {
                $valeur = Get-ADRemedyValeurSimple (ConvertFrom-ADRemedyValeur $d.Valeur)
                Set-GPRegistryValue -Guid $d.Id -Domain $d.Domaine -Key $d.Cle -ValueName $d.Nom -Type $d.TypeRegistre -Value $valeur | Out-Null
            } else {
                Remove-GPRegistryValue -Guid $d.Id -Domain $d.Domaine -Key $d.Cle -ValueName $d.Nom | Out-Null
            }
        }
        'GPOPermission'   { Set-GPPermission -Guid $d.Id -Domain $d.Domaine -TargetName $d.Cible -TargetType $d.TypeCible -PermissionLevel $d.Niveau -Replace | Out-Null }
        'FichierSYSVOL' {
            [IO.File]::WriteAllBytes([string]$d.Chemin, [Convert]::FromBase64String([string]$d.ContenuBase64))
            if ($d.GpoId) { Step-ADRemedyGpoVersion -GpoId $d.GpoId }
        }
        'Service' {
            $nom = [string]$d.Nom; $type = [string]$d.TypeDemarrage; $etat = [string]$d.Etat
            Invoke-Command -ComputerName $d.Ordinateur -ScriptBlock {
                param($n, $t, $e)
                Set-Service -Name $n -StartupType $t
                if ($e -eq 'Running') { Start-Service -Name $n }
            } -ArgumentList $nom, $type, $etat
        }
        'RegistreDistant' {
            Invoke-Command -ComputerName $d.Ordinateur -ScriptBlock {
                param($cle, $nom, $existait, $valeur, $type)
                if ($existait) { New-ItemProperty -Path $cle -Name $nom -Value $valeur -PropertyType $type -Force | Out-Null }
                else { Remove-ItemProperty -Path $cle -Name $nom -ErrorAction SilentlyContinue }
            } -ArgumentList $d.Cle, $d.Nom, ([bool]$d.Existait), $d.Valeur, $d.TypeRegistre
        }
        'DnsZone' {
            $p = @{ Name = $d.Zone; ComputerName = $d.Serveur }
            if ($d.DynamicUpdate) { $p.DynamicUpdate = $d.DynamicUpdate }
            if ($d.SecureSecondaries) { $p.SecureSecondaries = $d.SecureSecondaries }
            Set-DnsServerPrimaryZone @p
        }
        'FichierCree' { Remove-Item -Path ([string]$d.Chemin) -Force; if ($d.GpoId) { Step-ADRemedyGpoVersion -GpoId $d.GpoId } }
        'ProtectionSuppression' { Set-ADObject -Identity $d.DN -ProtectedFromAccidentalDeletion ([bool]$d.Valeur) @script:ParamServeur }
        'Irreversible' { throw "Action irréversible, restauration impossible : $($d.Description)" }
        default {
            if (Get-Command Restore-ADRemedyElementFamille -ErrorAction SilentlyContinue) { Restore-ADRemedyElementFamille $Element }
            else { throw "Type de sauvegarde inconnu : $($Element.Type)" }
        }
    }
}

function Invoke-ADRemedyRestauration([string]$Chemin) {
    Write-ADRemedyTitre "Restauration depuis $Chemin"
    if (-not (Test-Path $Chemin)) { throw "Fichier de sauvegarde introuvable : $Chemin" }
    $sauvegarde = Get-Content -Path $Chemin -Raw -Encoding UTF8 | ConvertFrom-Json
    if ([string]$sauvegarde.Regle -ne $RegleId) {
        throw "Cette sauvegarde concerne la règle $($sauvegarde.Regle), pas $RegleId."
    }
    $elements = @($sauvegarde.Elements)
    [array]::Reverse($elements)   # on défait dans l'ordre inverse
    foreach ($e in $elements) {
        $null = Invoke-ADRemedyAction -Cible ([string]$e.Cible) -Action "Restaurer ($($e.Type))" -Bloc { Restore-ADRemedyElement $e }
    }
}

# --- Outils Active Directory ----------------------------------------------------

function Get-ADRemedySidLarge {
    <# Groupes « tout le monde » : un droit accordé à l'un d'eux est accordé à tous les utilisateurs. #>
    return @('S-1-1-0', 'S-1-5-7', 'S-1-5-11', 'S-1-5-32-545', "$script:DomaineSid-513", "$script:DomaineSid-515")
}

function Get-ADRemedySidPrivilegie {
    return @("$script:DomaineSid-512", "$script:DomaineSid-518", "$script:DomaineSid-519", "$script:DomaineSid-516",
             "$script:DomaineSid-498", "$script:DomaineSid-521", "$script:DomaineSid-526", "$script:DomaineSid-527",
             'S-1-5-32-544', 'S-1-5-32-548', 'S-1-5-32-549', 'S-1-5-32-550', 'S-1-5-32-551')
}

function Resolve-ADRemedySid([string]$Alias) {
    <# Traduit les abréviations SDDL (AU, WD, DA…) en SID. #>
    $map = @{
        'WD' = 'S-1-1-0'; 'AN' = 'S-1-5-7'; 'AU' = 'S-1-5-11'; 'BU' = 'S-1-5-32-545'; 'BA' = 'S-1-5-32-544'
        'AO' = 'S-1-5-32-548'; 'SO' = 'S-1-5-32-549'; 'PO' = 'S-1-5-32-550'; 'BO' = 'S-1-5-32-551'; 'RU' = 'S-1-5-32-554'
        'SY' = 'S-1-5-18'; 'PS' = 'S-1-5-10'; 'CO' = 'S-1-3-0'; 'ED' = 'S-1-5-9'; 'ER' = 'S-1-5-32-573'
        'DA' = "$script:DomaineSid-512"; 'DU' = "$script:DomaineSid-513"; 'DG' = "$script:DomaineSid-514"
        'DC' = "$script:DomaineSid-515"; 'DD' = "$script:DomaineSid-516"; 'CA' = "$script:DomaineSid-517"
        'SA' = "$script:DomaineSid-518"; 'EA' = "$script:DomaineSid-519"; 'PA' = "$script:DomaineSid-520"
        'RO' = "$script:DomaineSid-498"; 'CN' = "$script:DomaineSid-522"
    }
    if ($map.ContainsKey($Alias)) { return $map[$Alias] }
    return $Alias
}

function ConvertFrom-ADRemedySddl([string]$Sddl) {
    <# Découpe un SDDL en propriétaire et liste d'ACE (type, flags, droits, objet, objet hérité, SID). #>
    $resultat = [pscustomobject]@{ Proprietaire = ''; Ace = @() }
    if ($Sddl -match '^O:([^:]+?)(G:|D:|S:|$)') { $resultat.Proprietaire = Resolve-ADRemedySid $Matches[1] }
    $liste = @()
    foreach ($m in [regex]::Matches($Sddl, '\(([^;()]*);([^;()]*);([^;()]*);([^;()]*);([^;()]*);([^;()]*)(?:;[^()]*)?\)')) {
        $liste += [pscustomobject]@{
            Texte = $m.Value; Type = $m.Groups[1].Value; Flags = $m.Groups[2].Value; Droits = $m.Groups[3].Value
            Objet = $m.Groups[4].Value; ObjetHerite = $m.Groups[5].Value; Sid = (Resolve-ADRemedySid $m.Groups[6].Value)
            Herite = ($m.Groups[2].Value -match 'ID')
        }
    }
    $resultat.Ace = $liste
    return $resultat
}

function Test-ADRemedyDroitEcriture([string]$Droits) {
    <# Vrai si les droits SDDL permettent de modifier l'objet (écriture, contrôle total, propriétaire…). #>
    if ($Droits -match '^0x([0-9a-fA-F]+)$') {
        $v = [Convert]::ToInt64($Matches[1], 16)
        # GENERIC_ALL, GENERIC_WRITE, WRITE_DAC, WRITE_OWNER, WRITE_PROP, CREATE_CHILD, SELF, CONTROL_ACCESS, DELETE
        return (($v -band (0x10000000 -bor 0x40000000 -bor 0x40000 -bor 0x80000 -bor 0x20 -bor 0x1 -bor 0x8 -bor 0x100 -bor 0x10000)) -ne 0)
    }
    foreach ($code in @('GA', 'GW', 'WD', 'WO', 'WP', 'CC', 'SW', 'CR', 'SD', 'DT')) {
        for ($i = 0; $i -lt $Droits.Length; $i += 2) {
            if ($Droits.Substring($i, [Math]::Min(2, $Droits.Length - $i)) -eq $code) { return $true }
        }
    }
    return $false
}

function Get-ADRemedySddlAd([string]$DN) { return [string](Get-Acl -Path ('AD:\' + $DN)).Sddl }

function Invoke-ADRemedySddlAd {
    <# Remplace le descripteur de sécurité d'un objet AD (avec sauvegarde de l'ancien SDDL). #>
    param([string]$DN, [string]$NouveauSddl, [string]$Action)
    $ancien = Get-ADRemedySddlAd $DN
    if ($ancien -eq $NouveauSddl) { return }
    $null = Invoke-ADRemedyAction -Cible $DN -Action $Action -TypeSauvegarde 'ACL' -Avant @{ DN = $DN; SDDL = $ancien } -Bloc {
        $acl = Get-Acl -Path ('AD:\' + $DN)
        $acl.SetSecurityDescriptorSddlForm($NouveauSddl)
        Set-Acl -Path ('AD:\' + $DN) -AclObject $acl
    }
}

function Get-ADRemedySddlSansAce {
    <# Renvoie le SDDL sans les ACE données (texte exact). #>
    param([string]$Sddl, [object[]]$Ace)
    $resultat = $Sddl
    foreach ($a in $Ace) { $resultat = $resultat.Replace([string]$a.Texte, '') }
    return $resultat
}

function Get-ADRemedyValeurAttribut {
    <# Lit des attributs d'un objet AD sous forme sauvegardable. #>
    param([string]$DN, [string[]]$Attributs)
    $o = Get-ADObject -Identity $DN -Properties $Attributs @script:ParamServeur
    $sauvegarde = @{}
    foreach ($a in $Attributs) { $sauvegarde[$a] = ConvertTo-ADRemedyValeur $o.$a }
    return $sauvegarde
}

function Invoke-ADRemedyAttribut {
    <# Modifie (Remplacer) ou efface (Effacer) des attributs AD, avec sauvegarde des valeurs d'origine. #>
    param([string]$DN, [hashtable]$Remplacer = @{}, [string[]]$Effacer = @(), [string]$Action, [string]$Cible)
    if (-not $Cible) { $Cible = $DN }
    $noms = @($Remplacer.Keys) + @($Effacer)
    $avant = Get-ADRemedyValeurAttribut -DN $DN -Attributs $noms
    $null = Invoke-ADRemedyAction -Cible $Cible -Action $Action -TypeSauvegarde 'ADAttributs' -Avant @{ DN = $DN; Attributs = $avant } -Bloc {
        if ($Remplacer.Count -gt 0) { Set-ADObject -Identity $DN -Replace $Remplacer @script:ParamServeur }
        if ($Effacer.Count -gt 0) { Set-ADObject -Identity $DN -Clear $Effacer @script:ParamServeur }
    }
}

function Invoke-ADRemedyMembre {
    <# Retire ou ajoute un membre d'un groupe (par DN, y compris les principaux de sécurité étrangers). #>
    param([string]$Groupe, [string]$Membre, [ValidateSet('Retire', 'Ajoute')][string]$Operation, [string]$Libelle)
    $verbe = $(if ($Operation -eq 'Retire') { 'Retirer' } else { 'Ajouter' })
    $null = Invoke-ADRemedyAction -Cible $Libelle -Action "$verbe $Membre" -TypeSauvegarde 'MembreGroupe' `
        -Avant @{ Groupe = $Groupe; Membre = $Membre; Operation = $Operation } -Bloc {
        if ($Operation -eq 'Retire') { Set-ADObject -Identity $Groupe -Remove @{ member = $Membre } @script:ParamServeur }
        else { Set-ADObject -Identity $Groupe -Add @{ member = $Membre } @script:ParamServeur }
    }
}

function Get-ADRemedyMembrePrivilegie {
    <# Comptes membres (directs ou imbriqués) des groupes privilégiés. #>
    $resultat = @{}
    foreach ($sid in (Get-ADRemedySidPrivilegie)) {
        $groupe = $null
        try { $groupe = Get-ADGroup -Identity $sid @script:ParamServeur } catch { continue }
        foreach ($m in @(Get-ADGroupMember -Identity $groupe.DistinguishedName -Recursive @script:ParamServeur)) {
            if ($m.objectClass -in @('user', 'computer', 'msDS-GroupManagedServiceAccount')) { $resultat[[string]$m.DistinguishedName] = $m }
        }
    }
    return @($resultat.Values)
}

function Get-ADRemedySidTexte($Sid) {
    <# SID sous forme de texte, que l'objet soit un SecurityIdentifier ou une chaîne. #>
    if ($null -eq $Sid) { return '' }
    if ($Sid.PSObject.Properties['Value']) { return [string]$Sid.Value }
    return [string]$Sid
}

function Get-ADRemedyAgeJour($FileTime) {
    <# Nombre de jours écoulés depuis une date AD (FILETIME). $null si jamais renseignée. #>
    if ($null -eq $FileTime -or [int64]$FileTime -le 0) { return $null }
    return [int]((Get-Date).ToUniversalTime() - [datetime]::FromFileTimeUtc([int64]$FileTime)).TotalDays
}

function Get-ADRemedyFileTime([int]$JoursAvant) {
    return (Get-Date).AddDays(-$JoursAvant).ToFileTimeUtc()
}

function Get-ADRemedyRid([string]$Sid) { return ($Sid -split '-')[-1] }

function Get-ADRemedyControleurDomaine {
    return @(Get-ADDomainController -Filter * @script:ParamServeur)
}

function Get-ADRemedyCibleLien([string]$Cible) {
    <# Emplacement de liaison d'une GPO : Domaine, DC (OU Domain Controllers) ou un DN explicite. #>
    switch ($Cible) {
        'Domaine' { return [string]$script:Domaine.DistinguishedName }
        'DC'      { return [string]$script:Domaine.DomainControllersContainer }
        default   { return $Cible }
    }
}

# --- Outils GPO ---------------------------------------------------------------------

function Get-ADRemedyGpo {
    <# Récupère (ou, en exécution, crée) la GPO dédiée à la règle. #>
    param([string]$Nom)
    $gpo = Get-GPO -Name $Nom -Domain $script:Domaine.DNSRoot -ErrorAction SilentlyContinue
    if ($gpo) { return $gpo }
    $null = Invoke-ADRemedyAction -Cible $Nom -Action 'Créer la GPO de durcissement' -Bloc {
        $nouvelle = New-GPO -Name $Nom -Domain $script:Domaine.DNSRoot -Comment "Créée par ADRemedy pour la règle PingCastle $RegleId"
        Add-ADRemedySauvegarde -Type 'GPOCree' -Cible $Nom -Donnees @{ Id = [string]$nouvelle.Id; Domaine = [string]$script:Domaine.DNSRoot }
    }
    return (Get-GPO -Name $Nom -Domain $script:Domaine.DNSRoot -ErrorAction SilentlyContinue)
}

# Valeurs de registre qui sont des « options de sécurité » (Paramètres de sécurité >
# Stratégies locales > Options de sécurité). La console GPO les enregistre dans le modèle
# de sécurité GptTmpl.inf, et c'est là que PingCastle les lit : les écrire dans
# Registry.pol les appliquerait aux postes sans que l'audit ne les voie.
$script:OptionsSecurite = '^HKLM\\SYSTEM\\CurrentControlSet\\(' + (@(
    'Control\\Lsa\\(RestrictAnonymous|RestrictAnonymousSAM|NoLMHash|LimitBlankPasswordUse|LmCompatibilityLevel|SCENoApplyLegacyAuditPolicy|EveryoneIncludesAnonymous|ForceGuest|CrashOnAuditFail|DisableDomainCreds)',
    'Control\\Lsa\\MSV1_0\\(RestrictSendingNTLMTraffic|RestrictReceivingNTLMTraffic|AuditReceivingNTLMTraffic|NTLMMinClientSec|NTLMMinServerSec)',
    'Services\\Netlogon\\Parameters\\(RefusePasswordChange|DisablePasswordChange|MaximumPasswordAge|RequireSignOrSeal|SealSecureChannel|SignSecureChannel|RequireStrongKey)',
    'Services\\LDAP\\LDAPClientIntegrity',
    'Services\\LanmanServer\\Parameters\\(EnableSecuritySignature|RequireSecuritySignature|RestrictNullSessAccess|EnableForcedLogOff)',
    'Services\\LanmanWorkstation\\Parameters\\(EnableSecuritySignature|RequireSecuritySignature|EnablePlainTextPassword)',
    'Services\\NTDS\\Parameters\\(LDAPServerIntegrity|LdapEnforceChannelBinding)'
) -join '|') + ')$'
$script:ExtensionSecurite = '[{827D319E-6EAC-11D2-A4EA-00C04F79F83A}{803E14A0-B4FB-11D0-A0D0-00A0C90F574B}]'

function Test-ADRemedyOptionSecurite([string]$Cle, [string]$Nom) {
    return ("$Cle\$Nom" -match $script:OptionsSecurite)
}

function Invoke-ADRemedyGpoOptionSecurite {
    <# Définit une option de sécurité dans le modèle de sécurité (GptTmpl.inf, section [Registry Values]) d'une GPO. #>
    param([string]$NomGpo, $Gpo, [string]$Cle, [string]$Nom, [string]$Type, $Valeur)
    $codes = @{ 'String' = 1; 'ExpandString' = 2; 'Binary' = 3; 'DWord' = 4; 'MultiString' = 7 }
    $cleInf = ($Cle -replace '^HKLM\\', 'MACHINE\') + '\' + $Nom
    $texte = [string]$Valeur
    if ($Type -in @('String', 'ExpandString')) { $texte = '"' + $texte + '"' }
    $ligneAttendue = '{0}={1},{2}' -f $cleInf, $codes[$Type], $texte
    $cible = "$NomGpo : $Cle\$Nom"
    $action = "Définir à $Valeur ($Type, option de sécurité)"
    if (-not $Gpo) { Write-ADRemedyLog -Cible $cible -Action $action -Resultat 'Simulé'; return }
    $id = [string]$Gpo.Id
    $chemin = Get-ADRemedyCheminFichierGpo $id 'Machine\Microsoft\Windows NT\SecEdit\GptTmpl.inf'
    if (Test-Path $chemin) {
        $sections = Read-ADRemedyGptTmpl $chemin
        $existantes = @()
        if ($sections.Contains('Registry Values')) {
            $existantes = @($sections['Registry Values'] | Where-Object { ($_ -split '=', 2)[0].Trim() -eq $cleInf })
        }
        if ($existantes.Count -eq 1) {
            $actuelle = ((($existantes[0] -split '=', 2)[1]) -replace '^\d+,', '').Trim('"')
            if ($actuelle -eq [string]$Valeur) {
                Write-ADRemedyConforme -Cible $cible -Action "Déjà à $Valeur (option de sécurité)"
                Add-ADRemedyGpoExtension -GpoId $id -Extension $script:ExtensionSecurite
                return
            }
        }
        $lignes = New-Object System.Collections.ArrayList
        if ($sections.Contains('Registry Values')) {
            foreach ($l in $sections['Registry Values']) { if (($l -split '=', 2)[0].Trim() -ne $cleInf) { [void]$lignes.Add($l) } }
        }
        [void]$lignes.Add($ligneAttendue)
        $sections['Registry Values'] = $lignes
        Invoke-ADRemedyFichierSysvol -Chemin $chemin -NouveauContenu (ConvertTo-ADRemedyOctetsGptTmpl $sections) -GpoId $id -Action $action -Cible $cible
    } else {
        $sections = [ordered]@{
            'Unicode'         = @('Unicode=yes')
            'Registry Values' = @($ligneAttendue)
            'Version'         = @('signature="$CHICAGO$"', 'Revision=1')
        }
        Invoke-ADRemedyNouveauFichierSysvol -Chemin $chemin -Contenu (ConvertTo-ADRemedyOctetsGptTmpl $sections) -GpoId $id -Action $action -Cible $cible
    }
    Add-ADRemedyGpoExtension -GpoId $id -Extension $script:ExtensionSecurite
}

function Invoke-ADRemedyGpoRegistre {
    <# Définit une valeur de registre dans une GPO (avec sauvegarde de la valeur précédente).
       Les options de sécurité sont écrites dans GptTmpl.inf, le reste dans Registry.pol. #>
    param([string]$NomGpo, $Gpo, [string]$Cle, [string]$Nom, [string]$Type, $Valeur)
    if (Test-ADRemedyOptionSecurite $Cle $Nom) {
        Invoke-ADRemedyGpoOptionSecurite -NomGpo $NomGpo -Gpo $Gpo -Cle $Cle -Nom $Nom -Type $Type -Valeur $Valeur
        return
    }
    $actuelle = $null
    if ($Gpo) { $actuelle = Get-GPRegistryValue -Guid $Gpo.Id -Domain $script:Domaine.DNSRoot -Key $Cle -ValueName $Nom -ErrorAction SilentlyContinue }
    if ($actuelle -and ([string]$actuelle.Value -eq [string]$Valeur)) {
        Write-ADRemedyLog -Cible "$NomGpo : $Cle\$Nom" -Action "Déjà à $Valeur" -Resultat 'Conforme'
        return
    }
    $avant = @{ Cle = $Cle; Nom = $Nom; TypeRegistre = $Type; Existait = [bool]$actuelle; Domaine = [string]$script:Domaine.DNSRoot
                Id = $(if ($Gpo) { [string]$Gpo.Id } else { '' }); Valeur = $(if ($actuelle) { ConvertTo-ADRemedyValeur $actuelle.Value } else { $null }) }
    $null = Invoke-ADRemedyAction -Cible "$NomGpo : $Cle\$Nom" -Action "Définir à $Valeur ($Type)" -TypeSauvegarde 'GPOValeurRegistre' -Avant $avant -Bloc {
        Set-GPRegistryValue -Name $NomGpo -Domain $script:Domaine.DNSRoot -Key $Cle -ValueName $Nom -Type $Type -Value $Valeur | Out-Null
    }
}

function Invoke-ADRemedyGpoLien {
    <# Lie la GPO à l'emplacement voulu, en mode « appliqué » pour primer sur une GPO mal configurée. #>
    param([string]$NomGpo, $Gpo, [string]$Cible, [switch]$Appliquee)
    $dn = Get-ADRemedyCibleLien $Cible
    if ($Gpo) {
        $liens = @((Get-GPInheritance -Target $dn -Domain $script:Domaine.DNSRoot).GpoLinks | Where-Object { [string]$_.GpoId -eq [string]$Gpo.Id })
        if ($liens.Count -gt 0) { Write-ADRemedyLog -Cible $NomGpo -Action "Déjà liée à $dn" -Resultat 'Conforme'; return }
    }
    $enforced = $(if ($Appliquee) { 'Yes' } else { 'No' })
    $null = Invoke-ADRemedyAction -Cible $NomGpo -Action "Lier à $dn (appliquée : $enforced)" -Bloc {
        $g = Get-GPO -Name $NomGpo -Domain $script:Domaine.DNSRoot
        New-GPLink -Guid $g.Id -Target $dn -Domain $script:Domaine.DNSRoot -LinkEnabled Yes -Enforced $enforced | Out-Null
        Add-ADRemedySauvegarde -Type 'GPOLien' -Cible $NomGpo -Donnees @{ Id = [string]$g.Id; Cible = $dn; Domaine = [string]$script:Domaine.DNSRoot }
    }
}

function Get-ADRemedyCheminSysvol {
    if ($CheminSysvol) { return $CheminSysvol }
    $racine = [string]$script:Domaine.DNSRoot
    return "\\$racine\SYSVOL\$racine"
}

function Get-ADRemedyCheminGpo([string]$GpoId) {
    $id = $GpoId.Trim('{}')
    return (Join-Path (Join-Path (Get-ADRemedyCheminSysvol) 'Policies') ('{' + $id.ToUpper() + '}'))
}

function Step-ADRemedyGpoVersion {
    <# Incrémente la version « ordinateur » d'une GPO (AD + GPT.INI) pour que les postes appliquent la modification. #>
    param([string]$GpoId)
    $id = $GpoId.Trim('{}')
    $dn = "CN={$id},CN=Policies,CN=System,$($script:Domaine.DistinguishedName)"
    $objet = Get-ADObject -Identity $dn -Properties versionNumber @script:ParamServeur
    $nouvelle = [int64]$objet.versionNumber + 1
    Set-ADObject -Identity $dn -Replace @{ versionNumber = $nouvelle } @script:ParamServeur
    $ini = Join-Path (Get-ADRemedyCheminGpo $id) 'GPT.INI'
    if (Test-Path $ini) {
        $contenu = Get-Content -Path $ini -Encoding Ascii
        $contenu = $contenu -replace '^Version=\d+', "Version=$nouvelle"
        Set-Content -Path $ini -Value $contenu -Encoding Ascii
    }
}

function Read-ADRemedyGptTmpl([string]$Chemin) {
    <# Lit un modèle de sécurité GptTmpl.inf (UTF-16) en sections ordonnées. #>
    $sections = [ordered]@{}
    $courante = $null
    foreach ($ligne in (Get-Content -Path $Chemin -Encoding Unicode)) {
        if ($ligne -match '^\s*\[(.+)\]\s*$') { $courante = $Matches[1]; $sections[$courante] = New-Object System.Collections.ArrayList; continue }
        if ($null -ne $courante -and $ligne.Trim() -ne '') { [void]$sections[$courante].Add($ligne) }
    }
    return $sections
}

function ConvertTo-ADRemedyGptTmpl($Sections) {
    $lignes = @()
    foreach ($s in $Sections.Keys) { $lignes += "[$s]"; $lignes += @($Sections[$s]) }
    return ($lignes -join "`r`n") + "`r`n"
}

function Invoke-ADRemedyFichierSysvol {
    <# Réécrit un fichier de GPO dans SYSVOL (sauvegarde du contenu d'origine + incrément de version). #>
    param([string]$Chemin, [byte[]]$NouveauContenu, [string]$GpoId, [string]$Action, [string]$Cible)
    $ancien = [IO.File]::ReadAllBytes($Chemin)
    $null = Invoke-ADRemedyAction -Cible $Cible -Action $Action -TypeSauvegarde 'FichierSYSVOL' `
        -Avant @{ Chemin = $Chemin; ContenuBase64 = [Convert]::ToBase64String($ancien); GpoId = $GpoId } -Bloc {
        [IO.File]::WriteAllBytes($Chemin, $NouveauContenu)
        if ($GpoId) { Step-ADRemedyGpoVersion -GpoId $GpoId }
    }
}

function Get-ADRemedyGptTmplListe {
    <# Toutes les GPO possédant un modèle de sécurité GptTmpl.inf : @{ Gpo; Chemin; Sections }. #>
    $resultat = @()
    foreach ($g in (Get-ADRemedyGpoListe)) {
        $chemin = Join-Path (Get-ADRemedyCheminGpo ([string]$g.Id)) 'Machine\Microsoft\Windows NT\SecEdit\GptTmpl.inf'
        $chemin = $chemin -replace '\\', [IO.Path]::DirectorySeparatorChar
        if (Test-Path $chemin) { $resultat += [pscustomobject]@{ Gpo = $g; Chemin = $chemin; Sections = (Read-ADRemedyGptTmpl $chemin) } }
    }
    return $resultat
}

function ConvertTo-ADRemedyOctetsGptTmpl($Sections) {
    <# GptTmpl.inf s'enregistre en UTF-16 LE avec BOM. #>
    $texte = ConvertTo-ADRemedyGptTmpl $Sections
    return ([byte[]](0xFF, 0xFE) + [Text.Encoding]::Unicode.GetBytes($texte))
}

function Invoke-ADRemedyNouveauFichierSysvol {
    <# Crée un fichier dans une GPO (sauvegarde = suppression du fichier au retour arrière). #>
    param([string]$Chemin, [byte[]]$Contenu, [string]$GpoId, [string]$Action, [string]$Cible)
    $null = Invoke-ADRemedyAction -Cible $Cible -Action $Action -TypeSauvegarde 'FichierCree' -Avant @{ Chemin = $Chemin; GpoId = $GpoId } -Bloc {
        $dossier = Split-Path -Parent $Chemin
        if (-not (Test-Path $dossier)) { New-Item -ItemType Directory -Path $dossier -Force | Out-Null }
        [IO.File]::WriteAllBytes($Chemin, $Contenu)
        if ($GpoId) { Step-ADRemedyGpoVersion -GpoId $GpoId }
    }
}

function Add-ADRemedyGpoExtension {
    <# Déclare une extension côté client (CSE) dans la GPO, sinon les postes ignorent le fichier. #>
    param([string]$GpoId, [string]$Extension)
    $id = $GpoId.Trim('{}')
    $dn = "CN={$id},CN=Policies,CN=System,$($script:Domaine.DistinguishedName)"
    $actuel = [string](Get-ADObject -Identity $dn -Properties gPCMachineExtensionNames @script:ParamServeur).gPCMachineExtensionNames
    if ($actuel.ToUpper().Contains($Extension.ToUpper())) { return }
    $paires = @([regex]::Matches($actuel, '\[[^\]]+\]') | ForEach-Object { $_.Value }) + @($Extension)
    $nouveau = ($paires | Sort-Object -Unique) -join ''
    Invoke-ADRemedyAttribut -DN $dn -Remplacer @{ gPCMachineExtensionNames = $nouveau } -Action 'Déclarer l''extension de stratégie' -Cible "GPO {$id}"
}

function Get-ADRemedyCheminFichierGpo([string]$GpoId, [string]$Relatif) {
    $chemin = Join-Path (Get-ADRemedyCheminGpo $GpoId) $Relatif
    return ($chemin -replace '[\\/]', [IO.Path]::DirectorySeparatorChar)
}

function Test-ADRemedyPrincipalLarge([string]$Entree) {
    <# Entrée d'un modèle de sécurité (*SID ou nom) désignant « tout le monde ». #>
    $e = $Entree.Trim().TrimStart('*')
    if ((Get-ADRemedySidLarge) -contains $e) { return $true }
    $noms = @('Everyone', 'Tout le monde', 'Authenticated Users', 'Utilisateurs authentifiés', 'Domain Users', 'Utilisateurs du domaine',
              'Domain Computers', 'Ordinateurs du domaine', 'Users', 'Utilisateurs', 'ANONYMOUS LOGON', 'ANONYMOUS', 'Anonymous Logon')
    foreach ($n in $noms) { if ($e -ieq $n -or $e -like "*\$n") { return $true } }
    return $false
}

function Get-ADRemedyGpoListe {
    return @(Get-GPO -All -Domain $script:Domaine.DNSRoot)
}

function Invoke-ADRemedyDistant {
    <# Exécute un bloc sur un ordinateur distant (WinRM) et renvoie le résultat, ou $null en cas d'échec. #>
    param([string]$Ordinateur, [scriptblock]$Bloc, [object[]]$Arguments = @())
    try {
        return Invoke-Command -ComputerName $Ordinateur -ScriptBlock $Bloc -ArgumentList $Arguments -ErrorAction Stop
    } catch {
        Write-ADRemedyLog -Cible $Ordinateur -Action 'Connexion WinRM' -Resultat 'Erreur' -Message $_.Exception.Message
        return $null
    }
}
function ConvertTo-ADRemedyCheminRegistre([string]$Cle) { return ($Cle -replace '^HKLM\\', 'HKLM:\') }

function Invoke-ADRemedyRegistreDistant {
    <# Écrit une valeur de registre sur un ordinateur distant (WinRM), avec sauvegarde de l'ancienne valeur. #>
    param([string]$Ordinateur, [string]$Cle, [string]$Nom, [string]$Type, $Valeur)
    $chemin = ConvertTo-ADRemedyCheminRegistre $Cle
    $lecture = Invoke-ADRemedyDistant -Ordinateur $Ordinateur -Bloc {
        param($c, $n)
        $p = Get-ItemProperty -Path $c -Name $n -ErrorAction SilentlyContinue
        if ($p) { return [pscustomobject]@{ Existe = $true; Valeur = $p.$n } }
        return [pscustomobject]@{ Existe = $false; Valeur = $null }
    } -Arguments @($chemin, $Nom)
    if ($null -eq $lecture) { return }
    if ($lecture.Existe -and [string]$lecture.Valeur -eq [string]$Valeur) {
        Write-ADRemedyLog -Cible "$Ordinateur : $Nom" -Action "Déjà à $Valeur" -Resultat 'Conforme'
        return
    }
    $avant = @{ Ordinateur = $Ordinateur; Cle = $chemin; Nom = $Nom; Existait = [bool]$lecture.Existe; Valeur = $lecture.Valeur; TypeRegistre = $Type }
    $null = Invoke-ADRemedyAction -Cible "$Ordinateur : $Cle\$Nom" -Action "Définir à $Valeur" -TypeSauvegarde 'RegistreDistant' -Avant $avant -Bloc {
        Invoke-Command -ComputerName $Ordinateur -ErrorAction Stop -ScriptBlock {
            param($c, $n, $v, $t)
            if (-not (Test-Path $c)) { New-Item -Path $c -Force | Out-Null }
            New-ItemProperty -Path $c -Name $n -Value $v -PropertyType $t -Force | Out-Null
        } -ArgumentList $chemin, $Nom, $Valeur, $Type
    }
}

function Read-ADRemedyRegistreDc {
    <# Lit une liste de valeurs de registre sur chaque contrôleur de domaine (diagnostic). #>
    param([object[]]$Valeurs)
    foreach ($dc in (Get-ADRemedyControleurDomaine)) {
        $hote = [string]$dc.HostName
        foreach ($v in $Valeurs) {
            $chemin = ConvertTo-ADRemedyCheminRegistre $v.Cle
            $lu = Invoke-ADRemedyDistant -Ordinateur $hote -Bloc {
                param($c, $n)
                $p = Get-ItemProperty -Path $c -Name $n -ErrorAction SilentlyContinue
                if ($p) { return [string]$p.$n }
                return '(non défini)'
            } -Arguments @($chemin, $v.Nom)
            if ($null -ne $lu) { Write-ADRemedyConstat $hote ("{0} = {1} (attendu : {2})" -f $v.Nom, $lu, $v.Valeur) }
        }
    }
}
# =============================== FIN DU BLOC COMMUN ===============================
