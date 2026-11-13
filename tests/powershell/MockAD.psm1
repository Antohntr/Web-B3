<#
    Faux Active Directory en mémoire, pour tester les scripts générés SANS domaine.

    Ce module remplace les commandes des modules ActiveDirectory, GroupPolicy, DnsServer,
    LAPS, ainsi que l'exécution à distance (Invoke-Command) et les commandes locales
    utilisées sur les serveurs (registre, services…). Il simule un petit domaine
    « lab.adremedy.local » contenant volontairement des faiblesses.

    Limite assumée : il vérifie la LOGIQUE des scripts (détection, simulation, application,
    sauvegarde, restauration), pas le comportement exact d'un vrai contrôleur de domaine.
    La validation finale se fait sur un lab Active Directory.
#>
Set-StrictMode -Version 1.0

$script:SidDomaine = 'S-1-5-21-1111111111-2222222222-3333333333'
$script:DnDomaine = 'DC=lab,DC=adremedy,DC=local'
$script:Dns = 'lab.adremedy.local'
$script:Config = "CN=Configuration,$script:DnDomaine"
$script:Schema = "CN=Schema,$script:Config"

# ------------------------------------------------------------------ état -----
function Initialize-MockAD {
    param([string]$Sysvol)
    $script:Objets = New-Object 'System.Collections.Generic.Dictionary[string,hashtable]' ([StringComparer]::OrdinalIgnoreCase)
    $script:Gpos = New-Object System.Collections.ArrayList
    $script:Acls = @{}
    $script:Machines = @{}
    $script:Zones = New-Object System.Collections.ArrayList
    $script:Operations = New-Object System.Collections.ArrayList
    $script:Sysvol = $Sysvol
    $script:MachineCourante = $null
    $script:RecycleBin = $false

    $vieux = (Get-Date).AddDays(-400).ToFileTimeUtc()
    $recent = (Get-Date).AddDays(-2).ToFileTimeUtc()
    $tresVieux = (Get-Date).AddYears(-4).ToFileTimeUtc()

    Add-MockObjet $script:DnDomaine @('domainDNS') @{ 'ms-DS-MachineAccountQuota' = 10; 'msDS-ExpirePasswordsOnSmartCardOnlyAccounts' = $false; objectSid = $script:SidDomaine }
    foreach ($c in @('CN=Users', 'CN=Computers', 'CN=System', 'CN=Builtin', 'CN=ForeignSecurityPrincipals', 'CN=Policies,CN=System', 'OU=Domain Controllers', 'OU=Utilisateurs', 'OU=Services', 'OU=Serveurs', 'OU=Postes', 'OU=Admins')) {
        $classe = $(if ($c -like 'OU=*') { 'organizationalUnit' } else { 'container' })
        Add-MockObjet "$c,$script:DnDomaine" @($classe) @{}
    }
    Add-MockObjet "CN=AdminSDHolder,CN=System,$script:DnDomaine" @('container') @{}
    Add-MockObjet "CN=MicrosoftDNS,CN=System,$script:DnDomaine" @('container') @{}
    foreach ($c in @($script:Config, "CN=Services,$script:Config", "CN=Windows NT,CN=Services,$script:Config",
                     "CN=Public Key Services,CN=Services,$script:Config", "CN=Certificate Templates,CN=Public Key Services,CN=Services,$script:Config",
                     "CN=Sites,$script:Config", "CN=Default-First-Site-Name,CN=Sites,$script:Config", "CN=Subnets,CN=Sites,$script:Config",
                     $script:Schema, "CN=Optional Features,CN=Directory Service,CN=Windows NT,CN=Services,$script:Config")) {
        Add-MockObjet $c @('container') @{}
    }
    Add-MockObjet "CN=Directory Service,CN=Windows NT,CN=Services,$script:Config" @('nTDSService') @{ dSHeuristics = '0000002'; 'msDS-Other-Settings' = @('MaxQueryDuration=120') }

    # Utilisateurs (uac : 512 normal, +2 désactivé, +65536 mdp n'expire jamais, +4194304 sans préauth…)
    Add-MockUser 'Administrateur' '500' 'CN=Users' 66048 @{ adminCount = 1; lastLogonTimestamp = $recent; pwdLastSet = $tresVieux; mail = 'admin@lab.adremedy.local' }
    Add-MockUser 'Invite' '501' 'CN=Users' 544 @{}
    Add-MockUser 'krbtgt' '502' 'CN=Users' 514 @{ pwdLastSet = $tresVieux }
    Add-MockUser 'jdupont' '1101' 'OU=Utilisateurs' 66048 @{ lastLogonTimestamp = $vieux; pwdLastSet = $vieux }
    Add-MockUser 'test_user' '1102' 'OU=Utilisateurs' (512 + 4194304) @{ lastLogonTimestamp = $vieux }
    Add-MockUser 'svc_sql' '1103' 'OU=Services' 66048 @{ servicePrincipalName = @('MSSQLSvc/SQL01.lab.adremedy.local:1433'); adminCount = 1; lastLogonTimestamp = $recent; 'msDS-SupportedEncryptionTypes' = 4 }
    Add-MockUser 'svc_backup' '1104' 'OU=Services' 66048 @{ adminCount = 1; lastLogonTimestamp = $recent; pwdLastSet = $tresVieux }
    Add-MockUser 'adm_jdupont' '1105' 'OU=Admins' 512 @{ adminCount = 1; lastLogonTimestamp = $recent; pwdLastSet = $recent }
    Add-MockUser 'stagiaire01' '1106' 'OU=Utilisateurs' 512 @{ primaryGroupID = 512; lastLogonTimestamp = $recent }
    Add-MockUser 'svc_legacy' '1107' 'OU=Services' (512 + 2097152 + 32 + 128) @{ lastLogonTimestamp = $recent; unixUserPassword = 'secret'; 'msDS-SupportedEncryptionTypes' = 3 }
    Add-MockUser 'ancien_admin' '1108' 'OU=Admins' (512 + 4194304) @{ adminCount = 1; lastLogonTimestamp = $vieux; pwdLastSet = $vieux; sIDHistory = @("$script:SidDomaine-512") }
    Add-MockUser 'carte_puce' '1109' 'OU=Utilisateurs' (512 + 262144) @{ pwdLastSet = $tresVieux; lastLogonTimestamp = $recent }
    Add-MockUser 'ex_admin' '1110' 'OU=Utilisateurs' 512 @{ adminCount = 1; lastLogonTimestamp = $recent }
    Add-MockUser 'migre_ancien' '1112' 'OU=Utilisateurs' 512 @{ lastLogonTimestamp = $recent; sIDHistory = @('S-1-5-21-1444444444-1555555555-1666666666-1150') }
    Add-MockUser 'migre_inconnu' '1113' 'OU=Utilisateurs' 512 @{ lastLogonTimestamp = $recent; sIDHistory = @('S-1-5-21-1777777777-1888888888-1999999999-2001') }
    Add-MockUser 'compta01' '1114' 'OU=Utilisateurs' 512 @{ lastLogonTimestamp = $recent; scriptPath = '\\fichiers.ancien.local\scripts\logon.cmd' }
    Add-MockUser 'svc_web' '1111' 'OU=Services' (512 + 16777216) @{ lastLogonTimestamp = $recent; 'msDS-AllowedToDelegateTo' = @('cifs/DC02.lab.adremedy.local', 'cifs/DC02') }

    # Ordinateurs (4096 poste/serveur, 532480 contrôleur de domaine, +524288 délégation non contrainte)
    Add-MockComputer 'DC01' '1001' 'OU=Domain Controllers' 532480 'Windows Server 2016 Standard' @{ primaryGroupID = 516; lastLogonTimestamp = $recent; pwdLastSet = $recent; 'msDS-AllowedToActOnBehalfOfOtherIdentity' = [byte[]](1, 0, 4, 128) }
    Add-MockComputer 'DC02' '1002' 'OU=Domain Controllers' 532480 'Windows Server 2012 R2 Standard' @{ primaryGroupID = 516; lastLogonTimestamp = $recent; pwdLastSet = $vieux }
    Add-MockComputer 'APP01' '1003' 'OU=Serveurs' (4096 + 524288) 'Windows Server 2019 Standard' @{ lastLogonTimestamp = $recent; pwdLastSet = $recent; 'msDS-AllowedToDelegateTo' = @('ldap/DC01.lab.adremedy.local', 'http/web01') }
    Add-MockComputer 'PC-OLD' '1004' 'OU=Postes' 4096 'Windows 7 Professionnel' @{ lastLogonTimestamp = $vieux; pwdLastSet = $vieux }
    Add-MockComputer 'PC-XP' '1005' 'OU=Postes' (4096 + 128) 'Windows XP Professional' @{ lastLogonTimestamp = $recent; primaryGroupID = 516 }
    Add-MockComputer 'SRV-CA' '1006' 'OU=Serveurs' 4096 'Windows Server 2022 Standard' @{ lastLogonTimestamp = $recent }
    Add-MockComputer 'PC-W10' '1007' 'OU=Postes' 4096 'Windows 10 Pro' @{ lastLogonTimestamp = $recent; operatingSystemVersion = '10.0 (17763)' }
    Add-MockComputer 'AZUREADSSOACC' '1011' 'CN=Computers' (4096 + 2) '' @{ pwdLastSet = $tresVieux }
    Add-MockComputer 'CLUSTER01' '1012' 'OU=Serveurs' 4096 'Windows Server 2019 Standard' @{ servicePrincipalName = @('MSClusterVirtualServer/CLUSTER01'); pwdLastSet = $vieux; lastLogonTimestamp = $recent }
    Add-MockComputer 'RODC01' '1008' 'OU=Domain Controllers' (4096 + 67108864) 'Windows Server 2019 Standard' @{ primaryGroupID = 521; lastLogonTimestamp = $recent; pwdLastSet = $recent
        'msDS-RevealedList' = @("B:96:0102:CN=adm_jdupont,OU=Admins,$script:DnDomaine"); 'msDS-NeverRevealGroup' = @("CN=Administrators,CN=Builtin,$script:DnDomaine")
        'msDS-KrbTgtLink' = "CN=krbtgt_8888,CN=Users,$script:DnDomaine"
        'msDS-RevealOnDemandGroup' = @("CN=Allowed RODC Password Replication Group,CN=Users,$script:DnDomaine", "CN=Domain Admins,CN=Users,$script:DnDomaine") }

    Add-MockUser 'krbtgt_8888' '1009' 'CN=Users' 514 @{}
    Add-MockUser 'krbtgt_4242' '1010' 'CN=Users' 514 @{ whenCreated = (Get-Date).AddYears(-5) }
    foreach ($c in @('CN=DFSR-LocalSettings', 'CN=Domain System Volume,CN=DFSR-LocalSettings')) { Add-MockObjet "$c,CN=RODC01,OU=Domain Controllers,$script:DnDomaine" @('container') @{} }
    Add-MockObjet "CN=SYSVOL Subscription,CN=Domain System Volume,CN=DFSR-LocalSettings,CN=RODC01,OU=Domain Controllers,$script:DnDomaine" @('msDFSR-Subscription') @{ 'msDFSR-ReadOnly' = $false }

    # Groupes
    $u = "OU=Utilisateurs,$script:DnDomaine"
    Add-MockGroup 'Domain Admins' "$script:SidDomaine-512" 'CN=Users' @("CN=Administrateur,CN=Users,$script:DnDomaine", "CN=svc_sql,OU=Services,$script:DnDomaine", "CN=svc_backup,OU=Services,$script:DnDomaine", "CN=adm_jdupont,OU=Admins,$script:DnDomaine", "CN=ancien_admin,OU=Admins,$script:DnDomaine")
    Add-MockGroup 'Domain Users' "$script:SidDomaine-513" 'CN=Users' @("CN=jdupont,$u")
    Add-MockGroup 'Domain Computers' "$script:SidDomaine-515" 'CN=Users' @()
    Add-MockGroup 'Domain Controllers' "$script:SidDomaine-516" 'CN=Users' @()
    Add-MockGroup 'Schema Admins' "$script:SidDomaine-518" 'CN=Users' @("CN=Administrateur,CN=Users,$script:DnDomaine")
    Add-MockGroup 'Enterprise Admins' "$script:SidDomaine-519" 'CN=Users' @("CN=Administrateur,CN=Users,$script:DnDomaine")
    Add-MockGroup 'Protected Users' "$script:SidDomaine-525" 'CN=Users' @()
    Add-MockGroup 'Allowed RODC Password Replication Group' "$script:SidDomaine-571" 'CN=Users' @("CN=jdupont,$u")
    Add-MockGroup 'Denied RODC Password Replication Group' "$script:SidDomaine-572" 'CN=Users' @("CN=Domain Admins,CN=Users,$script:DnDomaine")
    Add-MockGroup 'DnsAdmins' "$script:SidDomaine-1201" 'CN=Users' @("CN=jdupont,$u")
    Add-MockGroup 'Exchange Windows Permissions' "$script:SidDomaine-1202" 'CN=Users' @()
    Add-MockGroup 'Key Admins' "$script:SidDomaine-526" 'CN=Users' @()
    Add-MockGroup 'Administrators' 'S-1-5-32-544' 'CN=Builtin' @("CN=Domain Admins,CN=Users,$script:DnDomaine")
    Add-MockGroup 'Account Operators' 'S-1-5-32-548' 'CN=Builtin' @("CN=jdupont,$u")
    Add-MockGroup 'Server Operators' 'S-1-5-32-549' 'CN=Builtin' @()
    Add-MockGroup 'Print Operators' 'S-1-5-32-550' 'CN=Builtin' @()
    Add-MockGroup 'Backup Operators' 'S-1-5-32-551' 'CN=Builtin' @()
    foreach ($fsp in @('S-1-1-0', 'S-1-5-11', 'S-1-5-7')) { Add-MockObjet "CN=$fsp,CN=ForeignSecurityPrincipals,$script:DnDomaine" @('foreignSecurityPrincipal') @{ objectSid = $fsp } }
    Add-MockGroup 'Pre-Windows 2000 Compatible Access' 'S-1-5-32-554' 'CN=Builtin' @("CN=S-1-1-0,CN=ForeignSecurityPrincipals,$script:DnDomaine", "CN=S-1-5-11,CN=ForeignSecurityPrincipals,$script:DnDomaine", "CN=S-1-5-7,CN=ForeignSecurityPrincipals,$script:DnDomaine", "CN=jdupont,$u")
    Add-MockGroup 'LAB$$$' "$script:SidDomaine-1203" 'CN=Users' @()

    # Approbations
    Add-MockObjet "CN=ancien.local,CN=System,$script:DnDomaine" @('trustedDomain') @{ trustPartner = 'ancien.local'; trustAttributes = 0; trustDirection = 3; trustType = 2; flatName = 'ANCIEN'; securityIdentifier = [byte[]](@(1, 4, 0, 0, 0, 0, 0, 5) + [BitConverter]::GetBytes([uint32]21) + [BitConverter]::GetBytes([uint32]1444444444) + [BitConverter]::GetBytes([uint32]1555555555) + [BitConverter]::GetBytes([uint32]1666666666)); 'msDS-SupportedEncryptionTypes' = 4; whenChanged = (Get-Date).AddYears(-3) }
    Add-MockObjet "CN=partenaire.local,CN=System,$script:DnDomaine" @('trustedDomain') @{ trustPartner = 'partenaire.local'; trustAttributes = (8 + 64 + 2048); trustDirection = 3; trustType = 2; flatName = 'PARTENAIRE'; whenChanged = (Get-Date) }

    # Modèles de certificats
    $tpl = "CN=Certificate Templates,CN=Public Key Services,CN=Services,$script:Config"
    Add-MockObjet "CN=UserVuln,$tpl" @('pKICertificateTemplate') @{ displayName = 'UserVuln'; 'msPKI-Certificate-Name-Flag' = 1; 'msPKI-Enrollment-Flag' = 524288; pKIExtendedKeyUsage = @('2.5.29.37.0') }
    $script:Acls["AD:\CN=UserVuln,$tpl"] = 'O:DAG:DAD:(OA;;CR;0e10c968-78fb-11d2-90d4-00c04f79dc55;;AU)(A;;WPRPCR;;;DU)(A;;GA;;;DA)'
    Add-MockObjet "CN=AgentInscription,$tpl" @('pKICertificateTemplate') @{ displayName = 'AgentInscription'; 'msPKI-Certificate-Name-Flag' = 0; 'msPKI-Enrollment-Flag' = 0; pKIExtendedKeyUsage = @('1.3.6.1.4.1.311.20.2.1') }
    $script:Acls["AD:\CN=AgentInscription,$tpl"] = 'O:DAG:DAD:(OA;;CR;0e10c968-78fb-11d2-90d4-00c04f79dc55;;DU)(A;;GA;;;DA)'
    Add-MockObjet "CN=WebServer,$tpl" @('pKICertificateTemplate') @{ displayName = 'WebServer'; 'msPKI-Certificate-Name-Flag' = 1; 'msPKI-Enrollment-Flag' = 0; pKIExtendedKeyUsage = @('1.3.6.1.5.5.7.3.1') }
    $script:Acls["AD:\CN=WebServer,$tpl"] = 'O:DAG:DAD:(OA;;CR;0e10c968-78fb-11d2-90d4-00c04f79dc55;;DA)(A;;GA;;;DA)'
    Add-MockObjet "CN=Enrollment Services,CN=Public Key Services,CN=Services,$script:Config" @('container') @{}
    Add-MockObjet "CN=LAB-CA,CN=Enrollment Services,CN=Public Key Services,CN=Services,$script:Config" @('pKIEnrollmentService') @{ dNSHostName = 'SRV-CA.lab.adremedy.local'; certificateTemplates = @('UserVuln', 'AgentInscription', 'WebServer') }

    # ACL de quelques objets sensibles
    $script:Acls["AD:\$script:DnDomaine"] = 'O:BAG:BAD:(A;;RPLC;;;AU)(A;;GA;;;DA)(A;CI;WD;;;' + $script:SidDomaine + '-1202)(A;CI;RPWP;;;' + $script:SidDomaine + '-526)(A;;WP;;;S-1-5-21-9-9-9-1234)'
    $script:Acls["AD:\OU=Utilisateurs,$script:DnDomaine"] = 'O:DAG:DAD:(A;CI;GA;;;AU)(A;;GA;;;DA)(OA;CI;CR;00299570-246d-11d0-a768-00aa006e0529;;' + $script:SidDomaine + '-1101)(A;;WP;;;' + $script:SidDomaine + '-9999)'
    $script:Acls["AD:\CN=AdminSDHolder,CN=System,$script:DnDomaine"] = 'O:DAG:DAD:(A;;GA;;;DA)(A;;WD;;;' + $script:SidDomaine + '-1202)'
    $script:Acls["AD:\CN=MicrosoftDNS,CN=System,$script:DnDomaine"] = 'O:DAG:DAD:(A;CI;GA;;;' + $script:SidDomaine + '-1101)(A;;GA;;;DA)'
    $script:Acls["AD:\CN=DC01,OU=Domain Controllers,$script:DnDomaine"] = 'O:' + $script:SidDomaine + '-1101G:DAD:(A;;GA;;;DA)'
    $script:Acls["AD:\CN=PC-OLD,OU=Postes,$script:DnDomaine"] = 'O:' + $script:SidDomaine + '-1101G:DAD:(A;;GA;;;DA)(A;;CRWP;;;' + $script:SidDomaine + '-1101)'
    $script:Objets["CN=PC-OLD,OU=Postes,$script:DnDomaine"]['mS-DS-CreatorSID'] = "$script:SidDomaine-1101"

    # Sous-réseaux, sites, fonctionnalités
    Add-MockObjet "CN=10.10.0.0/24,CN=Subnets,CN=Sites,$script:Config" @('subnet') @{ siteObject = "CN=Default-First-Site-Name,CN=Sites,$script:Config" }

    # GPO existantes (avec fichiers SYSVOL)
    Add-MockGpo 'Default Domain Policy' '31B2F340-016D-11D2-945F-00C04FB984F9' @{
        'GptTmpl' = "[Unicode]`r`nUnicode=yes`r`n[System Access]`r`nMinimumPasswordLength = 7`r`nClearTextPassword = 1`r`nPasswordComplexity = 1`r`n[Version]`r`nsignature=`"`$CHICAGO`$`"`r`nRevision=1`r`n"
    } -Liens @($script:DnDomaine)
    Add-MockGpo 'Default Domain Controllers Policy' '6AC1786C-016F-11D2-945F-00C04FB984F9' @{
        'GptTmpl' = "[Unicode]`r`nUnicode=yes`r`n[Privilege Rights]`r`nSeInteractiveLogonRight = *S-1-5-32-544,*S-1-1-0`r`nSeDebugPrivilege = *S-1-5-32-544,*S-1-5-11`r`nSeTrustedCredManAccessPrivilege = *S-1-5-21-1111111111-2222222222-3333333333-1101`r`n[Version]`r`nsignature=`"`$CHICAGO`$`"`r`nRevision=1`r`n"
    } -Liens @("OU=Domain Controllers,$script:DnDomaine")
    Add-MockGpo 'Mappage lecteurs' 'AAAAAAAA-1111-2222-3333-144444444444' @{
        'Groups' = '<?xml version="1.0" encoding="utf-8"?><Groups clsid="{3125E937-EB16-4b4c-9934-544FC6D24D26}"><User clsid="{DF5F1855-51E5-4d24-8B1A-D9BDE98BA1D1}" name="admin_local" uid="{1}"><Properties action="U" newName="" fullName="" description="" cpassword="j1Uyj3Vx8TY9LtLZil2uAuZkFQA/4latT76ZwgdHdhw" changeLogon="0" noChange="0" neverExpires="1" acctDisabled="0" userName="admin_local"/></User></Groups>'
        'GptTmpl' = "[Unicode]`r`nUnicode=yes`r`n[Group Membership]`r`n*S-1-5-32-544__Memberof =`r`n*S-1-5-32-544__Members = *S-1-5-21-1111111111-2222222222-3333333333-512,*S-1-1-0`r`n[Version]`r`nsignature=`"`$CHICAGO`$`"`r`nRevision=1`r`n"
    } -Liens @("OU=Postes,$script:DnDomaine")
    Add-MockGpo 'Certificats racine' 'BBBBBBBB-1111-2222-3333-144444444444' @{} -Liens @($script:DnDomaine)
    # Vrai certificat racine faible (SHA-1, RSA 1024 bits) encapsulé comme dans une GPO (propriété 32 = DER).
    $der = [IO.File]::ReadAllBytes((Join-Path $PSScriptRoot 'certificat_racine_sha1_1024.cer'))
    $cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate2 -ArgumentList (, $der)
    $blob = [BitConverter]::GetBytes([uint32]32) + [BitConverter]::GetBytes([uint32]1) + [BitConverter]::GetBytes([uint32]$der.Length) + $der
    Set-MockGpoValeur 'Certificats racine' ("HKLM\SOFTWARE\Policies\Microsoft\SystemCertificates\Root\Certificates\" + $cert.Thumbprint) 'Blob' 'Binary' ([byte[]]$blob)
    Add-MockGpo 'WSUS' 'CCCCCCCC-1111-2222-3333-144444444444' @{} -Liens @($script:DnDomaine)
    Set-MockGpoValeur 'WSUS' 'HKLM\Software\Policies\Microsoft\Windows\WindowsUpdate' 'WUServer' 'String' 'http://wsus.lab.adremedy.local:8530'
    $script:Acls[(Join-Path (Join-Path $script:Sysvol 'scripts') 'logon.bat')] = 'O:BAG:SYD:(A;;FA;;;BA)(A;;0x1301bf;;;AU)'
    $logon = Join-Path $script:Sysvol 'scripts'
    if (-not (Test-Path $logon)) { New-Item -ItemType Directory -Path $logon -Force | Out-Null }
    Set-Content -Path (Join-Path $logon 'logon.bat') -Value '@echo off'

    # Machines distantes (registre, services, événements)
    foreach ($m in @('DC01.lab.adremedy.local', 'DC02.lab.adremedy.local', 'SRV-CA.lab.adremedy.local', 'wsus.lab.adremedy.local', 'DC01', 'DC02', 'SRV-CA')) {
        $script:Machines[$m] = @{
            Registre = @{ 'HKLM:\SYSTEM\CurrentControlSet\Services\NTDS\Parameters' = @{ LDAPServerIntegrity = 1 } }
            Services = @{ Spooler = @{ StartType = 'Automatic'; Status = 'Running' }; WebClient = @{ StartType = 'Manual'; Status = 'Stopped' } }
            Smb = @{ EnableSMB1Protocol = $true; AuditSmb1Access = $false }
            Boot = (Get-Date).AddDays(-200)
            HotFix = @([pscustomobject]@{ HotFixID = 'KB5005573'; InstalledOn = (Get-Date).AddDays(-210) })
            Liaisons = [System.Collections.ArrayList]@('http|*:80:', 'https|*:443:')
            Protection = @{}
        }
    }

    # Zones DNS
    [void]$script:Zones.Add([pscustomobject]@{ ZoneName = $script:Dns; ZoneType = 'Primary'; IsDsIntegrated = $true; DynamicUpdate = 'NonsecureAndSecure'; SecureSecondaries = 'TransferAnyServer'; IsAutoCreated = $false; IsReverseLookupZone = $false })
    [void]$script:Zones.Add([pscustomobject]@{ ZoneName = 'applis.lab.adremedy.local'; ZoneType = 'Primary'; IsDsIntegrated = $true; DynamicUpdate = 'NonsecureAndSecure'; SecureSecondaries = 'NoTransfer'; IsAutoCreated = $false; IsReverseLookupZone = $false })
    Add-MockObjet "DC=lab.adremedy.local,CN=MicrosoftDNS,CN=System,$script:DnDomaine" @('dnsZone') @{}
    $script:Acls["AD:\DC=lab.adremedy.local,CN=MicrosoftDNS,CN=System,$script:DnDomaine"] = 'O:DAG:DAD:(A;;CC;;;AU)(A;;GA;;;DA)'
    [void]$script:Zones.Add([pscustomobject]@{ ZoneName = 'labo.interne'; ZoneType = 'Primary'; IsDsIntegrated = $true; DynamicUpdate = 'Secure'; SecureSecondaries = 'NoTransfer'; IsAutoCreated = $false; IsReverseLookupZone = $false })
}

function Add-MockObjet([string]$DN, [string[]]$Classes, [hashtable]$Attributs) {
    $o = @{ distinguishedName = $DN; objectClass = @($Classes); name = ($DN -split ',')[0] -replace '^(CN|OU|DC)=', ''; objectGUID = [guid]::NewGuid().ToString() }
    if ($Classes -contains 'organizationalUnit') { $o['ProtectedFromAccidentalDeletion'] = $false }
    foreach ($k in $Attributs.Keys) { $o[$k] = $Attributs[$k] }
    $script:Objets[$DN] = $o
}

function Add-MockUser([string]$Nom, [string]$Rid, [string]$Conteneur, [int]$Uac, [hashtable]$Autres) {
    $a = @{ sAMAccountName = $Nom; objectSid = "$script:SidDomaine-$Rid"; userAccountControl = $Uac; primaryGroupID = 513; pwdLastSet = (Get-Date).AddDays(-10).ToFileTimeUtc() }
    foreach ($k in $Autres.Keys) { $a[$k] = $Autres[$k] }
    Add-MockObjet "CN=$Nom,$Conteneur,$script:DnDomaine" @('top', 'person', 'organizationalPerson', 'user') $a
}

function Add-MockComputer([string]$Nom, [string]$Rid, [string]$Conteneur, [int]$Uac, [string]$Os, [hashtable]$Autres) {
    $a = @{ sAMAccountName = "$Nom$"; objectSid = "$script:SidDomaine-$Rid"; userAccountControl = $Uac; primaryGroupID = 515; operatingSystem = $Os; dNSHostName = "$Nom.$script:Dns".ToLower() }
    foreach ($k in $Autres.Keys) { $a[$k] = $Autres[$k] }
    Add-MockObjet "CN=$Nom,$Conteneur,$script:DnDomaine" @('top', 'person', 'organizationalPerson', 'user', 'computer') $a
}

function Add-MockGroup([string]$Nom, [string]$Sid, [string]$Conteneur, [string[]]$Membres) {
    Add-MockObjet "CN=$Nom,$Conteneur,$script:DnDomaine" @('top', 'group') @{ sAMAccountName = $Nom; objectSid = $Sid; member = @($Membres) }
}

function Add-MockGpo([string]$Nom, [string]$Id, [hashtable]$Fichiers, [string[]]$Liens = @()) {
    $gpo = [pscustomobject]@{ Id = [guid]$Id; DisplayName = $Nom; DomainName = $script:Dns; Registre = @{}; Liens = (New-Object System.Collections.ArrayList); Permissions = (New-Object System.Collections.ArrayList); Pref = @{} }
    foreach ($l in $Liens) { [void]$gpo.Liens.Add(@{ Cible = $l; Enforced = $false }) }
    [void]$gpo.Permissions.Add([pscustomobject]@{ Trustee = [pscustomobject]@{ Name = 'Authenticated Users'; SidType = 'WellKnownGroup'; Sid = [pscustomobject]@{ Value = 'S-1-5-11' } }; Permission = 'GpoApply' })
    if ($Nom -eq 'Mappage lecteurs') {
        [void]$gpo.Permissions.Add([pscustomobject]@{ Trustee = [pscustomobject]@{ Name = 'Domain Users'; SidType = 'Group'; Sid = [pscustomobject]@{ Value = "$script:SidDomaine-513" } }; Permission = 'GpoEdit' })
    }
    [void]$script:Gpos.Add($gpo)
    Add-MockObjet "CN={$Id},CN=Policies,CN=System,$script:DnDomaine" @('groupPolicyContainer') @{ displayName = $Nom; versionNumber = 1; gPCMachineExtensionNames = '' }
    if ($script:Sysvol) {
        $racine = Join-Path (Join-Path $script:Sysvol 'Policies') ('{' + $Id.ToUpper() + '}')
        $machine = Join-Path $racine 'Machine'
        New-Item -ItemType Directory -Path (Join-Path $machine 'Microsoft/Windows NT/SecEdit') -Force | Out-Null
        Set-Content -Path (Join-Path $racine 'GPT.INI') -Value "[General]`r`nVersion=1" -Encoding Ascii
        if ($Fichiers.ContainsKey('GptTmpl')) {
            [IO.File]::WriteAllText((Join-Path $machine 'Microsoft/Windows NT/SecEdit/GptTmpl.inf'), $Fichiers['GptTmpl'], [Text.Encoding]::Unicode)
        }
        if ($Fichiers.ContainsKey('Groups')) {
            $d = Join-Path $machine 'Preferences/Groups'
            New-Item -ItemType Directory -Path $d -Force | Out-Null
            [IO.File]::WriteAllText((Join-Path $d 'Groups.xml'), $Fichiers['Groups'], [Text.Encoding]::UTF8)
        }
    }
}

function Set-MockGpoValeur([string]$Nom, [string]$Cle, [string]$ValeurNom, [string]$Type, $Valeur) {
    $g = $script:Gpos | Where-Object { $_.DisplayName -eq $Nom }
    $g.Registre["$Cle|$ValeurNom"] = [pscustomobject]@{ KeyPath = $Cle; ValueName = $ValeurNom; Type = $Type; Value = $Valeur }
}

function Write-MockOperation([string]$Texte) { [void]$script:Operations.Add($Texte) }
function Get-MockOperations { return @($script:Operations) }
function Get-MockObjet([string]$DN) { if ($script:Objets.ContainsKey($DN)) { return $script:Objets[$DN] } return $null }
function Get-MockGpos { return @($script:Gpos) }
function Get-MockAcl([string]$Chemin) { return $script:Acls[$Chemin] }
function Get-MockMachine([string]$Nom) { return $script:Machines[$Nom] }
function Get-MockZones { return @($script:Zones) }
function Get-MockObjetsTous { return @($script:Objets.Values) }
function Get-MockAclsToutes {
    # Une ACL égale à l'ACL par défaut équivaut à une ACL jamais écrite.
    $c = @{}; foreach ($k in $script:Acls.Keys) { if ($script:Acls[$k] -ne 'O:DAG:DAD:(A;;GA;;;DA)(A;;GA;;;SY)') { $c[$k] = $script:Acls[$k] } }; return $c
}
function Get-MockMachinesToutes {
    $c = @{}
    foreach ($k in $script:Machines.Keys) {
        $m = $script:Machines[$k]
        # Les clés de registre vides sont ignorées (Windows les conserve aussi après suppression d'une valeur).
        $registre = @{}
        foreach ($cle in $m.Registre.Keys) { if ($m.Registre[$cle].Count -gt 0) { $registre[$cle] = $m.Registre[$cle] } }
        $c[$k] = @{ Registre = ($registre | ConvertTo-Json -Depth 4 -Compress); Services = (($m.Services.Keys | Sort-Object | ForEach-Object { "$_=$($m.Services[$_].StartType)/$($m.Services[$_].Status)" }) -join ';'); Smb = ($m.Smb | ConvertTo-Json -Compress)
            Web = ((@($m.Liaisons) | Sort-Object) -join ';') + '#' + (($m.Protection.Keys | Sort-Object | ForEach-Object { "$_=" + $m.Protection[$_] }) -join ';') }
    }
    return $c
}

# ------------------------------------------------------- filtres LDAP -----
function ConvertFrom-MockLdapFilter([string]$Filtre) {
    $pos = 0
    return (Read-MockLdapNoeud $Filtre ([ref]$pos))
}

function Read-MockLdapNoeud([string]$F, [ref]$Pos) {
    if ($F[$Pos.Value] -ne '(') { throw "Filtre LDAP invalide près de la position $($Pos.Value) : $F" }
    $Pos.Value++
    $op = $F[$Pos.Value]
    if ($op -eq '&' -or $op -eq '|') {
        $Pos.Value++
        $enfants = @()
        while ($F[$Pos.Value] -eq '(') { $enfants += , (Read-MockLdapNoeud $F $Pos) }
        $Pos.Value++
        return @{ Op = [string]$op; Enfants = $enfants }
    }
    if ($op -eq '!') {
        $Pos.Value++
        $enfant = Read-MockLdapNoeud $F $Pos
        $Pos.Value++
        return @{ Op = '!'; Enfants = @(, $enfant) }
    }
    $fin = $F.IndexOf(')', $Pos.Value)
    $expr = $F.Substring($Pos.Value, $fin - $Pos.Value)
    $Pos.Value = $fin + 1
    if ($expr -match '^([^:=<>~]+):1\.2\.840\.113556\.1\.4\.(803|804|1941):=(.*)$') {
        return @{ Op = 'bit'; Attr = $Matches[1]; Regle = $Matches[2]; Valeur = $Matches[3] }
    }
    if ($expr -match '^([^=<>~]+)(>=|<=|=)(.*)$') { return @{ Op = $Matches[2]; Attr = $Matches[1]; Valeur = $Matches[3] } }
    throw "Expression LDAP non gérée : $expr"
}

function Test-MockLdap($Noeud, [hashtable]$O) {
    switch ($Noeud.Op) {
        '&' { foreach ($e in $Noeud.Enfants) { if (-not (Test-MockLdap $e $O)) { return $false } } return $true }
        '|' { foreach ($e in $Noeud.Enfants) { if (Test-MockLdap $e $O) { return $true } } return $false }
        '!' { return -not (Test-MockLdap $Noeud.Enfants[0] $O) }
    }
    $attr = $Noeud.Attr
    $cle = @($O.Keys | Where-Object { $_ -ieq $attr }) | Select-Object -First 1
    $valeurs = @()
    if ($attr -ieq 'objectCategory') {
        $classes = @($O['objectClass'])
        $cat = [string]$classes[-1]
        if ($classes -contains 'computer') { $cat = 'computer' } elseif ($classes -contains 'user') { $cat = 'person' }
        $valeurs = @($cat)
    } elseif ($cle) { $valeurs = @($O[$cle]) }
    if ($Noeud.Op -eq 'bit') {
        $masque = [int64]$Noeud.Valeur
        foreach ($v in $valeurs) {
            $n = [int64]$v
            if ($Noeud.Regle -eq '803' -and (($n -band $masque) -eq $masque)) { return $true }
            if ($Noeud.Regle -eq '804' -and (($n -band $masque) -ne 0)) { return $true }
        }
        return $false
    }
    if ($Noeud.Op -eq '=' -and $Noeud.Valeur -eq '*') { return ($valeurs.Count -gt 0 -and $null -ne $valeurs[0] -and [string]$valeurs[0] -ne '') }
    foreach ($v in $valeurs) {
        if ($null -eq $v) { continue }
        switch ($Noeud.Op) {
            '>=' { if ([int64]$v -ge [int64]$Noeud.Valeur) { return $true } }
            '<=' { if ([int64]$v -le [int64]$Noeud.Valeur) { return $true } }
            '=' {
                $motif = '^' + ([regex]::Escape($Noeud.Valeur) -replace '\\\*', '.*') + '$'
                if ([string]$v -match $motif) { return $true }
            }
        }
    }
    return $false
}

# --------------------------------------------- objets renvoyés ------------
function ConvertTo-MockSortie([hashtable]$O, [string]$Type = 'objet') {
    $p = [ordered]@{}
    foreach ($k in $O.Keys) {
        $v = $O[$k]
        if ($k -eq 'objectSid') { $v = [pscustomobject]@{ Value = [string]$v } | Add-Member -MemberType ScriptMethod -Name ToString -Value { $this.Value } -Force -PassThru }
        $p[$k] = $v
    }
    $p['DistinguishedName'] = $O['distinguishedName']
    $p['Name'] = $O['name']
    $p['ObjectClass'] = @($O['objectClass'])[-1]
    $p['ObjectGUID'] = $O['objectGUID']
    if ($O.ContainsKey('sAMAccountName')) { $p['SamAccountName'] = $O['sAMAccountName'] }
    if ($O.ContainsKey('objectSid')) { $p['SID'] = $p['objectSid'] }
    if ($O.ContainsKey('userAccountControl')) {
        $uac = [int64]$O['userAccountControl']
        $p['Enabled'] = (($uac -band 2) -eq 0)
        $p['PasswordNeverExpires'] = (($uac -band 65536) -ne 0)
        $p['TrustedForDelegation'] = (($uac -band 524288) -ne 0)
    }
    if ($O.ContainsKey('lastLogonTimestamp')) { $p['LastLogonDate'] = [datetime]::FromFileTimeUtc([int64]$O['lastLogonTimestamp']) }
    if ($O.ContainsKey('pwdLastSet')) { $p['PasswordLastSet'] = [datetime]::FromFileTimeUtc([int64]$O['pwdLastSet']) }
    if ($O.ContainsKey('dNSHostName')) { $p['DNSHostName'] = $O['dNSHostName'] }
    if ($O.ContainsKey('operatingSystem')) { $p['OperatingSystem'] = $O['operatingSystem'] }
    if (@($O['objectClass']) -contains 'organizationalUnit') {
        $p['ProtectedFromAccidentalDeletion'] = [bool]$O['ProtectedFromAccidentalDeletion']
    }
    return [pscustomobject]$p
}

function Find-MockObjet([string]$Identite) {
    if ($script:Objets.ContainsKey($Identite)) { return $script:Objets[$Identite] }
    foreach ($o in $script:Objets.Values) {
        if ([string]$o['objectSid'] -eq $Identite -or [string]$o['sAMAccountName'] -ieq $Identite -or [string]$o['objectGUID'] -eq $Identite -or [string]$o['name'] -ieq $Identite) { return $o }
    }
    throw "Objet introuvable dans le faux AD : $Identite"
}

function Get-MockRecherche {
    param([string]$LDAPFilter, $Filter, [string]$SearchBase, [string]$SearchScope = 'Subtree', [string[]]$Classe)
    $noeud = $null
    if ($LDAPFilter) { $noeud = ConvertFrom-MockLdapFilter $LDAPFilter }
    elseif ($Filter -and [string]$Filter -ne '*') { throw "Le faux AD ne gère que -Filter * (utiliser -LDAPFilter) : $Filter" }
    $resultat = @()
    foreach ($o in @($script:Objets.Values)) {
        $dn = [string]$o['distinguishedName']
        if ($SearchBase) {
            if ($SearchScope -eq 'Base' -and $dn -ine $SearchBase) { continue }
            if ($SearchScope -eq 'OneLevel' -and (($dn -split ',', 2)[1] -ine $SearchBase)) { continue }
            if (-not ($dn -ieq $SearchBase -or $dn.EndsWith(",$SearchBase", [StringComparison]::OrdinalIgnoreCase))) { continue }
        } elseif (-not $dn.EndsWith($script:DnDomaine, [StringComparison]::OrdinalIgnoreCase) -or $dn.EndsWith($script:Config, [StringComparison]::OrdinalIgnoreCase)) {
            continue
        }
        if ($Classe -and -not (@($o['objectClass']) | Where-Object { $Classe -contains $_ })) { continue }
        if ($Classe -contains 'user' -and @($o['objectClass']) -contains 'computer') { continue }
        if ($noeud -and -not (Test-MockLdap $noeud $o)) { continue }
        $resultat += , $o
    }
    return $resultat
}

# ------------------------------------------------- cmdlets Active Directory -----
function Get-ADDomain {
    [CmdletBinding()] param($Identity, $Server)
    [pscustomobject]@{ DNSRoot = $script:Dns; DistinguishedName = $script:DnDomaine; NetBIOSName = 'LAB'; DomainSID = [pscustomobject]@{ Value = $script:SidDomaine }
        DomainControllersContainer = "OU=Domain Controllers,$script:DnDomaine"; PDCEmulator = "DC01.$script:Dns"; DomainMode = 'Windows2012R2Domain'; Forest = $script:Dns
        UsersContainer = "CN=Users,$script:DnDomaine"; ComputersContainer = "CN=Computers,$script:DnDomaine" }
}
function Get-ADForest { [CmdletBinding()] param($Identity, $Server) [pscustomobject]@{ Name = $script:Dns; ForestMode = 'Windows2012R2Forest'; RootDomain = $script:Dns; SchemaMaster = "DC01.$script:Dns"; Domains = @($script:Dns) } }
function Get-ADRootDSE { [CmdletBinding()] param($Server) [pscustomobject]@{ configurationNamingContext = $script:Config; schemaNamingContext = $script:Schema; defaultNamingContext = $script:DnDomaine; rootDomainNamingContext = $script:DnDomaine } }

function Get-ADObject {
    [CmdletBinding()] param($Identity, [string]$LDAPFilter, $Filter, [string]$SearchBase, [string]$SearchScope = 'Subtree', $Properties, $Server, [switch]$IncludeDeletedObjects, $ResultSetSize)
    if ($Identity) { return (ConvertTo-MockSortie (Find-MockObjet ([string]$Identity))) }
    foreach ($o in (Get-MockRecherche -LDAPFilter $LDAPFilter -Filter $Filter -SearchBase $SearchBase -SearchScope $SearchScope)) { ConvertTo-MockSortie $o }
}
function Get-ADUser {
    [CmdletBinding()] param($Identity, [string]$LDAPFilter, $Filter, [string]$SearchBase, $Properties, $Server, [string]$SearchScope = 'Subtree')
    if ($Identity) { return (ConvertTo-MockSortie (Find-MockObjet ([string]$Identity))) }
    foreach ($o in (Get-MockRecherche -LDAPFilter $LDAPFilter -Filter $Filter -SearchBase $SearchBase -SearchScope $SearchScope -Classe @('user'))) { ConvertTo-MockSortie $o }
}
function Get-ADComputer {
    [CmdletBinding()] param($Identity, [string]$LDAPFilter, $Filter, [string]$SearchBase, $Properties, $Server, [string]$SearchScope = 'Subtree')
    if ($Identity) { return (ConvertTo-MockSortie (Find-MockObjet ([string]$Identity))) }
    foreach ($o in (Get-MockRecherche -LDAPFilter $LDAPFilter -Filter $Filter -SearchBase $SearchBase -SearchScope $SearchScope -Classe @('computer'))) { ConvertTo-MockSortie $o }
}
function Get-ADGroup {
    [CmdletBinding()] param($Identity, [string]$LDAPFilter, $Filter, [string]$SearchBase, $Properties, $Server, [string]$SearchScope = 'Subtree')
    if ($Identity) { return (ConvertTo-MockSortie (Find-MockObjet ([string]$Identity))) }
    foreach ($o in (Get-MockRecherche -LDAPFilter $LDAPFilter -Filter $Filter -SearchBase $SearchBase -SearchScope $SearchScope -Classe @('group'))) { ConvertTo-MockSortie $o }
}
function Get-ADOrganizationalUnit {
    [CmdletBinding()] param($Identity, [string]$LDAPFilter, $Filter, [string]$SearchBase, $Properties, $Server)
    foreach ($o in (Get-MockRecherche -LDAPFilter $LDAPFilter -Filter $Filter -SearchBase $SearchBase -Classe @('organizationalUnit'))) { ConvertTo-MockSortie $o }
}
function Get-ADGroupMember {
    [CmdletBinding()] param($Identity, [switch]$Recursive, $Server)
    $vus = @{}
    $pile = New-Object System.Collections.Stack
    $pile.Push((Find-MockObjet ([string]$Identity)))
    $sortie = @()
    while ($pile.Count -gt 0) {
        $g = $pile.Pop()
        foreach ($m in @($g['member'])) {
            if (-not $m -or $vus.ContainsKey($m)) { continue }
            $vus[$m] = $true
            $o = Find-MockObjet $m
            if ($Recursive -and @($o['objectClass']) -contains 'group') { $pile.Push($o); continue }
            $sortie += ConvertTo-MockSortie $o
        }
    }
    return $sortie
}
function Get-ADDomainController {
    [CmdletBinding()] param($Filter, [switch]$Discover, $Identity, $Server, $DomainName)
    $dcs = @()
    foreach ($o in (Get-MockRecherche -LDAPFilter '(userAccountControl:1.2.840.113556.1.4.803:=8192)' -Classe @('computer'))) {
        $dcs += [pscustomobject]@{ Name = $o['name']; HostName = $o['dNSHostName']; ComputerObjectDN = $o['distinguishedName']; IsReadOnly = $false
            OperatingSystem = $o['operatingSystem']; Site = 'Default-First-Site-Name'; IPv4Address = $(if ($o['name'] -eq 'DC01') { '10.10.0.10' } else { '10.20.0.12' }); Domain = $script:Dns }
    }
    if ($Discover) { return $dcs[0] }
    return $dcs
}
function Get-ADTrust {
    [CmdletBinding()] param($Filter, $Identity, $Server, $Properties)
    foreach ($o in (Get-MockRecherche -LDAPFilter '(objectClass=trustedDomain)')) {
        $attr = [int]$o['trustAttributes']
        [pscustomobject]@{ Name = $o['trustPartner']; Target = $o['trustPartner']; DistinguishedName = $o['distinguishedName']; TrustAttributes = $attr
            Direction = 'BiDirectional'; TrustType = 'Uplevel'; ForestTransitive = (($attr -band 8) -ne 0); SIDFilteringQuarantined = (($attr -band 4) -ne 0)
            SIDFilteringForestAware = (($attr -band 64) -ne 0); TGTDelegation = (($attr -band 2048) -ne 0); UplevelOnly = $false; Created = $o['whenChanged']; Modified = $o['whenChanged'] }
    }
}
function Set-ADObject {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, [hashtable]$Replace, [string[]]$Clear, [hashtable]$Add, [hashtable]$Remove, $Server, $ProtectedFromAccidentalDeletion, $Description)
    $o = Find-MockObjet ([string]$Identity)
    if ($Replace) { foreach ($k in $Replace.Keys) { $o[$k] = $Replace[$k] } }
    if ($Clear) { foreach ($k in $Clear) { $o.Remove($k) } }
    if ($Add) { foreach ($k in $Add.Keys) { $o[$k] = @(@($o[$k]) | Where-Object { $null -ne $_ }) + @($Add[$k]) } }
    if ($Remove) { foreach ($k in $Remove.Keys) { $retirer = @($Remove[$k]); $o[$k] = @(@($o[$k]) | Where-Object { $retirer -notcontains $_ }) } }
    if ($null -ne $ProtectedFromAccidentalDeletion) { $o['ProtectedFromAccidentalDeletion'] = [bool]$ProtectedFromAccidentalDeletion }
    if ($Description) { $o['description'] = $Description }
    Write-MockOperation "Set-ADObject $($o['distinguishedName'])"
}
function Set-ADOrganizationalUnit { [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, $ProtectedFromAccidentalDeletion, $Server) Set-ADObject -Identity $Identity -ProtectedFromAccidentalDeletion $ProtectedFromAccidentalDeletion }
function Remove-ADObject { [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, [switch]$Recursive, $Server) $o = Find-MockObjet ([string]$Identity); [void]$script:Objets.Remove($o['distinguishedName']); Write-MockOperation "Remove-ADObject $($o['distinguishedName'])" }
function New-ADObject { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Type, $Path, [hashtable]$OtherAttributes, $Server) Add-MockObjet "CN=$Name,$Path" @($Type) $(if ($OtherAttributes) { $OtherAttributes } else { @{} }); Write-MockOperation "New-ADObject CN=$Name,$Path" }
function New-ADGroup { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $GroupScope, $GroupCategory, $Path, $Description, $Server, [switch]$PassThru) Add-MockGroup $Name "$script:SidDomaine-$(Get-Random -Minimum 5000 -Maximum 9000)" ($Path -replace ",$([regex]::Escape($script:DnDomaine))$", '') @(); Write-MockOperation "New-ADGroup $Name" }
function Get-ADOptionalFeature { [CmdletBinding()] param($Identity, $Filter, $Server) [pscustomobject]@{ Name = 'Recycle Bin Feature'; EnabledScopes = $(if ($script:RecycleBin) { @($script:Config) } else { @() }) } }
function Enable-ADOptionalFeature { [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, $Scope, $Target, $Server) $script:RecycleBin = $true; Write-MockOperation 'Enable-ADOptionalFeature' }
function Get-ADDefaultDomainPasswordPolicy { [CmdletBinding()] param($Server) [pscustomobject]@{ MinPasswordLength = 7; ReversibleEncryptionEnabled = $true; ComplexityEnabled = $true } }
function Get-ADFineGrainedPasswordPolicy { [CmdletBinding()] param($Filter, $Identity, $Server) foreach ($o in (Get-MockRecherche -LDAPFilter '(objectClass=msDS-PasswordSettings)' -SearchBase "CN=System,$script:DnDomaine")) { ConvertTo-MockSortie $o } }
function New-ADFineGrainedPasswordPolicy { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Precedence, $MinPasswordLength, $ComplexityEnabled, $ReversibleEncryptionEnabled, $MaxPasswordAge, $MinPasswordAge, $PasswordHistoryCount, $LockoutThreshold, $Description, $Server)
    Add-MockObjet "CN=$Name,CN=Password Settings Container,CN=System,$script:DnDomaine" @('msDS-PasswordSettings') @{ 'msDS-MinimumPasswordLength' = $MinPasswordLength }; Write-MockOperation "New-ADFineGrainedPasswordPolicy $Name" }
function Add-ADFineGrainedPasswordPolicySubject { [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, $Subjects, $Server) Write-MockOperation "Add-ADFineGrainedPasswordPolicySubject $Identity" }
function Set-ADAccountPassword { [CmdletBinding(SupportsShouldProcess = $true)] param($Identity, [switch]$Reset, $NewPassword, $Server) $o = Find-MockObjet ([string]$Identity); $o['pwdLastSet'] = (Get-Date).ToFileTimeUtc(); Write-MockOperation "Set-ADAccountPassword $($o['distinguishedName'])" }
function Get-ADReplicationFailure { [CmdletBinding()] param($Target, $Scope, $Server) @() }
function Get-ADReplicationPartnerMetadata { [CmdletBinding()] param($Target, $Scope, $Server, $Partition)
    foreach ($dc in @('DC01', 'DC02')) { [pscustomobject]@{ Server = "$dc.$script:Dns"; Partner = 'CN=NTDS Settings,...'; LastReplicationSuccess = (Get-Date).AddMinutes(-15); LastReplicationResult = 0 } } }
function Get-ADReplicationSubnet { [CmdletBinding()] param($Filter, $Identity, $Server) foreach ($o in (Get-MockRecherche -LDAPFilter '(objectClass=subnet)' -SearchBase "CN=Subnets,CN=Sites,$script:Config")) { [pscustomobject]@{ Name = $o['name']; Site = $o['siteObject']; DistinguishedName = $o['distinguishedName'] } } }
function New-ADReplicationSubnet { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Site, $Server) Add-MockObjet "CN=$Name,CN=Subnets,CN=Sites,$script:Config" @('subnet') @{ siteObject = $Site }; Write-MockOperation "New-ADReplicationSubnet $Name" }
function Get-ADReplicationAttributeMetadata { [CmdletBinding()] param($Object, $Server, $Properties) [pscustomobject]@{ AttributeName = 'dSASignature'; LastOriginatingChangeTime = (Get-Date).AddDays(-60); Object = $Object } }
function Get-ADReplicationSite { [CmdletBinding()] param($Filter, $Identity, $Server) [pscustomobject]@{ Name = 'Default-First-Site-Name'; DistinguishedName = "CN=Default-First-Site-Name,CN=Sites,$script:Config" } }

# -------------------------------------------------------------- ACL ----------
function Get-Acl {
    [CmdletBinding()] param([Parameter(Position = 0)]$Path)
    $chemin = [string]$Path
    $sddl = $script:Acls[$chemin]
    if (-not $sddl) {
        # ACL par défaut, SANS l'enregistrer : une lecture ne doit jamais modifier l'état.
        if ($chemin -like 'AD:\*') { $sddl = 'O:DAG:DAD:(A;;GA;;;DA)(A;;GA;;;SY)' }
        else { throw "ACL inconnue dans le faux AD : $chemin" }
    }
    $objet = [pscustomobject]@{ Path = $chemin; Sddl = $sddl }
    $objet | Add-Member -MemberType ScriptMethod -Name SetSecurityDescriptorSddlForm -Value { param($s) $this.Sddl = $s }
    $objet | Add-Member -MemberType ScriptMethod -Name GetSecurityDescriptorSddlForm -Value { param($s) $this.Sddl }
    return $objet
}
function Set-Acl { [CmdletBinding(SupportsShouldProcess = $true)] param($Path, $AclObject) $script:Acls[[string]$Path] = [string]$AclObject.Sddl; Write-MockOperation "Set-Acl $Path" }

# ------------------------------------------------------------ GroupPolicy -----
function Find-MockGpo($Name, $Guid) {
    foreach ($g in $script:Gpos) {
        if ($Name -and $g.DisplayName -eq [string]$Name) { return $g }
        if ($Guid -and ([string]$g.Id).Trim('{}') -ieq ([string]$Guid).Trim('{}')) { return $g }
    }
    return $null
}
function Get-GPO {
    [CmdletBinding()] param([Parameter(Position = 0)]$Name, $Guid, [switch]$All, $Domain, $Server)
    if ($All) { return @($script:Gpos) }
    $g = Find-MockGpo $Name $Guid
    if (-not $g) { Write-Error "GPO introuvable : $Name$Guid"; return }
    return $g
}
function New-GPO {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Domain, $Comment, $Server)
    $id = [guid]::NewGuid().ToString()
    Add-MockGpo $Name $id @{}
    Write-MockOperation "New-GPO $Name"
    return (Find-MockGpo $Name $null)
}
function Remove-GPO {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $Server)
    $g = Find-MockGpo $Name $Guid
    [void]$script:Gpos.Remove($g)
    $id = ([string]$g.Id).Trim('{}')
    [void]$script:Objets.Remove("CN={$id},CN=Policies,CN=System,$script:DnDomaine")
    if ($script:Sysvol) { Remove-Item -Recurse -Force -Path (Join-Path (Join-Path $script:Sysvol 'Policies') ('{' + $id.ToUpper() + '}')) -ErrorAction SilentlyContinue }
    Write-MockOperation "Remove-GPO $($g.DisplayName)"
}
function Set-GPRegistryValue {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $Key, $ValueName, $Type, $Value, $Server)
    $g = Find-MockGpo $Name $Guid
    if (-not $g) { throw "GPO introuvable : $Name$Guid" }
    $g.Registre["$Key|$ValueName"] = [pscustomobject]@{ KeyPath = $Key; ValueName = $ValueName; Type = $Type; Value = $Value }
    Write-MockOperation "Set-GPRegistryValue $($g.DisplayName) $Key\$ValueName=$Value"
}
function Get-GPRegistryValue {
    [CmdletBinding()] param($Name, $Guid, $Domain, $Key, $ValueName, $Server)
    $g = Find-MockGpo $Name $Guid
    if (-not $g) { Write-Error 'GPO introuvable'; return }
    if ($ValueName) {
        $v = $g.Registre["$Key|$ValueName"]
        if (-not $v) { Write-Error "Valeur introuvable : $Key\$ValueName"; return }
        return $v
    }
    $trouve = @($g.Registre.Values | Where-Object { $_.KeyPath -ieq $Key -or $_.KeyPath -like "$Key\*" })
    if ($trouve.Count -eq 0) { Write-Error "Clé introuvable : $Key"; return }
    $sortie = @()
    foreach ($v in $trouve) {
        if ($v.KeyPath -ieq $Key) { $sortie += $v }
        else {
            $sous = $Key + '\' + ($v.KeyPath.Substring($Key.Length + 1) -split '\\')[0]
            if (-not ($sortie | Where-Object { $_.KeyPath -eq $sous -and -not $_.ValueName })) { $sortie += [pscustomobject]@{ KeyPath = $sous; ValueName = $null; Type = $null; Value = $null } }
        }
    }
    return $sortie
}
function Remove-GPRegistryValue {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $Key, $ValueName, $Server)
    $g = Find-MockGpo $Name $Guid
    foreach ($k in @($g.Registre.Keys)) {
        $v = $g.Registre[$k]
        if (($ValueName -and $v.KeyPath -ieq $Key -and $v.ValueName -ieq $ValueName) -or (-not $ValueName -and ($v.KeyPath -ieq $Key -or $v.KeyPath -like "$Key\*"))) { $g.Registre.Remove($k) }
    }
    Write-MockOperation "Remove-GPRegistryValue $($g.DisplayName) $Key\$ValueName"
}
function Set-GPPrefRegistryValue {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $Context, $Action, $Key, $ValueName, $Type, $Value, $Server)
    $g = Find-MockGpo $Name $Guid
    $g.Pref["$Key|$ValueName"] = [pscustomobject]@{ KeyPath = $Key; ValueName = $ValueName; Type = $Type; Value = $Value; Action = $Action }
    Write-MockOperation "Set-GPPrefRegistryValue $($g.DisplayName) $Key"
}
function Get-GPPrefRegistryValue {
    [CmdletBinding()] param($Name, $Guid, $Domain, $Context, $Key, $ValueName, $Server)
    $g = Find-MockGpo $Name $Guid
    $v = $g.Pref["$Key|$ValueName"]
    if (-not $v) { Write-Error 'introuvable'; return }
    return $v
}
function New-NetFirewallRule {
    [CmdletBinding(SupportsShouldProcess = $true)] param($PolicyStore, $DisplayName, $Direction, $Program, $RemoteAddress, $Action, $Profile)
    $nom = ($PolicyStore -split '\\', 2)[1]
    $g = Find-MockGpo $nom $null
    $g.Registre["Pare-feu|$DisplayName"] = [pscustomobject]@{ KeyPath = 'Pare-feu'; ValueName = $DisplayName; Type = 'Regle'; Value = $Program }
    Write-MockOperation "New-NetFirewallRule $DisplayName"
}
function Remove-GPPrefRegistryValue { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $Context, $Key, $ValueName, $Server) $g = Find-MockGpo $Name $Guid; $g.Pref.Remove("$Key|$ValueName"); Write-MockOperation "Remove-GPPrefRegistryValue $Key" }
function New-GPLink {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Target, $Domain, $LinkEnabled, $Enforced, $Order, $Server)
    $g = Find-MockGpo $Name $Guid
    [void]$g.Liens.Add(@{ Cible = [string]$Target; Enforced = ([string]$Enforced -eq 'Yes') })
    Write-MockOperation "New-GPLink $($g.DisplayName) -> $Target"
}
function Remove-GPLink { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Target, $Domain, $Server) $g = Find-MockGpo $Name $Guid; $l = $g.Liens | Where-Object { $_.Cible -eq [string]$Target } | Select-Object -First 1; [void]$g.Liens.Remove($l); Write-MockOperation "Remove-GPLink $($g.DisplayName)" }
function Get-GPInheritance {
    [CmdletBinding()] param($Target, $Domain, $Server)
    $liens = @()
    foreach ($g in $script:Gpos) { foreach ($l in $g.Liens) { if ($l.Cible -ieq [string]$Target) { $liens += [pscustomobject]@{ GpoId = $g.Id; DisplayName = $g.DisplayName; Enforced = $l.Enforced; Enabled = $true } } } }
    [pscustomobject]@{ Path = $Target; GpoLinks = $liens; InheritedGpoLinks = $liens }
}
function Get-GPPermission { [CmdletBinding()] param($Name, $Guid, $Domain, [switch]$All, $TargetName, $TargetType, $Server) $g = Find-MockGpo $Name $Guid; return @($g.Permissions) }
function Set-GPPermission {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Guid, $Domain, $TargetName, $TargetType, $PermissionLevel, [switch]$Replace, $Server)
    $g = Find-MockGpo $Name $Guid
    foreach ($p in @($g.Permissions)) { if ($p.Trustee.Name -eq $TargetName) { $p.Permission = $PermissionLevel } }
    Write-MockOperation "Set-GPPermission $($g.DisplayName) $TargetName=$PermissionLevel"
}

# ------------------------------------------------------------------ DNS ------
function Get-DnsServerZone { [CmdletBinding()] param($Name, $ComputerName) if ($Name) { return ($script:Zones | Where-Object { $_.ZoneName -eq $Name }) } return @($script:Zones) }
function Set-DnsServerPrimaryZone {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $ComputerName, $DynamicUpdate, $SecureSecondaries, [switch]$PassThru)
    $z = $script:Zones | Where-Object { $_.ZoneName -eq $Name }
    if ($DynamicUpdate) { $z.DynamicUpdate = $DynamicUpdate }
    if ($SecureSecondaries) { $z.SecureSecondaries = $SecureSecondaries }
    Write-MockOperation "Set-DnsServerPrimaryZone $Name"
}

# ---------------------------------------------------------------- LAPS -------
function Update-LapsADSchema { [CmdletBinding(SupportsShouldProcess = $true)] param() Add-MockObjet "CN=ms-LAPS-Password,$script:Schema" @('attributeSchema') @{ lDAPDisplayName = 'msLAPS-Password' }; Write-MockOperation 'Update-LapsADSchema' }
function Set-LapsADComputerSelfPermission {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Identity)
    $chemin = "AD:\$Identity"
    $sddl = $(if ($script:Acls[$chemin]) { $script:Acls[$chemin] } else { 'O:DAG:DAD:(A;;GA;;;DA)(A;;GA;;;SY)' })
    $script:Acls[$chemin] = $sddl + '(OA;CIIO;WP;f3531ec6-6330-4f8e-8d39-7a671fbac605;bf967a86-0de6-11d0-a285-00aa003049e2;PS)'
    Write-MockOperation "Set-LapsADComputerSelfPermission $Identity"
}

# ------------------------------------------------- exécution à distance ------
function Invoke-Command {
    [CmdletBinding()] param($ComputerName, [scriptblock]$ScriptBlock, [object[]]$ArgumentList = @(), $Credential)
    $nom = [string]$ComputerName
    if (-not $script:Machines.ContainsKey($nom)) { throw "Machine injoignable (faux AD) : $nom" }
    $precedente = $script:MachineCourante
    $script:MachineCourante = $nom
    try { & $ScriptBlock @ArgumentList } finally { $script:MachineCourante = $precedente }
}
function Get-MockMachineCourante { $m = $script:Machines[$script:MachineCourante]; if (-not $m) { throw 'Commande distante hors Invoke-Command dans le faux AD' } return $m }
function Get-ItemProperty {
    [CmdletBinding()] param([Parameter(Position = 0)]$Path, $Name)
    $m = Get-MockMachineCourante
    $cle = $m.Registre[[string]$Path]
    if (-not $cle -or ($Name -and -not $cle.ContainsKey([string]$Name))) { if ($PSBoundParameters['ErrorAction'] -ne 'SilentlyContinue') { Write-Error "Introuvable : $Path\$Name" }; return }
    return [pscustomobject]$cle
}
function New-ItemProperty {
    [CmdletBinding(SupportsShouldProcess = $true)] param($Path, $Name, $Value, $PropertyType, [switch]$Force)
    $m = Get-MockMachineCourante
    if (-not $m.Registre.ContainsKey([string]$Path)) { $m.Registre[[string]$Path] = @{} }
    $m.Registre[[string]$Path][[string]$Name] = $Value
    Write-MockOperation "Registre $script:MachineCourante $Path\$Name=$Value"
}
function Remove-ItemProperty { [CmdletBinding(SupportsShouldProcess = $true)] param($Path, $Name) $m = Get-MockMachineCourante; if ($m.Registre[[string]$Path]) { $m.Registre[[string]$Path].Remove([string]$Name) } }
function New-Item {
    [CmdletBinding(SupportsShouldProcess = $true)] param([Parameter(Position = 0)]$Path, $ItemType, [switch]$Force, $Value, $Name)
    if ([string]$Path -like 'HKLM:\*') { $m = Get-MockMachineCourante; if (-not $m.Registre.ContainsKey([string]$Path)) { $m.Registre[[string]$Path] = @{} }; return }
    $p = @{ Path = $Path; Force = $Force }
    if ($ItemType) { $p.ItemType = $ItemType }
    if ($Value) { $p.Value = $Value }
    if ($Name) { $p.Name = $Name }
    Microsoft.PowerShell.Management\New-Item @p
}
function Get-Service { [CmdletBinding()] param([Parameter(Position = 0)]$Name) $m = Get-MockMachineCourante; $s = $m.Services[[string]$Name]; if (-not $s) { return } [pscustomobject]@{ Name = $Name; StartType = $s.StartType; Status = $s.Status } }
function Set-Service { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $StartupType, $Status) $m = Get-MockMachineCourante; $m.Services[[string]$Name].StartType = [string]$StartupType; Write-MockOperation "Set-Service $script:MachineCourante $Name $StartupType" }
function Stop-Service { [CmdletBinding(SupportsShouldProcess = $true)] param([Parameter(Position = 0)]$Name, [switch]$Force) $m = Get-MockMachineCourante; $m.Services[[string]$Name].Status = 'Stopped' }
function Start-Service { [CmdletBinding(SupportsShouldProcess = $true)] param([Parameter(Position = 0)]$Name) $m = Get-MockMachineCourante; $m.Services[[string]$Name].Status = 'Running' }
function Get-WinEvent { [CmdletBinding()] param($FilterHashtable, $MaxEvents, $LogName) $null = Get-MockMachineCourante; @([pscustomobject]@{ Id = 2889; TimeCreated = (Get-Date); Message = 'Liaison LDAP non signée (faux AD)' }) }
function Get-SmbServerConfiguration { [CmdletBinding()] param() $m = Get-MockMachineCourante; [pscustomobject]$m.Smb }
function Set-SmbServerConfiguration { [CmdletBinding(SupportsShouldProcess = $true)] param($EnableSMB1Protocol, $AuditSmb1Access, [switch]$Force) $m = Get-MockMachineCourante; if ($null -ne $EnableSMB1Protocol) { $m.Smb.EnableSMB1Protocol = [bool]$EnableSMB1Protocol }; if ($null -ne $AuditSmb1Access) { $m.Smb.AuditSmb1Access = [bool]$AuditSmb1Access }; Write-MockOperation "Set-SmbServerConfiguration $script:MachineCourante" }
function Get-HotFix { [CmdletBinding()] param() $m = Get-MockMachineCourante; return @($m.HotFix) }
function Get-CimInstance { [CmdletBinding()] param($ClassName, $ComputerName) $m = Get-MockMachineCourante; [pscustomobject]@{ LastBootUpTime = $m.Boot; Caption = 'Microsoft Windows Server (faux AD)'; Version = '10.0.14393' } }
function Get-WebBinding { [CmdletBinding()] param($Name, $Protocol) $m = Get-MockMachineCourante; foreach ($l in @($m.Liaisons)) { $p = $l -split '\|'; if (-not $Protocol -or $p[0] -eq $Protocol) { [pscustomobject]@{ protocol = $p[0]; bindingInformation = $p[1] } } } }
function Remove-WebBinding { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Protocol, $Port, $IPAddress, $HostHeader) $m = Get-MockMachineCourante; $m.Liaisons.Remove("$Protocol|$($IPAddress):$($Port):$HostHeader"); Write-MockOperation "Remove-WebBinding $script:MachineCourante $Protocol" }
function New-WebBinding { [CmdletBinding(SupportsShouldProcess = $true)] param($Name, $Protocol, $Port, $IPAddress, $HostHeader) $m = Get-MockMachineCourante; [void]$m.Liaisons.Add("$Protocol|$($IPAddress):$($Port):$HostHeader"); Write-MockOperation "New-WebBinding $script:MachineCourante $Protocol" }
function Get-WebConfigurationProperty { [CmdletBinding()] param($PSPath, $Location, $Filter, $Name) $m = Get-MockMachineCourante; $v = $m.Protection[[string]$Location]; [pscustomobject]@{ Value = $(if ($v) { $v } else { 'None' }) } }
function Set-WebConfigurationProperty { [CmdletBinding(SupportsShouldProcess = $true)] param($PSPath, $Location, $Filter, $Name, $Value) $m = Get-MockMachineCourante; if ([string]$Value -eq 'None') { $m.Protection.Remove([string]$Location) } else { $m.Protection[[string]$Location] = [string]$Value }; Write-MockOperation "Set-WebConfigurationProperty $script:MachineCourante $Location $Value" }

Export-ModuleMember -Function *
