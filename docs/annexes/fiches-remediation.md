# Fiches de remédiation PingCastle

187 règles couvertes. Document généré automatiquement depuis `data/remediation/*.yaml` et `data/explications.yaml` par `tools/export_fiches_markdown.py` : ne pas modifier à la main.

La semaine indiquée est celle par défaut ; elle peut avancer si PingCastle attribue beaucoup de points, ou reculer pour respecter une dépendance.

## Objets obsolètes (56 règles)

| Règle | Titre | Gravité | Impact | Mode | Semaine |
|---|---|---|---|---|---|
| [`S-ADRegistration`](#s-adregistration) | Les utilisateurs peuvent ajouter des ordinateurs au domaine | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-ADRegistrationSchema`](#s-adregistrationschema) | Classe du schéma permettant de créer des objets arbitraires | Moyenne | Modéré | Procédure guidée | Semaine 2 |
| [`S-AesNotEnabled`](#s-aesnotenabled) | Comptes de service sans chiffrement Kerberos AES | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`S-C-Inactive`](#s-c-inactive) | Ordinateurs inactifs | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`S-C-PrimaryGroup`](#s-c-primarygroup) | Ordinateurs avec un groupe principal inhabituel | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-C-Reversible`](#s-c-reversible) | Comptes ordinateurs avec mot de passe à chiffrement réversible | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`S-DC-2000`](#s-dc-2000) | Contrôleur de domaine sous Windows 2000 | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-DC-2003`](#s-dc-2003) | Contrôleur de domaine sous Windows Server 2003 | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-DC-2008`](#s-dc-2008) | Contrôleur de domaine sous Windows Server 2008 | Haute | Élevé | Procédure guidée | Projets structurants |
| [`S-DC-2012`](#s-dc-2012) | Contrôleur de domaine sous Windows Server 2012 | Haute | Élevé | Procédure guidée | Projets structurants |
| [`S-DC-Inactive`](#s-dc-inactive) | Contrôleur de domaine inactif | Moyenne | Modéré | Procédure guidée | Semaine 2 |
| [`S-DC-NotUpdated`](#s-dc-notupdated) | Contrôleurs de domaine non mis à jour depuis plus de 6 mois | Critique | Modéré | Procédure guidée | Semaine 1 |
| [`S-DC-SubnetMissing`](#s-dc-subnetmissing) | Sous-réseaux non déclarés dans Sites et services | Faible | Faible | Correction automatique | Semaine 4 |
| [`S-DCRegistration`](#s-dcregistration) | Contrôleur de domaine mal enregistré | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`S-DefaultOUChanged`](#s-defaultouchanged) | Emplacement par défaut des nouveaux comptes modifié | Faible | Faible | Procédure guidée | Semaine 4 |
| [`S-DefenderASR`](#s-defenderasr) | Règles Defender ASR (réduction de surface d'attaque) non activées | Faible | Modéré | Correction assistée | Semaine 4 |
| [`S-DesEnabled`](#s-desenabled) | Comptes autorisant le chiffrement Kerberos DES | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-Duplicate`](#s-duplicate) | Objets en double dans l'annuaire | Faible | Faible | Procédure guidée | Semaine 4 |
| [`S-FirewallScript`](#s-firewallscript) | Moteurs de script autorisés à se connecter à Internet | Faible | Modéré | Correction assistée | Semaine 4 |
| [`S-FolderOptions`](#s-folderoptions) | Fichiers de script exécutés par un simple double-clic | Faible | Faible | Correction assistée | Semaine 4 |
| [`S-FunctionalLevel1`](#s-functionallevel1) | Niveau fonctionnel du domaine ou de la forêt très ancien | Moyenne | Élevé | Procédure guidée | Projets structurants |
| [`S-FunctionalLevel3`](#s-functionallevel3) | Niveau fonctionnel antérieur à Windows Server 2012 R2 | Faible | Élevé | Procédure guidée | Projets structurants |
| [`S-FunctionalLevel4`](#s-functionallevel4) | Niveau fonctionnel antérieur à Windows Server 2016 | Faible | Élevé | Procédure guidée | Projets structurants |
| [`S-Inactive`](#s-inactive) | Comptes utilisateurs inactifs | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`S-JavaSchema`](#s-javaschema) | Extension de schéma Java (RFC 2713) présente | Faible | Faible | Procédure guidée | Semaine 4 |
| [`S-KerberosArmoring`](#s-kerberosarmoring) | Blindage Kerberos (FAST) non activé côté clients | Faible | Faible | Correction automatique | Semaine 4 |
| [`S-KerberosArmoringDC`](#s-kerberosarmoringdc) | Blindage Kerberos (FAST) non activé sur les DC | Faible | Faible | Correction automatique | Semaine 4 |
| [`S-NoPreAuth`](#s-nopreauth) | Comptes sans pré-authentification Kerberos (AS-REP Roasting) | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-NoPreAuthAdmin`](#s-nopreauthadmin) | Comptes administrateurs sans pré-authentification Kerberos | Critique | Faible | Correction automatique | Semaine 1 |
| [`S-OS-2000`](#s-os-2000) | Ordinateurs sous Windows 2000 | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-2003`](#s-os-2003) | Serveurs sous Windows Server 2003 | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-2008`](#s-os-2008) | Serveurs sous Windows Server 2008 | Haute | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-2012`](#s-os-2012) | Serveurs sous Windows Server 2012 | Moyenne | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-NT`](#s-os-nt) | Ordinateurs sous Windows NT | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-Vista`](#s-os-vista) | Postes sous Windows Vista | Haute | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-W10`](#s-os-w10) | Versions de Windows 10/11 plus supportées | Moyenne | Modéré | Procédure guidée | Projets structurants |
| [`S-OS-Win7`](#s-os-win7) | Postes sous Windows 7 | Moyenne | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-Win8`](#s-os-win8) | Postes sous Windows 8 / 8.1 | Moyenne | Élevé | Procédure guidée | Projets structurants |
| [`S-OS-XP`](#s-os-xp) | Postes sous Windows XP | Critique | Élevé | Procédure guidée | Projets structurants |
| [`S-OldNtlm`](#s-oldntlm) | Protocoles NTLMv1 et LM encore autorisés | Haute | Élevé | Correction assistée | Semaine 3 |
| [`S-PrimaryGroup`](#s-primarygroup) | Utilisateurs avec un groupe principal inhabituel | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-PwdLastSet-45`](#s-pwdlastset-45) | Ordinateurs ne changeant plus leur mot de passe machine | Faible | Faible | Correction assistée | Semaine 4 |
| [`S-PwdLastSet-90`](#s-pwdlastset-90) | Ordinateurs dont le mot de passe n'a pas changé depuis 3 mois | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`S-PwdLastSet-Cluster`](#s-pwdlastset-cluster) | Comptes de cluster dont le mot de passe ne change pas | Faible | Modéré | Procédure guidée | Semaine 4 |
| [`S-PwdLastSet-DC`](#s-pwdlastset-dc) | Contrôleurs de domaine ne changeant plus leur mot de passe machine | Haute | Faible | Correction assistée | Semaine 1 |
| [`S-PwdNeverExpires`](#s-pwdneverexpires) | Comptes dont le mot de passe n'expire jamais | Faible | Modéré | Correction assistée | Semaine 4 |
| [`S-PwdNotRequired`](#s-pwdnotrequired) | Comptes pouvant avoir un mot de passe vide | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-Reversible`](#s-reversible) | Comptes utilisateurs avec mot de passe à chiffrement réversible | Haute | Faible | Correction automatique | Semaine 1 |
| [`S-SIDHistory`](#s-sidhistory) | Attribut SIDHistory encore présent après migration | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`S-SMB-v1`](#s-smb-v1) | SMBv1 activé sur les contrôleurs de domaine | Haute | Modéré | Correction assistée | Semaine 2 |
| [`S-TerminalServicesGPO`](#s-terminalservicesgpo) | Bonnes pratiques Bureau à distance non appliquées | Faible | Faible | Correction automatique | Semaine 4 |
| [`S-Vuln-MS14-068`](#s-vuln-ms14-068) | DC vulnérable à MS14-068 (forge de ticket Kerberos) | Critique | Modéré | Procédure guidée | Semaine 1 |
| [`S-Vuln-MS17_010`](#s-vuln-ms17_010) | DC vulnérable à MS17-010 (EternalBlue) | Critique | Modéré | Procédure guidée | Semaine 1 |
| [`S-WSUS-HTTP`](#s-wsus-http) | WSUS accessible en HTTP | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`S-WSUS-NoPinning`](#s-wsus-nopinning) | Épinglage de certificat WSUS désactivé | Faible | Faible | Correction automatique | Semaine 4 |
| [`S-WSUS-UserProxy`](#s-wsus-userproxy) | WSUS autorisé à utiliser le proxy de l'utilisateur | Faible | Faible | Correction automatique | Semaine 4 |

### S-ADRegistration

**Les utilisateurs peuvent ajouter des ordinateurs au domaine**

*En bref :* Par défaut, chaque utilisateur peut créer 10 comptes ordinateurs (MachineAccountQuota). Un attaquant s'en sert dans de nombreuses attaques (RBCD, relais, noPac).

**Comprendre la faille**

- *Ce que c'est :* L'attribut ms-DS-MachineAccountQuota vaut 10 par défaut : chaque utilisateur du domaine peut joindre jusqu'à 10 ordinateurs, donc créer 10 comptes machine dont il connaît le mot de passe.
- *Comment un attaquant l'exploite :* Avec un simple compte utilisateur, l'attaquant crée un compte machine (outil addcomputer.py d'Impacket ou Powermad) et s'en sert comme tremplin : délégation basée sur les ressources (RBCD), relais NTLM vers LDAP, ou exploitation de la faille noPac (CVE-2021-42278/42287).
- *Ce qu'il obtient :* Ces attaques mènent à l'usurpation d'un administrateur sur un serveur ou un contrôleur de domaine, voire à la prise de contrôle complète du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Passer ms-DS-MachineAccountQuota à 0.
2. Déléguer le droit de joindre des postes à un groupe de techniciens sur l'OU des ordinateurs.

**Précautions :**

- Les techniciens qui joignaient des postes avec un compte standard devront utiliser le groupe délégué.

**Vérification :** (Get-ADDomain \| Get-ADObject -Properties ms-DS-MachineAccountQuota).'ms-DS-MachineAccountQuota' vaut 0.

### S-ADRegistrationSchema

**Classe du schéma permettant de créer des objets arbitraires**

*En bref :* Une modification du schéma (possSuperior) permet de créer des comptes ordinateurs ou utilisateurs là où ce ne devrait pas être possible.

**Comprendre la faille**

- *Ce que c'est :* Une classe du schéma a été modifiée (attribut possSuperiors) pour autoriser la création d'objets à des emplacements normalement interdits.
- *Comment un attaquant l'exploite :* Un attaquant qui a le droit de créer des objets dans un conteneur peu surveillé y crée des comptes utilisateurs ou ordinateurs que personne ne pense à contrôler.
- *Ce qu'il obtient :* Il dispose de comptes cachés pour revenir dans le domaine (persistance) et pour lancer les attaques qui nécessitent un compte machine (RBCD, relais).

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer « computer » ou « user » de l'attribut possSuperior de la classe concernée (script fourni par PingCastle).

**Précautions :**

- Modification du schéma, irréversible : sauvegarder la forêt et tester en préproduction.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-AesNotEnabled

**Comptes de service sans chiffrement Kerberos AES**

*En bref :* Sans AES, les tickets utilisent RC4, plus facile à casser (Kerberoasting). Microsoft retire RC4 par défaut à partir de 2026 : ces services risquent aussi de tomber en panne.

**Comprendre la faille**

- *Ce que c'est :* Des comptes de service n'acceptent que le chiffrement Kerberos RC4, ancien et faible, au lieu d'AES.
- *Comment un attaquant l'exploite :* N'importe quel utilisateur du domaine demande un ticket de service pour ces comptes (Kerberoasting, avec Rubeus ou GetUserSPNs.py) et casse le mot de passe hors ligne avec hashcat ; un ticket RC4 se casse beaucoup plus vite qu'un ticket AES.
- *Ce qu'il obtient :* Il obtient le mot de passe du compte de service, souvent doté de droits élevés sur des serveurs. Ces services risquent aussi de tomber en panne quand Microsoft désactivera RC4 par défaut.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Activer AES128 et AES256 (msDS-SupportedEncryptionTypes = 24) sur les comptes listés.
2. Changer ensuite le mot de passe du compte pour générer les clés AES.

**Précautions :**

- Vérifier que l'application derrière le compte supporte AES (vieux Java, keytabs Linux à régénérer).

**Vérification :** msDS-SupportedEncryptionTypes des comptes listés contient 0x18.

### S-C-Inactive

**Ordinateurs inactifs**

*En bref :* Des postes ou serveurs disparus restent actifs dans l'annuaire ; leurs comptes peuvent être réutilisés par un attaquant.

**Comprendre la faille**

- *Ce que c'est :* Des comptes d'ordinateurs disparus (postes recyclés, serveurs décommissionnés) sont toujours actifs dans l'annuaire.
- *Comment un attaquant l'exploite :* Un attaquant qui récupère le secret d'un de ces comptes (ancien disque, sauvegarde, machine restaurée) l'utilise pour s'authentifier dans le domaine sans que personne ne le remarque.
- *Ce qu'il obtient :* Il dispose d'un accès discret et durable ; ces comptes polluent aussi l'inventaire et cachent les vraies machines à risque.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver les comptes ordinateurs sans connexion depuis plus de 180 jours et les déplacer dans une OU « À supprimer ».
2. Les supprimer après une période d'observation (ex. 30 jours sans réclamation).

**Précautions :**

- Exclure les machines rarement allumées mais légitimes (PC de secours, serveurs de PRA).

**Vérification :** Search-ADAccount -AccountInactive -ComputersOnly -TimeSpan 180 \| Where Enabled ne renvoie rien.

### S-C-PrimaryGroup

**Ordinateurs avec un groupe principal inhabituel**

*En bref :* Le groupe principal permet de cacher une appartenance à un groupe (même admin) qui n'apparaît pas dans la liste des membres.

**Comprendre la faille**

- *Ce que c'est :* Des ordinateurs ont un groupe principal (primaryGroupID) différent de « Ordinateurs du domaine ». Cette appartenance n'apparaît pas dans la liste des membres du groupe.
- *Comment un attaquant l'exploite :* Un attaquant place un compte machine qu'il contrôle dans un groupe sensible via son groupe principal : les outils et consoles qui lisent la liste des membres ne le voient pas.
- *Ce qu'il obtient :* Le compte possède des droits élevés (parfois administrateur) tout en restant invisible lors des revues de groupes : c'est une technique de persistance connue.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre primaryGroupID à 515 (Domain Computers) pour les ordinateurs, 516/521 pour les DC.

**Précautions :**

- Une valeur anormale peut être une trace de compromission ; investiguer.

**Vérification :** Aucun ordinateur n'a un primaryGroupID différent de 515, 516 ou 521.

### S-C-Reversible

**Comptes ordinateurs avec mot de passe à chiffrement réversible**

*En bref :* Le mot de passe est stocké de manière déchiffrable dans l'annuaire.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ordinateurs ont l'option « stocker le mot de passe en utilisant un chiffrement réversible ». Leur mot de passe est enregistré de façon déchiffrable dans la base AD.
- *Comment un attaquant l'exploite :* Un attaquant qui obtient une copie de la base (DCSync avec Mimikatz ou secretsdump.py, sauvegarde, fichier NTDS.dit) lit directement le mot de passe en clair.
- *Ce qu'il obtient :* Il réutilise ce mot de passe pour s'authentifier comme la machine, y compris sur d'autres systèmes où le même secret serait employé.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le drapeau ENCRYPTED_TEXT_PWD_ALLOWED (0x80) des comptes listés.
2. Le secret en clair disparaît au prochain changement de mot de passe machine.

**Vérification :** Get-ADComputer -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=128)" ne renvoie rien.

### S-DC-2000

**Contrôleur de domaine sous Windows 2000**

*En bref :* Système abandonné depuis 2010, truffé de failles critiques connues et sans correctif.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine tourne encore sous Windows 2000, sans aucun correctif de sécurité depuis 2010.
- *Comment un attaquant l'exploite :* Des exploits publics et automatisés (Metasploit) permettent d'exécuter du code à distance sur ce système sans aucun identifiant.
- *Ce qu'il obtient :* Prendre ce DC revient à prendre tout le domaine : l'attaquant lit tous les mots de passe et peut forger n'importe quel ticket (Golden Ticket).

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows 2000.

### S-DC-2003

**Contrôleur de domaine sous Windows Server 2003**

*En bref :* Système abandonné depuis 2015, vulnérable à de nombreuses failles exploitées (MS17-010…).

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine tourne sous Windows Server 2003, sans correctif de sécurité depuis 2015.
- *Comment un attaquant l'exploite :* Il est vulnérable à des failles exploitées en masse comme MS17-010 (EternalBlue) ou MS08-067, disponibles dans Metasploit, qui donnent l'exécution de code à distance sans compte.
- *Ce qu'il obtient :* Prendre ce DC revient à prendre tout le domaine : l'attaquant lit tous les mots de passe et peut forger n'importe quel ticket (Golden Ticket).

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2003.

### S-DC-2008

**Contrôleur de domaine sous Windows Server 2008**

*En bref :* Plus de correctifs de sécurité depuis 2020 (hors support étendu payant).

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine tourne sous Windows Server 2008, qui ne reçoit plus de correctifs publics depuis janvier 2020.
- *Comment un attaquant l'exploite :* Chaque nouvelle faille Windows découverte depuis (Zerologon, PrintNightmare, failles Kerberos) reste ouverte et peut être exploitée avec des outils publics.
- *Ce qu'il obtient :* Une seule faille non corrigée sur un DC suffit pour prendre le contrôle complet du domaine.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2008.

### S-DC-2012

**Contrôleur de domaine sous Windows Server 2012**

*En bref :* Fin du support en octobre 2023 ; les nouvelles failles ne sont plus corrigées.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine tourne sous Windows Server 2012 ou 2012 R2, hors support depuis octobre 2023.
- *Comment un attaquant l'exploite :* Les failles publiées depuis cette date ne sont plus corrigées ; leurs exploits deviennent publics quelques semaines après les bulletins de Microsoft.
- *Ce qu'il obtient :* Le DC devient le maillon faible du domaine : sa compromission donne accès à tous les comptes.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sous Windows Server 2022/2025, transférer les rôles, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2012.

### S-DC-Inactive

**Contrôleur de domaine inactif**

*En bref :* Un DC déclaré mais disparu perturbe la réplication et peut laisser des objets et secrets orphelins.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine est toujours déclaré dans l'annuaire mais ne répond plus depuis longtemps.
- *Comment un attaquant l'exploite :* Son compte et ses secrets restent valides ; un attaquant qui retrouve une copie de ce serveur (sauvegarde, disque, VM archivée) en extrait la base AD complète.
- *Ce qu'il obtient :* Il obtient les empreintes de tous les mots de passe du domaine. La réplication et la recherche de DC sont aussi perturbées.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Si le DC n'existe plus, faire un nettoyage des métadonnées (ntdsutil ou console Sites et services).

**Précautions :**

- S'assurer que le DC ne détenait pas de rôle FSMO ; sinon, les saisir sur un DC sain.

**Vérification :** Le DC n'apparaît plus dans Get-ADDomainController -Filter *.

### S-DC-NotUpdated

**Contrôleurs de domaine non mis à jour depuis plus de 6 mois**

*En bref :* Un DC non patché est exposé à des failles publiques permettant de prendre le domaine en quelques minutes.

**Comprendre la faille**

- *Ce que c'est :* Un ou plusieurs contrôleurs de domaine n'ont pas été redémarrés après une mise à jour depuis plus de 6 mois.
- *Comment un attaquant l'exploite :* Des failles critiques corrigées depuis (Zerologon, noPac, PrintNightmare, Certifried) ont des exploits publics qu'un attaquant lance en quelques minutes depuis n'importe quel poste.
- *Ce qu'il obtient :* Un utilisateur sans privilège, voire un attaquant sans compte, peut devenir administrateur du domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer les mises à jour cumulatives sur chaque DC, un par un, avec redémarrage.
2. Mettre en place un créneau mensuel de mise à jour.

**Précautions :**

- Ne jamais redémarrer tous les DC en même temps ; vérifier la réplication entre chaque.

**Vérification :** La date de dernier démarrage de chaque DC a moins d'un mois.

### S-DC-SubnetMissing

**Sous-réseaux non déclarés dans Sites et services**

*En bref :* Les machines ne savent pas quel DC est le plus proche ; authentification lente et comportements imprévisibles.

**Comprendre la faille**

- *Ce que c'est :* Des sous-réseaux utilisés par les machines ne sont pas déclarés dans « Sites et services Active Directory ».
- *Comment un attaquant l'exploite :* Ce n'est pas une faille directement exploitable : les machines s'authentifient auprès d'un DC choisi au hasard, parfois distant, ce qui complique la surveillance et l'analyse des journaux.
- *Ce qu'il obtient :* Authentifications lentes, GPO appliquées de façon imprévisible et traces d'attaque réparties sur des DC inattendus.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Déclarer les sous-réseaux manquants et les associer au bon site AD.

**Vérification :** Plus d'événements NETLOGON 5807 sur les DC.

### S-DCRegistration

**Contrôleur de domaine mal enregistré**

*En bref :* Un objet DC incohérent peut provenir d'une mauvaise manipulation… ou d'une attaque (DCShadow).

**Comprendre la faille**

- *Ce que c'est :* Un objet de contrôleur de domaine est enregistré de façon incohérente dans l'annuaire (objets serveur, NTDS Settings ou compte machine qui ne correspondent pas).
- *Comment un attaquant l'exploite :* Cette anomalie peut venir d'une erreur de manipulation, mais aussi de l'attaque DCShadow (Mimikatz) : l'attaquant déclare un faux DC pour injecter des modifications sans laisser de journaux.
- *Ce qu'il obtient :* En cas d'attaque, l'annuaire a pu être modifié discrètement (droits, SIDHistory, mots de passe) sans qu'aucun événement de sécurité ne soit produit.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Analyser l'anomalie signalée (userAccountControl, objet de configuration manquant).
2. Corriger l'attribut ou nettoyer l'objet selon le cas ; investiguer une possible compromission.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-DefaultOUChanged

**Emplacement par défaut des nouveaux comptes modifié**

*En bref :* Information - les nouveaux comptes sont créés dans une OU personnalisée ; à vérifier que c'est voulu.

**Comprendre la faille**

- *Ce que c'est :* Les nouveaux comptes utilisateurs ou ordinateurs ne sont plus créés dans les conteneurs par défaut (Users, Computers) mais dans une OU choisie (commandes redirusr / redircmp).
- *Comment un attaquant l'exploite :* C'est souvent un bon choix ; c'est un risque seulement si l'OU cible a des permissions trop larges ou n'a pas les GPO de sécurité attendues.
- *Ce qu'il obtient :* Les comptes créés automatiquement (jonction de poste, création par script) pourraient échapper aux protections ou être contrôlés par des personnes non autorisées.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que l'OU cible est protégée et soumise aux bonnes GPO ; sinon revenir au défaut avec redircmp / redirusr.

**Vérification :** L'emplacement par défaut est documenté et maîtrisé.

### S-DefenderASR

**Règles Defender ASR (réduction de surface d'attaque) non activées**

*En bref :* Les règles ASR bloquent des techniques courantes (macros malveillantes, vol d'identifiants LSASS).

**Comprendre la faille**

- *Ce que c'est :* Les règles ASR (Attack Surface Reduction) de Microsoft Defender ne sont pas activées par GPO. Elles bloquent des comportements typiques des logiciels malveillants.
- *Comment un attaquant l'exploite :* Sans elles, une macro Office peut lancer PowerShell, un script téléchargé peut s'exécuter, et un outil comme Mimikatz peut lire la mémoire de LSASS pour voler les mots de passe.
- *Ce qu'il obtient :* Un simple document piégé suffit à prendre pied sur un poste puis à voler des identifiants pour progresser dans le domaine.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Activer les règles ASR recommandées en mode Audit via GPO, analyser 2 semaines, puis passer en Blocage.

**Précautions :**

- Le mode blocage peut gêner certaines macros métier ; commencer en audit.

**Vérification :** Get-MpPreference \| Select AttackSurfaceReductionRules_Ids liste les règles.

### S-DesEnabled

**Comptes autorisant le chiffrement Kerberos DES**

*En bref :* DES se casse en quelques heures ; un ticket chiffré en DES révèle rapidement le secret du compte.

**Comprendre la faille**

- *Ce que c'est :* Des comptes autorisent le chiffrement Kerberos DES (option USE_DES_KEY_ONLY), un algorithme cassable en quelques heures.
- *Comment un attaquant l'exploite :* L'attaquant demande un ticket chiffré en DES pour ce compte et retrouve la clé par force brute, ce qui lui donne le secret du compte.
- *Ce qu'il obtient :* Il peut ensuite s'authentifier comme ce compte ou forger des tickets pour le service correspondant.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « Utiliser les types de chiffrement DES Kerberos pour ce compte » (USE_DES_KEY_ONLY, 0x200000).
2. Retirer les bits DES de msDS-SupportedEncryptionTypes.

**Vérification :** Get-ADObject -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=2097152)" ne renvoie rien.

### S-Duplicate

**Objets en double dans l'annuaire**

*En bref :* Des doublons (conflits de réplication CNF) indiquent des erreurs de processus et créent des ambiguïtés exploitables.

**Comprendre la faille**

- *Ce que c'est :* L'annuaire contient des objets en double, nommés « CNF: » ou « $DUPLICATE- », créés lors de conflits de réplication.
- *Comment un attaquant l'exploite :* Ces doublons ne sont généralement surveillés par personne ; un attaquant peut s'en servir pour masquer un compte ou profiter de droits attribués au mauvais objet.
- *Ce qu'il obtient :* Des comptes ou groupes fantômes peuvent garder des accès ; c'est aussi le signe d'un problème de réplication à corriger.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Lister les objets *CNF:* et les doublons de sAMAccountName, puis supprimer l'exemplaire en trop.

**Vérification :** Get-ADObject -LDAPFilter "(cn=*\\0ACNF:*)" ne renvoie rien.

### S-FirewallScript

**Moteurs de script autorisés à se connecter à Internet**

*En bref :* Les malwares utilisent PowerShell, wscript ou mshta pour télécharger leur charge depuis Internet.

**Comprendre la faille**

- *Ce que c'est :* Les moteurs de script Windows (wscript, cscript, mshta) peuvent se connecter librement à Internet.
- *Comment un attaquant l'exploite :* Un fichier .js, .vbs ou .hta reçu par e-mail télécharge la suite du logiciel malveillant (rançongiciel, outil de contrôle à distance) depuis un serveur de l'attaquant.
- *Ce qu'il obtient :* Un clic sur une pièce jointe suffit à installer un accès à distance sur le poste, point de départ de la compromission du domaine.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer par GPO des règles de pare-feu sortantes bloquant wscript, cscript, mshta, powershell vers Internet (hors réseaux internes).

**Précautions :**

- Certains scripts d'administration légitimes accèdent à Internet ; prévoir des exceptions.

**Vérification :** Les règles sont visibles dans Get-NetFirewallRule -PolicyStore ActiveStore.

### S-FolderOptions

**Fichiers de script exécutés par un simple double-clic**

*En bref :* Un utilisateur qui ouvre une pièce jointe .js ou .vbs exécute du code au lieu de l'afficher.

**Comprendre la faille**

- *Ce que c'est :* Les fichiers de script (.js, .jse, .vbs, .vbe, .wsf, .hta) sont exécutés par un double-clic au lieu d'être ouverts dans un éditeur de texte.
- *Comment un attaquant l'exploite :* L'attaquant envoie une pièce jointe ou un lien vers un fichier .js déguisé en facture ; l'utilisateur croit l'ouvrir et l'exécute.
- *Ce qu'il obtient :* Le code malveillant s'exécute avec les droits de l'utilisateur : vol d'identifiants, installation d'un rançongiciel ou d'un accès à distance.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Par GPO (Préférences &gt; Options des dossiers), associer .js, .jse, .vbs, .vbe, .wsf, .hta à Notepad.

**Vérification :** Double-cliquer un .vbs de test ouvre le Bloc-notes.

### S-FunctionalLevel1

**Niveau fonctionnel du domaine ou de la forêt très ancien**

*En bref :* Un niveau fonctionnel ancien prive le domaine de protections majeures (AES, Protected Users, Kerberos durci).

**Comprendre la faille**

- *Ce que c'est :* Le niveau fonctionnel du domaine ou de la forêt est très ancien (Windows 2000 ou 2003).
- *Comment un attaquant l'exploite :* Les protections modernes ne peuvent pas être activées : AES pour Kerberos, groupe Protected Users, durcissements de Kerberos. Les attaques par RC4 (Kerberoasting) et par vol d'identifiants restent faciles.
- *Ce qu'il obtient :* Le domaine reste exposé à des techniques anciennes que les versions récentes bloquent nativement.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Remplacer d'abord les DC obsolètes.
2. Élever le niveau fonctionnel du domaine puis de la forêt, palier par palier.

**Précautions :**

- Opération irréversible ; tous les DC doivent être à la bonne version.

**Vérification :** (Get-ADDomain).DomainMode et (Get-ADForest).ForestMode au niveau visé.

**À traiter après :** S-DC-2000, S-DC-2003, S-DC-2008, S-DC-2012

### S-FunctionalLevel3

**Niveau fonctionnel antérieur à Windows Server 2012 R2**

*En bref :* Certaines protections (Protected Users côté DC, politiques d'authentification) ne sont pas disponibles.

**Comprendre la faille**

- *Ce que c'est :* Le niveau fonctionnel est antérieur à Windows Server 2012 R2.
- *Comment un attaquant l'exploite :* Le groupe Protected Users n'est pas appliqué par les DC et les politiques d'authentification ne sont pas disponibles : les identifiants des administrateurs restent en cache et utilisables par NTLM.
- *Ce qu'il obtient :* Le vol des mots de passe d'administrateurs (Mimikatz, pass-the-hash) reste plus facile qu'il ne devrait l'être.

Gravité **Faible** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Élever le niveau fonctionnel après remplacement des DC anciens.

**Vérification :** (Get-ADDomain).DomainMode au niveau visé.

**À traiter après :** S-DC-2008, S-DC-2012

### S-FunctionalLevel4

**Niveau fonctionnel antérieur à Windows Server 2016**

*En bref :* Des protections récentes (rotation automatique des secrets carte à puce, PAM) ne sont pas disponibles.

**Comprendre la faille**

- *Ce que c'est :* Le niveau fonctionnel est antérieur à Windows Server 2016.
- *Comment un attaquant l'exploite :* Certaines protections récentes manquent, comme la rotation automatique des secrets des comptes à carte à puce ou la gestion des accès privilégiés temporaires (PAM).
- *Ce qu'il obtient :* Le risque est surtout de ne pas pouvoir activer ces protections ; il n'y a pas d'attaque directe liée à ce seul niveau.

Gravité **Faible** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Élever le niveau fonctionnel à Windows Server 2016 après remplacement des DC anciens.

**Vérification :** (Get-ADDomain).DomainMode = Windows2016Domain ou plus.

**À traiter après :** S-DC-2012

### S-Inactive

**Comptes utilisateurs inactifs**

*En bref :* Comptes d'anciens salariés ou prestataires encore actifs : personne ne remarquera qu'un attaquant les utilise.

**Comprendre la faille**

- *Ce que c'est :* Des comptes utilisateurs ne se sont pas connectés depuis longtemps mais sont toujours actifs : anciens salariés, stagiaires, prestataires, comptes de test.
- *Comment un attaquant l'exploite :* L'attaquant teste des mots de passe courants sur tous les comptes (password spraying) ou réutilise des mots de passe fuités ; un compte oublié n'a souvent jamais changé de mot de passe.
- *Ce qu'il obtient :* Il entre dans le domaine avec un compte légitime que personne ne surveille ; son activité passe inaperçue.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver les comptes sans connexion depuis plus de 90 jours et les déplacer dans une OU « À supprimer ».
2. Supprimer après une période d'observation et validation RH.

**Précautions :**

- Exclure les comptes de service, krbtgt, Invité et les comptes en congé longue durée.

**Vérification :** Search-ADAccount -AccountInactive -UsersOnly -TimeSpan 90 \| Where Enabled ne renvoie rien.

### S-JavaSchema

**Extension de schéma Java (RFC 2713) présente**

*En bref :* Des objets Java stockés dans l'annuaire peuvent être utilisés pour faire exécuter du code par une application Java (type Log4Shell).

**Comprendre la faille**

- *Ce que c'est :* Le schéma contient l'extension Java (RFC 2713), qui permet de stocker des objets Java sérialisés dans l'annuaire.
- *Comment un attaquant l'exploite :* Un attaquant qui peut écrire un tel objet fait exécuter du code par une application Java qui le lit via JNDI/LDAP, sur le principe de l'attaque Log4Shell.
- *Ce qu'il obtient :* Exécution de code sur les serveurs applicatifs Java qui interrogent l'annuaire.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier qu'aucun objet n'utilise les attributs javaCodebase / javaSerializedData.
2. Dans les applications Java, régler com.sun.jndi.ldap.object.trustURLCodebase à false.

**Vérification :** Aucun objet avec javaCodebase renseigné.

### S-KerberosArmoring

**Blindage Kerberos (FAST) non activé côté clients**

*En bref :* Sans blindage, les échanges Kerberos initiaux sont plus exposés aux attaques hors ligne.

**Comprendre la faille**

- *Ce que c'est :* Les postes clients n'utilisent pas le blindage Kerberos (FAST), qui chiffre les premiers échanges d'authentification.
- *Comment un attaquant l'exploite :* Un attaquant qui écoute le réseau capture les échanges Kerberos initiaux et tente de casser hors ligne les mots de passe faibles.
- *Ce qu'il obtient :* Les mots de passe faibles peuvent être retrouvés depuis le simple trafic réseau.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Activer « Prise en charge du client Kerberos pour les revendications, l'authentification composée et le blindage Kerberos ».

**Vérification :** EnableCbacAndArmor = 1 sur les postes.

**À traiter après :** S-KerberosArmoringDC

### S-KerberosArmoringDC

**Blindage Kerberos (FAST) non activé sur les DC**

*En bref :* Les DC ne proposent pas le blindage Kerberos ; les clients ne peuvent pas en bénéficier.

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine ne proposent pas le blindage Kerberos (FAST).
- *Comment un attaquant l'exploite :* Même si les postes le demandent, les échanges Kerberos initiaux circulent sans cette protection supplémentaire et peuvent être capturés.
- *Ce qu'il obtient :* Les attaques hors ligne sur les mots de passe faibles restent possibles depuis le réseau.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Activer « Prise en charge du KDC pour les revendications, l'authentification composée et le blindage Kerberos » sur « Pris en charge ».

**Vérification :** EnableCbacAndArmor = 1 sur les DC.

### S-NoPreAuth

**Comptes sans pré-authentification Kerberos (AS-REP Roasting)**

*En bref :* N'importe qui peut obtenir une réponse chiffrée avec le mot de passe du compte et le casser hors ligne.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont l'option « Ne pas demander la pré-authentification Kerberos ».
- *Comment un attaquant l'exploite :* Sans aucun mot de passe, l'attaquant demande au DC une réponse chiffrée avec le secret du compte (AS-REP Roasting, avec Rubeus ou GetNPUsers.py) puis la casse hors ligne avec hashcat.
- *Ce qu'il obtient :* Il obtient le mot de passe du compte et peut l'utiliser pour entrer dans le domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « La pré-authentification Kerberos n'est pas nécessaire » (DONT_REQ_PREAUTH, 0x400000).

**Précautions :**

- De rares applications anciennes (Unix) en dépendent ; vérifier avant.

**Vérification :** Get-ADUser -Filter {DoesNotRequirePreAuth -eq $true} ne renvoie rien.

### S-NoPreAuthAdmin

**Comptes administrateurs sans pré-authentification Kerberos**

*En bref :* Le mot de passe d'un administrateur peut être cassé hors ligne par n'importe quel attaquant.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs ont l'option « Ne pas demander la pré-authentification Kerberos ».
- *Comment un attaquant l'exploite :* N'importe qui sur le réseau récupère une réponse chiffrée avec le mot de passe de l'administrateur (AS-REP Roasting) et la casse hors ligne, sans jamais déclencher de verrouillage.
- *Ce qu'il obtient :* Si le mot de passe est cassé, l'attaquant devient directement administrateur du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Rétablir la pré-authentification Kerberos sur les comptes administrateurs listés.
2. Changer leur mot de passe.

**Vérification :** Aucun compte admin avec DoesNotRequirePreAuth à True.

### S-OS-2000

**Ordinateurs sous Windows 2000**

*En bref :* Système abandonné depuis 2010 ; une seule machine suffit à servir de point d'entrée.

**Comprendre la faille**

- *Ce que c'est :* Des ordinateurs tournent sous Windows 2000, sans correctif depuis 2010.
- *Comment un attaquant l'exploite :* Des exploits publics et automatisés donnent l'exécution de code à distance sans identifiant.
- *Ce qu'il obtient :* La machine devient un point d'entrée : l'attaquant y récupère les identifiants mis en cache et rebondit vers le reste du domaine.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier les machines (script), isoler celles qui doivent rester (VLAN dédié), migrer ou retirer les autres.

**Vérification :** Plus aucun ordinateur actif sous Windows 2000.

### S-OS-2003

**Serveurs sous Windows Server 2003**

*En bref :* Système abandonné depuis 2015, vulnérable à des failles exploitées massivement (MS17-010).

**Comprendre la faille**

- *Ce que c'est :* Des serveurs tournent sous Windows Server 2003, sans correctif depuis 2015.
- *Comment un attaquant l'exploite :* Ils sont vulnérables à MS17-010 (EternalBlue) et MS08-067, exploités par des vers comme WannaCry et disponibles dans Metasploit.
- *Ce qu'il obtient :* Exécution de code à distance en SYSTEM, vol des identifiants présents sur le serveur et propagation au reste du réseau.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler, puis migrer les applications vers un serveur supporté.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2003.

### S-OS-2008

**Serveurs sous Windows Server 2008**

*En bref :* Plus de correctifs de sécurité publics depuis 2020.

**Comprendre la faille**

- *Ce que c'est :* Des serveurs tournent sous Windows Server 2008, sans correctifs publics depuis 2020.
- *Comment un attaquant l'exploite :* Les failles publiées depuis (BlueKeep sur le Bureau à distance, failles SMB et d'impression) restent ouvertes et ont des exploits publics.
- *Ce qu'il obtient :* Le serveur peut être pris à distance, puis servir de rebond pour voler des identifiants d'administrateurs.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler, puis migrer vers Windows Server 2022/2025.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2008.

### S-OS-2012

**Serveurs sous Windows Server 2012**

*En bref :* Fin de support en octobre 2023 ; les nouvelles failles ne sont plus corrigées.

**Comprendre la faille**

- *Ce que c'est :* Des serveurs tournent sous Windows Server 2012 ou 2012 R2, hors support depuis octobre 2023.
- *Comment un attaquant l'exploite :* Les nouvelles failles ne sont plus corrigées sur ces serveurs ; elles le restent indéfiniment.
- *Ce qu'il obtient :* Ces serveurs deviennent progressivement les points d'entrée les plus faciles du réseau.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis planifier la migration vers Windows Server 2022/2025.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2012.

### S-OS-NT

**Ordinateurs sous Windows NT**

*En bref :* Système des années 1990, sans aucune protection moderne ; compromission quasi immédiate.

**Comprendre la faille**

- *Ce que c'est :* Des ordinateurs tournent encore sous Windows NT, un système des années 1990.
- *Comment un attaquant l'exploite :* Aucune protection moderne : authentification LM/NTLMv1, failles réseau connues depuis 25 ans, exploitables avec des outils anciens et largement disponibles.
- *Ce qu'il obtient :* Compromission quasi immédiate de la machine, et récupération facile des empreintes de mots de passe qui y transitent.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler immédiatement du réseau principal, puis remplacer.

**Vérification :** Plus aucun ordinateur actif sous Windows NT.

### S-OS-Vista

**Postes sous Windows Vista**

*En bref :* Système abandonné depuis 2017, sans correctifs de sécurité.

**Comprendre la faille**

- *Ce que c'est :* Des postes tournent sous Windows Vista, sans correctif depuis 2017.
- *Comment un attaquant l'exploite :* Ils sont vulnérables à MS17-010 (EternalBlue) et à toutes les failles publiées depuis, avec des exploits publics.
- *Ce qu'il obtient :* Le poste peut être pris à distance et servir à voler les identifiants des utilisateurs et administrateurs qui s'y connectent.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis remplacer ou réinstaller les postes sous un Windows supporté.

**Vérification :** Plus aucun ordinateur actif sous Windows Vista.

### S-OS-W10

**Versions de Windows 10/11 plus supportées**

*En bref :* Une version de Windows 10/11 hors support ne reçoit plus de correctifs de sécurité.

**Comprendre la faille**

- *Ce que c'est :* Des postes utilisent une version de Windows 10 ou 11 qui n'est plus supportée par Microsoft.
- *Comment un attaquant l'exploite :* Les correctifs de sécurité mensuels ne sont plus publiés pour ces versions : les failles découvertes ensuite restent ouvertes.
- *Ce qu'il obtient :* Ces postes deviennent la cible la plus facile du parc pour un attaquant qui cherche un point d'entrée.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier les versions (script), puis déployer la mise à jour de fonctionnalités vers une version supportée (WSUS, Intune).

**Vérification :** Plus aucune version hors support dans l'inventaire.

### S-OS-Win7

**Postes sous Windows 7**

*En bref :* Plus de correctifs depuis janvier 2020 (hors ESU payant).

**Comprendre la faille**

- *Ce que c'est :* Des postes tournent sous Windows 7, sans correctif public depuis janvier 2020.
- *Comment un attaquant l'exploite :* Les failles publiées depuis (BlueKeep, failles du noyau et du navigateur) ont des exploits publics.
- *Ce qu'il obtient :* Un poste compromis permet de voler les identifiants mis en cache et de progresser dans le domaine.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis migrer les postes vers Windows 11.

**Vérification :** Plus aucun ordinateur actif sous Windows 7.

### S-OS-Win8

**Postes sous Windows 8 / 8.1**

*En bref :* Plus de correctifs depuis janvier 2023.

**Comprendre la faille**

- *Ce que c'est :* Des postes tournent sous Windows 8 ou 8.1, sans correctif depuis janvier 2023.
- *Comment un attaquant l'exploite :* Les failles publiées depuis cette date restent ouvertes et sont exploitables avec des outils publics.
- *Ce qu'il obtient :* Ces postes servent de point d'entrée pour voler des identifiants et attaquer le reste du domaine.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis migrer les postes vers Windows 11.

**Vérification :** Plus aucun ordinateur actif sous Windows 8.

### S-OS-XP

**Postes sous Windows XP**

*En bref :* Système abandonné depuis 2014, vulnérable à des vers réseau (WannaCry).

**Comprendre la faille**

- *Ce que c'est :* Des postes tournent sous Windows XP, sans correctif depuis 2014.
- *Comment un attaquant l'exploite :* Ils sont vulnérables aux vers réseau comme WannaCry (MS17-010) et à MS08-067, exploitables sans aucune action de l'utilisateur.
- *Ce qu'il obtient :* Le poste est pris à distance en quelques secondes et peut propager un rançongiciel sur tout le réseau.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler les machines indispensables (automates, machines-outils) dans un VLAN dédié, remplacer les autres.

**Vérification :** Plus aucun ordinateur actif sous Windows XP sur le réseau principal.

### S-OldNtlm

**Protocoles NTLMv1 et LM encore autorisés**

*En bref :* Une réponse NTLMv1 capturée sur le réseau se casse en quelques heures (voire instantanément) et donne le mot de passe du compte, y compris celui des DC.

**Comprendre la faille**

- *Ce que c'est :* NTLMv1 et LM sont d'anciennes méthodes d'authentification Windows, conservées pour de vieux équipements. Leur chiffrement est faible : l'empreinte du mot de passe qui circule sur le réseau se casse en quelques heures, voire quelques minutes.
- *Comment un attaquant l'exploite :* Depuis n'importe quel poste du réseau, l'attaquant force un serveur, voire un contrôleur de domaine, à s'authentifier vers sa machine (coercition, avec PetitPotam ou PrinterBug). Il récupère l'empreinte NTLMv1 avec Responder et la casse, ou la relaie vers un autre serveur.
- *Ce qu'il obtient :* Si c'est le compte d'un contrôleur de domaine qui est capturé, l'attaquant peut extraire tous les mots de passe du domaine (DCSync), ce qui lui en donne le contrôle total.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Auditer pendant 2 semaines l'usage de NTLMv1 (événements 4624 « Package Name (NTLM only) NTLM V1 »).
2. Corriger ou isoler les équipements qui utilisent encore NTLMv1.
3. Passer « Niveau d'authentification LAN Manager » à « Envoyer uniquement les réponses NTLMv2. Refuser LM et NTLM » (5).

**Précautions :**

- Imprimantes multifonctions, NAS et vieilles applications peuvent ne plus s'authentifier.

**Vérification :** LmCompatibilityLevel = 5 sur les DC et plus d'événements NTLM V1.

### S-PrimaryGroup

**Utilisateurs avec un groupe principal inhabituel**

*En bref :* Le groupe principal permet de cacher une appartenance à un groupe sensible ; c'est une technique de persistance connue.

**Comprendre la faille**

- *Ce que c'est :* Des utilisateurs ont un groupe principal (primaryGroupID) différent de « Utilisateurs du domaine ». Cette appartenance n'apparaît pas dans la liste des membres du groupe.
- *Comment un attaquant l'exploite :* Un attaquant qui a pris le domaine rend un compte membre d'un groupe d'administration par ce biais : la console et la plupart des scripts de revue ne le voient pas.
- *Ce qu'il obtient :* Il garde un accès administrateur caché qui survit aux nettoyages des groupes (persistance).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre primaryGroupID à 513 (Domain Users) ou 514 (Domain Guests).

**Précautions :**

- Une valeur 512 (Domain Admins) cachée est un fort indicateur de compromission ; investiguer.

**Vérification :** Aucun utilisateur n'a un primaryGroupID différent de 513 ou 514.

### S-PwdLastSet-45

**Ordinateurs ne changeant plus leur mot de passe machine**

*En bref :* Un mot de passe machine figé reste exploitable longtemps s'il est volé ; c'est aussi parfois un signe de compromission.

**Comprendre la faille**

- *Ce que c'est :* Des ordinateurs actifs n'ont pas changé leur mot de passe machine depuis plus de 45 jours, alors que Windows le renouvelle normalement tous les 30 jours.
- *Comment un attaquant l'exploite :* Un secret machine volé (sur le poste, dans une sauvegarde) reste valide longtemps ; l'attaquant peut s'en servir pour forger des tickets de service (Silver Ticket) vers cette machine.
- *Ce qu'il obtient :* Accès durable et discret à la machine en tant qu'administrateur. Un renouvellement bloqué peut aussi révéler une GPO mal configurée ou une compromission.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que DisablePasswordChange = 0 et MaximumPasswordAge = 30 sur les postes (GPO).
2. Pour les machines Linux, vérifier la rotation dans sssd/winbind.

**Vérification :** pwdLastSet des ordinateurs actifs a moins de 45 jours.

### S-PwdLastSet-90

**Ordinateurs dont le mot de passe n'a pas changé depuis 3 mois**

*En bref :* Machines qui ne renouvellent plus leur secret ; possible blocage par GPO ou signe de compromission.

**Comprendre la faille**

- *Ce que c'est :* Des ordinateurs n'ont pas changé leur mot de passe machine depuis plus de 90 jours.
- *Comment un attaquant l'exploite :* Un secret machine figé et volé permet de forger des tickets de service (Silver Ticket) ou de s'authentifier comme la machine pendant des mois.
- *Ce qu'il obtient :* Accès administrateur durable et discret à ces machines ; le blocage peut aussi venir d'une GPO (DisablePasswordChange) ou d'une machine clonée.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Identifier la cause (GPO, machine éteinte, système non Windows) et corriger.
2. Réinitialiser le compte machine si besoin (Reset-ComputerMachinePassword).

**Vérification :** pwdLastSet des ordinateurs actifs a moins de 90 jours.

**À traiter après :** S-PwdLastSet-45

### S-PwdLastSet-Cluster

**Comptes de cluster dont le mot de passe ne change pas**

*En bref :* Les secrets des objets de cluster (CNO/VCO) figés depuis des années augmentent la surface d'attaque.

**Comprendre la faille**

- *Ce que c'est :* Des comptes de cluster (objets CNO/VCO) n'ont pas changé de mot de passe depuis très longtemps.
- *Comment un attaquant l'exploite :* Un secret de cluster volé reste valable des années ; l'attaquant l'utilise pour s'authentifier comme le cluster ou forger des tickets vers ses services (souvent SQL Server ou fichiers).
- *Ce qu'il obtient :* Accès durable aux données et services hébergés par le cluster.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Examiner la configuration et les journaux du cluster ; réparer l'objet cluster (Repair-ClusterNameAccount).

**Vérification :** pwdLastSet des objets cluster est récent.

### S-PwdLastSet-DC

**Contrôleurs de domaine ne changeant plus leur mot de passe machine**

*En bref :* Le secret d'un DC qui ne change plus permet, s'il est volé, de forger des tickets durablement (Silver Ticket).

**Comprendre la faille**

- *Ce que c'est :* Des contrôleurs de domaine ne renouvellent plus leur mot de passe machine.
- *Comment un attaquant l'exploite :* Le secret d'un DC volé une fois (sauvegarde, attaque passée) reste utilisable : l'attaquant forge des tickets de service vers le DC (Silver Ticket) ou réplique l'annuaire.
- *Ce qu'il obtient :* Accès administrateur durable au contrôleur de domaine, donc au domaine entier.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Vérifier DisablePasswordChange et MaximumPasswordAge sur les DC ; corriger la GPO en cause.

**Vérification :** pwdLastSet des DC a moins de 45 jours.

### S-PwdNeverExpires

**Comptes dont le mot de passe n'expire jamais**

*En bref :* Un mot de passe jamais changé peut avoir fuité il y a des années et rester valide.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont l'option « Le mot de passe n'expire jamais ».
- *Comment un attaquant l'exploite :* Un mot de passe qui a fuité (hameçonnage, réutilisation sur un site piraté, fichier partagé) il y a des années est toujours valide ; l'attaquant le teste simplement.
- *Ce qu'il obtient :* Il entre dans le domaine avec un compte légitime, parfois privilégié, sans éveiller de soupçon.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Comptes humains - retirer « Le mot de passe n'expire jamais » et forcer un changement.
2. Comptes de service - migrer vers des gMSA ou documenter une rotation manuelle.

**Précautions :**

- Retirer l'option sur un compte de service peut provoquer une panne à l'expiration : traiter les comptes de service à part.

**Vérification :** Get-ADUser -Filter {PasswordNeverExpires -eq $true -and Enabled -eq $true} ne renvoie que des comptes documentés.

### S-PwdNotRequired

**Comptes pouvant avoir un mot de passe vide**

*En bref :* Le drapeau PASSWD_NOTREQD autorise un mot de passe vide ; le compte peut alors être utilisé sans mot de passe.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont le drapeau PASSWD_NOTREQD : la politique de mot de passe ne s'applique pas à eux et un mot de passe vide est accepté.
- *Comment un attaquant l'exploite :* L'attaquant liste ces comptes (simple requête LDAP) et tente une connexion avec un mot de passe vide.
- *Ce qu'il obtient :* S'il réussit, il entre dans le domaine sans connaître aucun mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau PASSWD_NOTREQD (0x20) des comptes listés (hors comptes de trust).
2. Définir un mot de passe pour les comptes qui n'en ont pas.

**Précautions :**

- Retirer le drapeau sur un compte sans mot de passe échoue : le script le signale.

**Vérification :** Get-ADUser -Filter {PasswordNotRequired -eq $true} ne renvoie rien.

### S-Reversible

**Comptes utilisateurs avec mot de passe à chiffrement réversible**

*En bref :* Le mot de passe est stocké de façon déchiffrable : un attaquant avec accès à la base AD le lit en clair.

**Comprendre la faille**

- *Ce que c'est :* Des comptes utilisateurs ont l'option « Stocker le mot de passe en utilisant un chiffrement réversible ».
- *Comment un attaquant l'exploite :* Un attaquant qui obtient une copie de la base AD (DCSync avec Mimikatz ou secretsdump.py) lit ces mots de passe en clair, sans avoir à les casser.
- *Ce qu'il obtient :* Il les réutilise sur d'autres applications ou services où les utilisateurs ont le même mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau « Enregistrer le mot de passe en utilisant un chiffrement réversible » (0x80).
2. Forcer le changement de mot de passe pour effacer la version déchiffrable.

**Vérification :** Get-ADUser -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=128)" ne renvoie rien.

### S-SIDHistory

**Attribut SIDHistory encore présent après migration**

*En bref :* Le SIDHistory donne les droits d'un ancien compte ; un attaquant peut l'utiliser pour se cacher des privilèges.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont encore un attribut SIDHistory, hérité d'une migration de domaine : ils gardent les droits de leur ancien compte.
- *Comment un attaquant l'exploite :* Un attaquant qui contrôle le domaine ajoute dans SIDHistory le SID d'un groupe d'administration (Mimikatz « sid::add » ou DCShadow) : le compte devient administrateur sans être membre du groupe.
- *Ce qu'il obtient :* Il garde des droits d'administration cachés, invisibles dans les listes de membres des groupes.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Réécrire les permissions (partages, ACL) avec les nouveaux SID (re-ACL).
2. Supprimer ensuite l'attribut SIDHistory des objets listés.

**Précautions :**

- Suppression irréversible ; des accès peuvent être perdus si le re-ACL est incomplet.

**Vérification :** Get-ADObject -LDAPFilter "(sIDHistory=*)" ne renvoie rien.

### S-SMB-v1

**SMBv1 activé sur les contrôleurs de domaine**

*En bref :* SMBv1 est le protocole exploité par WannaCry et NotPetya ; il ne doit plus exister sur un réseau.

**Comprendre la faille**

- *Ce que c'est :* Le protocole de partage de fichiers SMBv1, vieux de plus de 30 ans, est activé sur les contrôleurs de domaine.
- *Comment un attaquant l'exploite :* C'est le protocole exploité par EternalBlue (MS17-010), utilisé par WannaCry et NotPetya ; il est aussi plus facile à intercepter et à relayer.
- *Ce qu'il obtient :* Exécution de code à distance sur un DC non corrigé, ou propagation d'un rançongiciel à tout le réseau.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Auditer l'usage de SMBv1 (Set-SmbServerConfiguration -AuditSmb1Access $true, événements 3000).
2. Désactiver SMBv1 sur les DC (Set-SmbServerConfiguration -EnableSMB1Protocol $false).

**Précautions :**

- Vieux copieurs « scan to folder », NAS et Windows XP/2003 ne pourront plus accéder aux partages.

**Vérification :** (Get-SmbServerConfiguration).EnableSMB1Protocol vaut False sur chaque DC.

### S-TerminalServicesGPO

**Bonnes pratiques Bureau à distance non appliquées**

*En bref :* Sessions RDP déconnectées laissées ouvertes indéfiniment et redirections non maîtrisées facilitent le vol de session.

**Comprendre la faille**

- *Ce que c'est :* Les bonnes pratiques du Bureau à distance ne sont pas appliquées par GPO : sessions déconnectées jamais fermées, redirections de lecteurs et presse-papiers non maîtrisées.
- *Comment un attaquant l'exploite :* Un attaquant administrateur d'un serveur reprend la session RDP déconnectée d'un autre utilisateur (détournement de session avec tscon) ou y vole ses identifiants en mémoire.
- *Ce qu'il obtient :* Il récupère les droits d'un administrateur qui avait oublié de fermer sa session.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Fixer une limite aux sessions déconnectées (2 h) et inactives (par exemple 4 h) par GPO.
2. Désactiver les redirections inutiles (imprimantes, presse-papiers sur les serveurs sensibles).

**Vérification :** MaxDisconnectionTime est défini dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows NT\\Terminal Services.

### S-Vuln-MS14-068

**DC vulnérable à MS14-068 (forge de ticket Kerberos)**

*En bref :* N'importe quel utilisateur peut devenir administrateur du domaine en quelques secondes avec un outil public.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine n'a pas le correctif MS14-068, une faille de Kerberos de 2014.
- *Comment un attaquant l'exploite :* Avec un simple compte utilisateur, l'attaquant fabrique un ticket Kerberos qui le déclare membre des Admins du domaine (outils PyKEK ou goldenPac.py d'Impacket).
- *Ce qu'il obtient :* Il devient administrateur du domaine en quelques secondes.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer immédiatement les mises à jour de sécurité sur tous les DC.
2. Rechercher des traces d'exploitation passée (événements 4769 anormaux).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-Vuln-MS17_010

**DC vulnérable à MS17-010 (EternalBlue)**

*En bref :* Faille exploitée par WannaCry - exécution de code à distance sur le DC sans aucun compte.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur de domaine n'a pas le correctif MS17-010, la faille SMBv1 dite EternalBlue.
- *Comment un attaquant l'exploite :* Sans aucun compte, l'attaquant envoie des paquets SMB piégés (Metasploit, ou les vers WannaCry et NotPetya).
- *Ce qu'il obtient :* Il exécute du code en SYSTEM sur le DC, ce qui lui donne le contrôle complet du domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer immédiatement les mises à jour de sécurité sur tous les DC.
2. Désactiver SMBv1 (voir S-SMB-v1).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-WSUS-HTTP

**WSUS accessible en HTTP**

*En bref :* Un attaquant sur le réseau peut injecter une fausse mise à jour et exécuter du code en SYSTEM sur les postes.

**Comprendre la faille**

- *Ce que c'est :* Les postes récupèrent leurs mises à jour Windows auprès du serveur WSUS en HTTP, sans chiffrement.
- *Comment un attaquant l'exploite :* Un attaquant sur le réseau intercepte les échanges (ARP spoofing, WPAD) et injecte une fausse mise à jour avec des outils comme WSUSpect ou PyWSUS.
- *Ce qu'il obtient :* Son programme s'exécute en SYSTEM sur les postes et serveurs qui se mettent à jour.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Configurer WSUS en HTTPS (certificat sur IIS, port 8531).
2. Mettre à jour la GPO « Spécifier l'emplacement intranet du service de mise à jour » avec l'URL HTTPS.

**Vérification :** La valeur WUServer des postes commence par https://.

### S-WSUS-NoPinning

**Épinglage de certificat WSUS désactivé**

*En bref :* Sans épinglage, un proxy malveillant peut s'interposer entre le poste et WSUS.

**Comprendre la faille**

- *Ce que c'est :* L'épinglage du certificat du serveur WSUS est désactivé : les postes acceptent tout certificat reconnu par le magasin de l'utilisateur.
- *Comment un attaquant l'exploite :* Un attaquant qui fait accepter son propre certificat se place entre le poste et WSUS et distribue de fausses mises à jour.
- *Ce qu'il obtient :* Exécution de code en SYSTEM sur les machines qui se mettent à jour.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Supprimer le paramètre qui désactive l'épinglage (DoNotEnforceEnterpriseTLSCertPinningForUpdateDetection).

**Vérification :** La valeur n'existe plus ou vaut 0 sur les postes.

**À traiter après :** S-WSUS-HTTP

### S-WSUS-UserProxy

**WSUS autorisé à utiliser le proxy de l'utilisateur**

*En bref :* Un utilisateur (ou un malware) peut définir un proxy et intercepter les mises à jour.

**Comprendre la faille**

- *Ce que c'est :* Windows Update peut utiliser le proxy configuré par l'utilisateur pour joindre WSUS.
- *Comment un attaquant l'exploite :* Un utilisateur sans privilège, ou un logiciel malveillant, définit un proxy qu'il contrôle et injecte une fausse mise à jour (technique publiée en 2020).
- *Ce qu'il obtient :* Il exécute du code en SYSTEM sur son poste : élévation de privilèges locale.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Passer « Sélectionner le comportement du proxy » à « Proxy système uniquement » (SetProxyBehaviorForUpdateDetection = 0).

**Vérification :** SetProxyBehaviorForUpdateDetection = 0 sur les postes.

## Comptes à privilèges (46 règles)

| Règle | Titre | Gravité | Impact | Mode | Semaine |
|---|---|---|---|---|---|
| [`P-AdminEmailOn`](#p-adminemailon) | Comptes administrateurs disposant d'une adresse e-mail | Faible | Faible | Correction assistée | Semaine 4 |
| [`P-AdminLogin`](#p-adminlogin) | Compte Administrateur natif utilisé au quotidien | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`P-AdminNum`](#p-adminnum) | Trop de comptes administrateurs | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`P-AdminPwdTooOld`](#p-adminpwdtooold) | Mots de passe administrateurs inchangés depuis plus de 3 ans | Haute | Faible | Correction assistée | Semaine 1 |
| [`P-ControlPathIndirectEveryone`](#p-controlpathindirecteveryone) | Chemin de prise de contrôle accessible à tous les utilisateurs | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-ControlPathIndirectMany`](#p-controlpathindirectmany) | Chemin de prise de contrôle accessible à un grand nombre de comptes | Haute | Modéré | Correction assistée | Semaine 2 |
| [`P-DCOwner`](#p-dcowner) | Contrôleur de domaine avec un propriétaire incorrect | Haute | Faible | Correction automatique | Semaine 1 |
| [`P-DNSAdmin`](#p-dnsadmin) | Groupe DnsAdmins non vide | Faible | Faible | Correction assistée | Semaine 4 |
| [`P-DNSDelegation`](#p-dnsdelegation) | Délégation explicite sur le service DNS | Faible | Faible | Correction assistée | Semaine 4 |
| [`P-DangerousExtendedRight`](#p-dangerousextendedright) | Droits étendus dangereux délégués sur une OU | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`P-Delegated`](#p-delegated) | Comptes administrateurs délégables | Haute | Faible | Correction automatique | Semaine 1 |
| [`P-DelegationDCa2d2`](#p-delegationdca2d2) | Délégation contrainte vers un contrôleur de domaine | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-DelegationDCsourcedeleg`](#p-delegationdcsourcedeleg) | Délégation basée sur les ressources (RBCD) configurée sur un DC | Critique | Faible | Correction automatique | Semaine 1 |
| [`P-DelegationDCt2a4d`](#p-delegationdct2a4d) | Délégation avec transition de protocole vers un DC | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-DelegationEveryone`](#p-delegationeveryone) | Délégation accordée à tout le monde | Haute | Modéré | Correction assistée | Semaine 2 |
| [`P-DelegationFileDeployed`](#p-delegationfiledeployed) | Fichiers déployés par GPO modifiables par tous | Haute | Faible | Correction assistée | Semaine 1 |
| [`P-DelegationGPOData`](#p-delegationgpodata) | GPO modifiables par des utilisateurs standards | Critique | Faible | Correction assistée | Semaine 1 |
| [`P-DelegationKeyAdmin`](#p-delegationkeyadmin) | Permissions erronées introduites par la préparation AD 2016 (Key Admins) | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`P-DelegationLoginScript`](#p-delegationloginscript) | Scripts de connexion modifiables par des utilisateurs standards | Haute | Faible | Correction assistée | Semaine 1 |
| [`P-DisplaySpecifier`](#p-displayspecifier) | Display Specifiers personnalisés hors SYSVOL | Moyenne | Faible | Procédure guidée | Semaine 2 |
| [`P-DsHeuristicsAdminSDExMask`](#p-dsheuristicsadminsdexmask) | Protection AdminSDHolder désactivée pour certains groupes | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`P-DsHeuristicsDoListObject`](#p-dsheuristicsdolistobject) | Mode DoListObject activé | Faible | Modéré | Correction assistée | Semaine 4 |
| [`P-ExchangeAdminSDHolder`](#p-exchangeadminsdholder) | Exchange a modifié l'AdminSDHolder | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`P-ExchangePrivEsc`](#p-exchangeprivesc) | Élévation de privilèges introduite par Exchange | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-Inactive`](#p-inactive) | Comptes administrateurs inactifs | Haute | Faible | Correction assistée | Semaine 1 |
| [`P-Kerberoasting`](#p-kerberoasting) | Comptes administrateurs vulnérables au Kerberoasting | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-LoginDCEveryone`](#p-logindceveryone) | Ouverture de session sur les DC autorisée à tous | Critique | Faible | Correction automatique | Semaine 1 |
| [`P-LogonDenied`](#p-logondenied) | Pas d'isolation des comptes administrateurs (tiering) | Moyenne | Élevé | Correction assistée | Semaine 3 |
| [`P-OperatorsEmpty`](#p-operatorsempty) | Groupes d'opérateurs non vides | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`P-PrivilegeEveryone`](#p-privilegeeveryone) | Privilèges dangereux accordés à tout le monde par GPO | Critique | Faible | Correction automatique | Semaine 1 |
| [`P-ProtectedUsers`](#p-protectedusers) | Comptes privilégiés hors du groupe Protected Users | Haute | Élevé | Correction assistée | Semaine 3 |
| [`P-RODCAdminRevealed`](#p-rodcadminrevealed) | Secrets d'administrateurs présents sur un RODC | Haute | Faible | Correction assistée | Semaine 1 |
| [`P-RODCAllowedGroup`](#p-rodcallowedgroup) | Groupe « Allowed RODC Password Replication Group » non vide | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`P-RODCDeniedGroup`](#p-rodcdeniedgroup) | Membres par défaut manquants dans « Denied RODC Password Replication Group » | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`P-RODCKrbtgtOrphan`](#p-rodckrbtgtorphan) | Comptes krbtgt de RODC orphelins | Faible | Faible | Correction assistée | Semaine 4 |
| [`P-RODCNeverReveal`](#p-rodcneverreveal) | Protection « ne jamais révéler » incomplète sur les RODC | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`P-RODCRevealOnDemand`](#p-rodcrevealondemand) | Groupe privilégié autorisé à être révélé sur un RODC | Haute | Faible | Correction automatique | Semaine 1 |
| [`P-RODCSYSVOLWrite`](#p-rodcsysvolwrite) | RODC disposant d'un accès en écriture à SYSVOL | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`P-RecoveryModeUnprotected`](#p-recoverymodeunprotected) | Ouverture de session automatique en console de récupération | Haute | Faible | Correction automatique | Semaine 1 |
| [`P-RecycleBin`](#p-recyclebin) | Corbeille Active Directory non activée | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`P-SchemaAdmin`](#p-schemaadmin) | Groupe Schema Admins non vide | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`P-ServiceDomainAdmin`](#p-servicedomainadmin) | Comptes à mot de passe non expirant parmi les administrateurs du domaine | Haute | Modéré | Correction assistée | Semaine 2 |
| [`P-TrustedCredManAccessPrivilege`](#p-trustedcredmanaccessprivilege) | Privilège « Accéder au gestionnaire d'informations d'identification » accordé | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`P-UnconstrainedDelegation`](#p-unconstraineddelegation) | Délégation Kerberos non contrainte | Critique | Modéré | Correction assistée | Semaine 1 |
| [`P-UnkownDelegation`](#p-unkowndelegation) | Délégation vers un compte qui n'existe plus | Haute | Faible | Correction automatique | Semaine 1 |
| [`P-UnprotectedOU`](#p-unprotectedou) | OU non protégées contre la suppression accidentelle | Faible | Faible | Correction automatique | Semaine 4 |

### P-AdminEmailOn

**Comptes administrateurs disposant d'une adresse e-mail**

*En bref :* Un compte admin qui reçoit des e-mails peut être piégé par un simple hameçonnage : le pirate obtient directement des droits d'administration.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs ont une boîte aux lettres : ils reçoivent et lisent des e-mails.
- *Comment un attaquant l'exploite :* L'attaquant envoie un hameçonnage ciblé (pièce jointe piégée, faux lien de connexion) directement à ce compte ; s'il est ouvert depuis la session administrateur, le code s'exécute avec ces droits.
- *Ce qu'il obtient :* Un seul clic donne à l'attaquant les droits d'administration du domaine.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Séparer les comptes : un compte bureautique (mail, web) et un compte admin dédié sans messagerie.
2. Vider l'attribut mail des comptes administrateurs.

**Vérification :** Aucun membre de groupe privilégié n'a d'attribut mail renseigné.

### P-AdminLogin

**Compte Administrateur natif utilisé au quotidien**

*En bref :* Le compte Administrateur intégré est la première cible des attaquants ; l'utiliser au quotidien expose son mot de passe sur de nombreuses machines.

**Comprendre la faille**

- *Ce que c'est :* Le compte Administrateur intégré (RID 500) est utilisé régulièrement pour se connecter.
- *Comment un attaquant l'exploite :* Chaque connexion laisse son empreinte de mot de passe en mémoire sur la machine utilisée ; l'attaquant la récupère avec Mimikatz puis la réutilise (pass-the-hash).
- *Ce qu'il obtient :* Ce compte ne peut pas être verrouillé et a tous les droits : le voler donne le domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Créer des comptes administrateurs nominatifs pour chaque administrateur.
2. Changer le mot de passe du compte Administrateur et le conserver sous scellé (coffre).
3. Repérer les services/tâches qui l'utilisent et les migrer vers des comptes dédiés.

**Précautions :**

- Ne pas désactiver le compte avant d'avoir migré tous ses usages.

**Vérification :** lastLogonTimestamp du compte -500 n'évolue plus en dehors des urgences.

### P-AdminNum

**Trop de comptes administrateurs**

*En bref :* Chaque compte admin supplémentaire est une porte d'entrée vers la prise de contrôle totale du domaine.

**Comprendre la faille**

- *Ce que c'est :* Le nombre de comptes membres des groupes d'administration est trop élevé.
- *Comment un attaquant l'exploite :* L'attaquant n'a besoin que d'un seul de ces comptes : plus il y en a, plus il trouvera un mot de passe faible, une session ouverte sur un poste ou un compte oublié.
- *Ce qu'il obtient :* Chaque compte administrateur supplémentaire est un chemin de plus vers le contrôle total du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Exporter la liste des membres des groupes privilégiés (script de revue).
2. Valider chaque membre avec son responsable et retirer les droits non justifiés.
3. Mettre en place une délégation fine (OU) pour les tâches courantes.

**Vérification :** Moins de 10 membres cumulés dans les groupes privilégiés (objectif PME).

### P-AdminPwdTooOld

**Mots de passe administrateurs inchangés depuis plus de 3 ans**

*En bref :* Plus un mot de passe admin est ancien, plus il a de chances d'avoir fuité sans qu'on le sache.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs n'ont pas changé de mot de passe depuis plus de 3 ans.
- *Comment un attaquant l'exploite :* Ce mot de passe a pu être capturé lors d'une attaque passée, noté, réutilisé ailleurs ou retrouvé dans une sauvegarde ; l'attaquant l'utilise tel quel.
- *Ce qu'il obtient :* Accès administrateur au domaine sans avoir à attaquer quoi que ce soit.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Demander aux administrateurs concernés de changer leur mot de passe (forcer le changement à la prochaine connexion).
2. Mettre en place une politique de rotation pour les comptes admins (FGPP).

**Vérification :** pwdLastSet de chaque compte admin date de moins d'un an.

### P-ControlPathIndirectEveryone

**Chemin de prise de contrôle accessible à tous les utilisateurs**

*En bref :* Une permission mal placée permet à n'importe quel utilisateur, par rebonds successifs, d'arriver jusqu'aux droits d'administrateur du domaine.

**Comprendre la faille**

- *Ce que c'est :* Une chaîne de permissions (groupes imbriqués, droits sur des objets) permet à tous les utilisateurs d'atteindre, par rebonds, un groupe d'administration.
- *Comment un attaquant l'exploite :* L'attaquant cartographie ces chemins avec BloodHound puis les suit pas à pas : réinitialiser un mot de passe, s'ajouter à un groupe, modifier une GPO…
- *Ce qu'il obtient :* N'importe quel compte utilisateur compromis devient administrateur du domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Analyser le graphe de contrôle du rapport PingCastle pour identifier l'objet fautif.
2. Retirer la permission d'écriture accordée à Everyone / Authenticated Users / Domain Users.

**Précautions :**

- Sauvegarder l'ACL avant modification ; vérifier qu'une délégation légitime n'est pas en cause.

**Vérification :** Relancer PingCastle ; le chemin ne doit plus apparaître.

### P-ControlPathIndirectMany

**Chemin de prise de contrôle accessible à un grand nombre de comptes**

*En bref :* De nombreux comptes peuvent, via des permissions en cascade, obtenir des privilèges élevés.

**Comprendre la faille**

- *Ce que c'est :* Une chaîne de permissions permet à un grand nombre de comptes d'atteindre des privilèges élevés.
- *Comment un attaquant l'exploite :* L'attaquant repère ces chemins avec BloodHound et compromet l'un des nombreux comptes qui y ont accès.
- *Ce qu'il obtient :* La surface d'attaque vers les droits d'administration est très large.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Identifier dans le rapport les objets qui donnent trop de droits d'écriture.
2. Restreindre ces permissions selon le modèle de délégation.

**Vérification :** Relancer PingCastle ; le nombre de comptes concernés diminue fortement.

### P-DCOwner

**Contrôleur de domaine avec un propriétaire incorrect**

*En bref :* Le propriétaire d'un objet DC peut réécrire ses permissions et en prendre le contrôle.

**Comprendre la faille**

- *Ce que c'est :* Le propriétaire d'un objet contrôleur de domaine n'est pas un groupe d'administration (souvent le compte qui a promu le serveur).
- *Comment un attaquant l'exploite :* Le propriétaire d'un objet peut toujours réécrire ses permissions : l'attaquant qui contrôle ce compte se donne tous les droits sur le DC, par exemple pour configurer une délégation (RBCD).
- *Ce qu'il obtient :* Il peut usurper n'importe quel utilisateur auprès du DC, donc prendre le domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre « Domain Admins » comme propriétaire des objets ordinateurs des DC.

**Vérification :** (Get-Acl "AD:&lt;DN du DC&gt;").Owner vaut &lt;DOMAINE&gt;\\Domain Admins.

### P-DNSAdmin

**Groupe DnsAdmins non vide**

*En bref :* Avant le correctif d'octobre 2021, un membre de DnsAdmins pouvait faire exécuter du code par le service DNS du DC.

**Comprendre la faille**

- *Ce que c'est :* Le groupe DnsAdmins contient des membres.
- *Comment un attaquant l'exploite :* Sans le correctif d'octobre 2021, un membre fait charger une DLL de son choix par le service DNS, qui tourne en SYSTEM sur les contrôleurs de domaine (commande dnscmd /config /serverlevelplugindll).
- *Ce qu'il obtient :* Exécution de code en SYSTEM sur un DC, donc contrôle total du domaine.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que les DC sont à jour (CVE-2021-40469).
2. Retirer les membres de DnsAdmins et passer par la délégation standard.

**Vérification :** Get-ADGroupMember DnsAdmins ne renvoie rien.

### P-DNSDelegation

**Délégation explicite sur le service DNS**

*En bref :* Une délégation d'écriture sur l'objet DNS permettait historiquement une élévation de privilèges.

**Comprendre la faille**

- *Ce que c'est :* Des droits d'écriture ont été délégués explicitement sur l'objet du service DNS (MicrosoftDNS).
- *Comment un attaquant l'exploite :* Comme pour DnsAdmins, un compte avec ces droits pouvait faire charger une DLL par le service DNS du DC, ou modifier des enregistrements pour détourner le trafic.
- *Ce qu'il obtient :* Exécution de code sur un DC, ou interception du trafic de clients vers une fausse machine.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que les DC sont à jour (CVE-2021-40469).
2. Retirer la délégation d'écriture explicite sur CN=MicrosoftDNS.

**Vérification :** L'ACL de CN=MicrosoftDNS ne contient plus de délégation explicite non standard.

### P-DangerousExtendedRight

**Droits étendus dangereux délégués sur une OU**

*En bref :* Une délégation accorde des droits sensibles (réinitialisation de mot de passe, réplication…) sur une partie de l'annuaire ; mal ciblée, elle permet de prendre le contrôle de comptes.

**Comprendre la faille**

- *Ce que c'est :* Des droits étendus sensibles (réinitialiser un mot de passe, répliquer les secrets, écrire les membres d'un groupe…) ont été délégués sur une partie de l'annuaire.
- *Comment un attaquant l'exploite :* L'attaquant qui contrôle le compte délégataire réinitialise le mot de passe d'un compte cible ou utilise le droit de réplication pour extraire des secrets (DCSync).
- *Ce qu'il obtient :* Selon la portée de la délégation, il prend le contrôle d'utilisateurs, de serveurs ou du domaine entier.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Justifier chaque délégation listée ; supprimer celles sans justification.
2. Investiguer l'origine des délégations inconnues (possible trace de compromission).

**Vérification :** Relancer PingCastle ; les délégations restantes sont documentées.

### P-Delegated

**Comptes administrateurs délégables**

*En bref :* Un serveur configuré en délégation peut réutiliser l'identité d'un admin qui s'y connecte. Compromettre ce serveur revient alors à compromettre l'administrateur.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs n'ont pas l'option « Le compte est sensible et ne peut pas être délégué ».
- *Comment un attaquant l'exploite :* Quand l'administrateur se connecte à un serveur configuré en délégation, ce serveur peut réutiliser son identité ; l'attaquant qui contrôle ce serveur récupère ses tickets (Rubeus).
- *Ce qu'il obtient :* Compromettre un serveur ordinaire suffit pour agir comme l'administrateur sur tout le domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Cocher « Le compte est sensible et ne peut pas être délégué » sur tous les comptes administrateurs.

**Précautions :**

- Rare impact : une application qui aurait besoin de déléguer l'identité d'un admin cesserait de fonctionner.

**Vérification :** Les comptes admins ont le bit NOT_DELEGATED (0x100000) dans userAccountControl.

### P-DelegationDCa2d2

**Délégation contrainte vers un contrôleur de domaine**

*En bref :* Un compte autorisé à déléguer vers un service de DC peut s'authentifier sur le DC au nom de n'importe qui.

**Comprendre la faille**

- *Ce que c'est :* Un compte est autorisé, par délégation contrainte, à se présenter auprès d'un service d'un contrôleur de domaine au nom d'autres utilisateurs.
- *Comment un attaquant l'exploite :* L'attaquant qui contrôle ce compte demande un ticket pour le DC au nom d'un administrateur (S4U avec Rubeus ou getST.py), puis l'utilise pour accéder au DC.
- *Ce qu'il obtient :* Accès administrateur au contrôleur de domaine, donc au domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les SPN de DC de l'attribut msDS-AllowedToDelegateTo des comptes listés.

**Précautions :**

- Identifier l'application qui utilisait cette délégation et proposer une alternative.

**Vérification :** Aucun compte n'a de SPN de DC dans msDS-AllowedToDelegateTo.

### P-DelegationDCsourcedeleg

**Délégation basée sur les ressources (RBCD) configurée sur un DC**

*En bref :* Les comptes listés dans l'attribut RBCD d'un DC peuvent usurper n'importe quel utilisateur auprès de ce DC.

**Comprendre la faille**

- *Ce que c'est :* L'attribut de délégation basée sur les ressources (msDS-AllowedToActOnBehalfOfOtherIdentity) d'un contrôleur de domaine contient des comptes.
- *Comment un attaquant l'exploite :* L'attaquant qui contrôle un de ces comptes obtient un ticket vers le DC au nom de n'importe quel administrateur (attaque RBCD, avec Rubeus ou getST.py).
- *Ce qu'il obtient :* Accès administrateur au DC, donc prise de contrôle du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Vider msDS-AllowedToActOnBehalfOfOtherIdentity sur tous les DC.

**Précautions :**

- Une valeur inexpliquée est un indicateur de compromission ; investiguer.

**Vérification :** Get-ADComputer &lt;DC&gt; -Properties PrincipalsAllowedToDelegateToAccount renvoie vide.

### P-DelegationDCt2a4d

**Délégation avec transition de protocole vers un DC**

*En bref :* Avec la transition de protocole, un compte peut obtenir un ticket pour le DC au nom de n'importe qui, sans même son mot de passe.

**Comprendre la faille**

- *Ce que c'est :* Un compte a une délégation avec transition de protocole vers un contrôleur de domaine : il peut obtenir un ticket au nom de quelqu'un sans que cette personne s'authentifie.
- *Comment un attaquant l'exploite :* L'attaquant qui contrôle ce compte demande directement un ticket pour le DC au nom d'un administrateur (S4U2Self + S4U2Proxy).
- *Ce qu'il obtient :* Il devient administrateur du DC sans connaître aucun mot de passe d'administrateur.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les SPN de DC de msDS-AllowedToDelegateTo et désactiver TRUSTED_TO_AUTH_FOR_DELEGATION.

**Vérification :** Aucun compte n'a de SPN de DC dans msDS-AllowedToDelegateTo.

### P-DelegationEveryone

**Délégation accordée à tout le monde**

*En bref :* Une délégation d'administration est donnée à Everyone ou Authenticated Users : chaque utilisateur en hérite.

**Comprendre la faille**

- *Ce que c'est :* Une délégation de droits d'administration a été accordée à « Tout le monde » ou « Utilisateurs authentifiés ».
- *Comment un attaquant l'exploite :* Tout compte du domaine, même le moins privilégié, dispose de ces droits ; l'attaquant les utilise dès qu'il a un compte.
- *Ce qu'il obtient :* Selon les droits accordés, modification d'objets sensibles jusqu'à la prise du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remplacer le bénéficiaire de la délégation par un groupe ciblé.

**Vérification :** Relancer PingCastle ; la délégation n'apparaît plus.

### P-DelegationFileDeployed

**Fichiers déployés par GPO modifiables par tous**

*En bref :* Un utilisateur peut remplacer un fichier déployé par GPO (MSI, script) et faire exécuter son code sur tous les postes.

**Comprendre la faille**

- *Ce que c'est :* Des fichiers déployés par GPO (paquets MSI, scripts, exécutables) sont modifiables par des utilisateurs standards.
- *Comment un attaquant l'exploite :* L'attaquant remplace le fichier par une version piégée ; les machines le récupèrent et l'exécutent au prochain démarrage ou à la prochaine application des stratégies.
- *Ce qu'il obtient :* Exécution de code, souvent en SYSTEM, sur toutes les machines ciblées par la GPO.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture des groupes larges sur les fichiers et dossiers cités.

**Vérification :** icacls sur le fichier ne montre plus de droit (M) ou (F) pour Everyone / Domain Users.

### P-DelegationGPOData

**GPO modifiables par des utilisateurs standards**

*En bref :* Modifier une GPO permet d'exécuter du code sur toutes les machines où elle s'applique, y compris les DC.

**Comprendre la faille**

- *Ce que c'est :* Des GPO peuvent être modifiées par des utilisateurs qui ne sont pas administrateurs.
- *Comment un attaquant l'exploite :* L'attaquant ajoute à la GPO une tâche planifiée ou un script de démarrage (outils SharpGPOAbuse ou pyGPOAbuse).
- *Ce qu'il obtient :* Exécution de code en SYSTEM sur toutes les machines où s'applique la GPO, contrôleurs de domaine compris.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les permissions d'écriture des groupes larges sur l'objet GPO et son dossier SYSVOL.

**Vérification :** Get-GPPermission ne montre plus de GpoEdit pour des groupes larges.

### P-DelegationKeyAdmin

**Permissions erronées introduites par la préparation AD 2016 (Key Admins)**

*En bref :* Un bug de adprep donne au groupe Key Admins des droits trop larges sur la racine du domaine.

**Comprendre la faille**

- *Ce que c'est :* Un défaut de la préparation du domaine pour Windows Server 2016 (adprep) a donné au groupe « Administrateurs clés » des droits trop larges à la racine du domaine.
- *Comment un attaquant l'exploite :* Un membre de ce groupe, ou l'attaquant qui en contrôle un, peut écrire l'attribut msDS-KeyCredentialLink de comptes sensibles (attaque Shadow Credentials, avec Whisker ou pyWhisker).
- *Ce qu'il obtient :* Il s'authentifie à la place de ces comptes, y compris des contrôleurs de domaine.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Appliquer le correctif de permissions publié par Microsoft (MSRC) sur la racine du domaine.

**Vérification :** L'ACE Key Admins sur la racine est limitée à msDS-KeyCredentialLink.

### P-DelegationLoginScript

**Scripts de connexion modifiables par des utilisateurs standards**

*En bref :* Un utilisateur peut modifier un script exécuté à l'ouverture de session d'autres utilisateurs (y compris des admins).

**Comprendre la faille**

- *Ce que c'est :* Des scripts exécutés à l'ouverture de session sont modifiables par des utilisateurs standards.
- *Comment un attaquant l'exploite :* L'attaquant ajoute ses commandes dans le script ; elles s'exécutent à la prochaine connexion de chaque utilisateur concerné, administrateurs compris.
- *Ce qu'il obtient :* Il prend la main sur les sessions des autres utilisateurs, et sur un administrateur dès que celui-ci se connecte.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture des groupes larges sur les scripts et leurs dossiers.

**Vérification :** icacls ne montre plus d'écriture pour des groupes larges.

### P-DisplaySpecifier

**Display Specifiers personnalisés hors SYSVOL**

*En bref :* Des scripts lancés par les consoles d'administration sont stockés à un emplacement modifiable ; un admin peut exécuter un code piégé.

**Comprendre la faille**

- *Ce que c'est :* Des « Display Specifiers » personnalisés font lancer par les consoles d'administration un programme stocké hors de SYSVOL, à un emplacement modifiable.
- *Comment un attaquant l'exploite :* L'attaquant remplace ce programme ; il s'exécute dès qu'un administrateur ouvre le menu concerné dans la console « Utilisateurs et ordinateurs Active Directory ».
- *Ce qu'il obtient :* Exécution de code avec les droits de l'administrateur.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Déplacer les scripts dans SYSVOL et sécuriser leurs permissions.
2. Mettre à jour les Display Specifiers pour pointer vers le nouvel emplacement.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### P-DsHeuristicsAdminSDExMask

**Protection AdminSDHolder désactivée pour certains groupes**

*En bref :* Des groupes d'opérateurs ne sont plus protégés ; leurs permissions peuvent être modifiées discrètement.

**Comprendre la faille**

- *Ce que c'est :* L'attribut dSHeuristics exclut certains groupes d'opérateurs (Account, Server, Print, Backup Operators) de la protection AdminSDHolder.
- *Comment un attaquant l'exploite :* Les permissions de ces groupes et de leurs membres ne sont plus rétablies automatiquement : un attaquant peut s'y donner des droits qui resteront en place.
- *Ce qu'il obtient :* Il prend le contrôle de groupes qui ont, indirectement, les moyens d'administrer les DC.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 16e caractère de dSHeuristics.

**Vérification :** Le 16e caractère de dSHeuristics vaut 0.

### P-DsHeuristicsDoListObject

**Mode DoListObject activé**

*En bref :* Information : ce mode change la manière dont les droits de lecture sont évalués ; mal maîtrisé, il complique la sécurité.

**Comprendre la faille**

- *Ce que c'est :* Le mode « DoListObject » est activé : AD utilise une autre manière, rarement utilisée, de vérifier qui peut voir les objets.
- *Comment un attaquant l'exploite :* Pas d'attaque directe : le risque est qu'une permission mal comprise rende visibles, ou au contraire masque, des objets sensibles.
- *Ce qu'il obtient :* Des erreurs de configuration plus difficiles à détecter lors des revues de droits.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Si ce mode n'est pas voulu, remettre à 0 le 3e caractère de dSHeuristics.

**Vérification :** Le 3e caractère de dSHeuristics vaut 0.

### P-ExchangeAdminSDHolder

**Exchange a modifié l'AdminSDHolder**

*En bref :* Les objets Exchange ont des droits sur tous les comptes protégés (admins) via l'AdminSDHolder.

**Comprendre la faille**

- *Ce que c'est :* L'installation d'Exchange a ajouté des droits sur l'AdminSDHolder, le modèle de permissions recopié sur tous les comptes administrateurs.
- *Comment un attaquant l'exploite :* Les groupes Exchange obtiennent ainsi des droits sur les comptes d'administrateurs ; l'attaquant qui compromet un serveur Exchange les utilise pour les modifier.
- *Ce qu'il obtient :* Prise de contrôle des comptes administrateurs depuis un serveur Exchange compromis.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer les ACE Exchange de l'objet AdminSDHolder après étude d'impact.

**Vérification :** L'ACL de CN=AdminSDHolder ne contient plus d'ACE Exchange.

### P-ExchangePrivEsc

**Élévation de privilèges introduite par Exchange**

*En bref :* Le groupe « Exchange Windows Permissions » peut modifier les permissions de la racine du domaine et se donner les droits de réplication (DCSync).

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Exchange Windows Permissions » peut modifier les permissions de la racine du domaine.
- *Comment un attaquant l'exploite :* L'attaquant qui compromet Exchange, ou relaie son authentification (PrivExchange avec ntlmrelayx), se donne les droits de réplication.
- *Ce qu'il obtient :* Il extrait tous les mots de passe du domaine par DCSync.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Passer l'ACE WriteDACL d'Exchange Windows Permissions en « Inherit Only » (script Fix-DomainObjectDACL.ps1 de Microsoft).
2. Appliquer les dernières mises à jour cumulatives d'Exchange.

**Vérification :** L'ACE n'est plus effective sur l'objet racine du domaine.

### P-Inactive

**Comptes administrateurs inactifs**

*En bref :* Un compte admin inutilisé n'est surveillé par personne ; s'il est compromis, personne ne le remarquera.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs ne sont plus utilisés depuis longtemps mais restent actifs.
- *Comment un attaquant l'exploite :* L'attaquant cible ces comptes (mot de passe ancien, fuité ou deviné) ; leur utilisation ne surprend personne puisque personne ne les suit.
- *Ce qu'il obtient :* Accès administrateur discret au domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les comptes inactifs des groupes privilégiés.
2. Désactiver les comptes administrateurs inutilisés.

**Vérification :** Aucun compte membre d'un groupe privilégié sans connexion depuis plus de 90 jours.

### P-Kerberoasting

**Comptes administrateurs vulnérables au Kerberoasting**

*En bref :* Tout utilisateur peut demander un ticket pour un compte possédant un SPN et casser son mot de passe hors ligne. Si ce compte est administrateur, c'est le domaine entier qui tombe.

**Comprendre la faille**

- *Ce que c'est :* Des comptes administrateurs ont un SPN (nom de service) : n'importe qui peut demander un ticket chiffré avec leur mot de passe.
- *Comment un attaquant l'exploite :* Avec un simple compte utilisateur, l'attaquant demande le ticket (Rubeus ou GetUserSPNs.py) et casse le mot de passe hors ligne avec hashcat, sans aucun verrouillage.
- *Ce qu'il obtient :* Si le mot de passe est faible, l'attaquant devient directement administrateur du domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Compte de service - le retirer des groupes privilégiés et lui donner un mot de passe de 25+ caractères (ou passer en gMSA).
2. Compte humain - supprimer le SPN inutile.

**Précautions :**

- Vérifier les services qui utilisent le SPN avant de le supprimer.

**Vérification :** Aucun membre de groupe privilégié n'a d'attribut servicePrincipalName.

### P-LoginDCEveryone

**Ouverture de session sur les DC autorisée à tous**

*En bref :* N'importe quel utilisateur peut ouvrir une session sur un DC, première étape pour l'attaquer localement.

**Comprendre la faille**

- *Ce que c'est :* Une GPO autorise tous les utilisateurs à ouvrir une session sur les contrôleurs de domaine, localement ou en Bureau à distance.
- *Comment un attaquant l'exploite :* L'attaquant se connecte directement au DC avec un compte ordinaire et y cherche une faille d'élévation de privilèges locale.
- *Ce qu'il obtient :* Une seule élévation locale réussie sur un DC donne le domaine entier.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer Everyone, Authenticated Users, Domain Users et Domain Computers des droits « Ouvrir une session localement » et « via les services Bureau à distance » sur les DC.

**Vérification :** secedit /export sur un DC - SeInteractiveLogonRight ne contient que des groupes d'administration.

### P-LogonDenied

**Pas d'isolation des comptes administrateurs (tiering)**

*En bref :* Les admins du domaine peuvent se connecter sur des postes de travail ; leur mot de passe peut y être volé (mimikatz).

**Comprendre la faille**

- *Ce que c'est :* Rien n'empêche les administrateurs du domaine d'ouvrir une session sur des postes de travail ou des serveurs ordinaires : il n'y a pas de cloisonnement par niveaux (tiering).
- *Comment un attaquant l'exploite :* L'attaquant compromet un poste, attend qu'un administrateur s'y connecte, puis récupère ses identifiants en mémoire avec Mimikatz.
- *Ce qu'il obtient :* Le vol d'un seul poste peut mener à la prise de tout le domaine.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Créer une GPO sur les OU postes et serveurs qui refuse l'ouverture de session (locale et RDP) aux groupes Domain Admins et Administrators.

**Précautions :**

- Les admins doivent disposer d'un compte séparé pour l'administration des postes avant activation.

**Vérification :** SeDenyInteractiveLogonRight contient Domain Admins sur les postes.

### P-OperatorsEmpty

**Groupes d'opérateurs non vides**

*En bref :* Les groupes Account/Server/Backup/Print Operators ont des droits indirects permettant de prendre le contrôle du domaine.

**Comprendre la faille**

- *Ce que c'est :* Les groupes Opérateurs de compte, de serveur, de sauvegarde ou d'impression contiennent des membres.
- *Comment un attaquant l'exploite :* Ces groupes ont des droits indirects puissants : se connecter aux DC, sauvegarder la base AD (NTDS.dit), modifier des comptes ou charger des pilotes.
- *Ce qu'il obtient :* Un membre compromis peut extraire tous les mots de passe ou exécuter du code sur un DC.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider les groupes d'opérateurs et remplacer par une délégation fine sur les OU.

**Vérification :** Get-ADGroupMember sur chaque groupe d'opérateurs ne renvoie rien.

### P-PrivilegeEveryone

**Privilèges dangereux accordés à tout le monde par GPO**

*En bref :* Des privilèges comme SeDebug ou SeBackup permettent d'extraire des mots de passe ou de lire n'importe quel fichier.

**Comprendre la faille**

- *Ce que c'est :* Une GPO accorde à tous les utilisateurs des privilèges dangereux (SeDebugPrivilege, SeBackupPrivilege, SeImpersonatePrivilege…).
- *Comment un attaquant l'exploite :* Ces privilèges permettent de lire la mémoire de LSASS (Mimikatz), de copier n'importe quel fichier (base SAM, NTDS.dit) ou d'usurper un compte système (attaques « Potato »).
- *Ce qu'il obtient :* Tout utilisateur devient administrateur des machines concernées et peut voler les identifiants qui s'y trouvent.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le privilège cité aux groupes larges dans la GPO concernée.

**Vérification :** Le privilège n'est plus accordé à Everyone, Authenticated Users, Domain Users ou Domain Computers.

### P-ProtectedUsers

**Comptes privilégiés hors du groupe Protected Users**

*En bref :* Protected Users empêche le cache des identifiants, NTLM et la délégation ; sans lui, les mots de passe admins sont plus faciles à voler.

**Comprendre la faille**

- *Ce que c'est :* Des comptes privilégiés ne sont pas membres du groupe Protected Users, qui bloque NTLM, la délégation et la mise en cache des identifiants.
- *Comment un attaquant l'exploite :* Leurs identifiants restent en mémoire sur les machines où ils se connectent et peuvent être réutilisés (pass-the-hash, vol de ticket avec Mimikatz).
- *Ce qu'il obtient :* Le vol des identifiants d'un administrateur reste beaucoup plus facile.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Ajouter d'abord un seul compte admin de test et vérifier ses usages pendant quelques jours.
2. Ajouter ensuite les autres comptes administrateurs humains (jamais les comptes de service).

**Précautions :**

- Plus de NTLM, plus de DES/RC4, pas de cache hors ligne ; garder un compte admin « bris de glace » hors du groupe.

**Vérification :** Les admins humains apparaissent dans Get-ADGroupMember "$((Get-ADDomain).DomainSID)-525" (Protected Users).

**À traiter après :** P-Delegated

### P-RODCAdminRevealed

**Secrets d'administrateurs présents sur un RODC**

*En bref :* Un contrôleur en lecture seule (souvent en site distant) détient le mot de passe d'un admin ; le voler suffit à compromettre le domaine.

**Comprendre la faille**

- *Ce que c'est :* Le mot de passe d'un administrateur est stocké sur un contrôleur en lecture seule (RODC), souvent placé dans un site moins protégé.
- *Comment un attaquant l'exploite :* L'attaquant qui accède au RODC (vol physique, compromission locale) extrait les secrets qu'il contient.
- *Ce qu'il obtient :* Il obtient le mot de passe d'un administrateur du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Réinitialiser le mot de passe des administrateurs dont les secrets ont été répliqués.
2. Empêcher leur réplication future (P-RODCNeverReveal).

**Vérification :** msDS-RevealedList du RODC ne contient plus d'administrateurs.

### P-RODCAllowedGroup

**Groupe « Allowed RODC Password Replication Group » non vide**

*En bref :* Les membres de ce groupe voient leurs secrets copiés sur tous les RODC.

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Groupe de réplication dont le mot de passe RODC est autorisé » contient des membres.
- *Comment un attaquant l'exploite :* Les mots de passe de ces membres sont copiés sur tous les RODC ; l'attaquant qui compromet un seul RODC les récupère.
- *Ce qu'il obtient :* Vol des comptes concernés, et du domaine si l'un d'eux est privilégié.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider le groupe et utiliser des groupes dédiés par RODC.

**Vérification :** Le groupe est vide.

### P-RODCDeniedGroup

**Membres par défaut manquants dans « Denied RODC Password Replication Group »**

*En bref :* Des comptes sensibles risquent de voir leurs secrets copiés sur les RODC.

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Groupe de réplication dont le mot de passe RODC est refusé » ne contient plus tous ses membres par défaut (groupes d'administration, krbtgt…).
- *Comment un attaquant l'exploite :* Les secrets de comptes sensibles peuvent alors être copiés sur un RODC, où l'attaquant les récupère.
- *Ce qu'il obtient :* Vol de comptes privilégiés à partir d'un RODC compromis.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Réajouter les membres par défaut manquants (Domain Admins, Enterprise Admins, Schema Admins, Cert Publishers, krbtgt…).

**Vérification :** Le groupe contient tous ses membres par défaut.

### P-RODCKrbtgtOrphan

**Comptes krbtgt de RODC orphelins**

*En bref :* Des comptes krbtgt de RODC supprimés restent dans l'annuaire avec un secret encore valide.

**Comprendre la faille**

- *Ce que c'est :* Des comptes krbtgt de RODC supprimés sont restés dans l'annuaire avec un secret encore valide.
- *Comment un attaquant l'exploite :* L'attaquant qui possède ce secret (récupéré sur l'ancien RODC) peut encore forger des tickets Kerberos.
- *Ce qu'il obtient :* Accès persistant au domaine à partir d'un serveur qui n'existe plus.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que le RODC associé a bien été décommissionné (Get-ADDomainController -Filter {IsReadOnly -eq $true}).
2. Supprimer le compte krbtgt_XXXXX orphelin.

**Vérification :** Chaque compte krbtgt_* est rattaché à un RODC existant.

### P-RODCNeverReveal

**Protection « ne jamais révéler » incomplète sur les RODC**

*En bref :* Des groupes privilégiés pourraient voir leurs secrets répliqués sur un RODC.

**Comprendre la faille**

- *Ce que c'est :* La liste des comptes dont le secret ne doit jamais être copié sur les RODC ne contient pas tous les groupes privilégiés.
- *Comment un attaquant l'exploite :* Un administrateur qui se connecte via un RODC peut voir son secret mis en cache sur ce serveur, où l'attaquant le récupère.
- *Ce qu'il obtient :* Vol d'un compte administrateur à partir d'un RODC compromis.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Ajouter Administrators, Server/Account/Backup Operators et Denied RODC Password Replication Group à msDS-NeverRevealGroup.

**Vérification :** msDS-NeverRevealGroup de chaque RODC contient les groupes attendus.

### P-RODCRevealOnDemand

**Groupe privilégié autorisé à être révélé sur un RODC**

*En bref :* Les secrets d'un groupe privilégié peuvent être copiés sur un RODC, souvent moins protégé physiquement.

**Comprendre la faille**

- *Ce que c'est :* Un groupe privilégié est autorisé à voir ses secrets copiés sur un RODC.
- *Comment un attaquant l'exploite :* Les mots de passe de ce groupe se retrouvent sur un serveur souvent placé dans un site distant et moins surveillé ; l'attaquant les y récupère.
- *Ce qu'il obtient :* Vol de comptes privilégiés, voire du domaine entier.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le groupe ou l'utilisateur privilégié de msDS-RevealOnDemandGroup.

**Vérification :** msDS-RevealOnDemandGroup ne contient plus de compte privilégié.

### P-RODCSYSVOLWrite

**RODC disposant d'un accès en écriture à SYSVOL**

*En bref :* Un RODC compromis pourrait modifier les GPO répliquées vers tout le domaine.

**Comprendre la faille**

- *Ce que c'est :* Un contrôleur en lecture seule (RODC) a des droits d'écriture sur SYSVOL.
- *Comment un attaquant l'exploite :* L'attaquant qui compromet ce RODC modifie les GPO ou les scripts stockés dans SYSVOL, qui se répliquent vers tous les DC.
- *Ce qu'il obtient :* Exécution de code sur toutes les machines du domaine à partir d'un serveur censé être en lecture seule.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Passer msDFSR-ReadOnly à TRUE sur CN=Domain System Volume du RODC.

**Vérification :** msDFSR-ReadOnly vaut TRUE.

### P-RecoveryModeUnprotected

**Ouverture de session automatique en console de récupération**

*En bref :* Quiconque a un accès physique peut démarrer en mode récupération et obtenir les droits administrateur sans mot de passe.

**Comprendre la faille**

- *Ce que c'est :* La console de récupération de Windows permet d'ouvrir une session administrateur automatiquement, sans mot de passe.
- *Comment un attaquant l'exploite :* Quiconque a un accès physique (ou à la console d'une VM) redémarre la machine en mode récupération et obtient les droits administrateur.
- *Ce qu'il obtient :* Sur un DC, il copie la base AD et récupère tous les mots de passe du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver « Console de récupération - autoriser l'ouverture de session d'administration automatique ».

**Vérification :** SecurityLevel = 0 dans HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Setup\\RecoveryConsole.

### P-RecycleBin

**Corbeille Active Directory non activée**

*En bref :* Une suppression accidentelle ou malveillante d'objets (OU entière) ne peut pas être annulée simplement.

**Comprendre la faille**

- *Ce que c'est :* La corbeille Active Directory n'est pas activée.
- *Comment un attaquant l'exploite :* Ce n'est pas une faille directe : un attaquant, ou une erreur, qui supprime des OU ou des comptes provoque des dégâts qu'on ne peut pas annuler simplement.
- *Ce qu'il obtient :* La restauration demande une remise en état depuis une sauvegarde, avec coupure de service et risque de perte.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vérifier le niveau fonctionnel de forêt (2008 R2 minimum).
2. Activer la corbeille avec Enable-ADOptionalFeature 'Recycle Bin Feature'.

**Précautions :**

- Opération irréversible (mais sans risque pour la production).

**Vérification :** (Get-ADOptionalFeature 'Recycle Bin Feature').EnabledScopes n'est pas vide.

### P-SchemaAdmin

**Groupe Schema Admins non vide**

*En bref :* Une modification du schéma est irréversible et peut obliger à reconstruire la forêt ; ce droit doit être vide par défaut.

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Administrateurs du schéma » contient des membres, alors qu'il devrait être vide en dehors des modifications ponctuelles du schéma.
- *Comment un attaquant l'exploite :* L'attaquant qui compromet un membre modifie le schéma, par exemple les permissions par défaut des nouveaux objets, pour se donner des droits durables.
- *Ce qu'il obtient :* Modifications irréversibles de toute la forêt, qui peuvent obliger à la reconstruire.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer tous les membres de Schema Admins ; ne les ajouter que temporairement lors d'une extension de schéma.

**Vérification :** Get-ADGroupMember "$((Get-ADForest).RootDomain \| Get-ADDomain \| % DomainSID)-518" (Administrateurs du schéma) ne renvoie rien.

### P-ServiceDomainAdmin

**Comptes à mot de passe non expirant parmi les administrateurs du domaine**

*En bref :* Un compte de service admin dont le mot de passe ne change jamais est une cible de choix ; s'il fuit, l'accès est permanent.

**Comprendre la faille**

- *Ce que c'est :* Des comptes membres des Admins du domaine ont un mot de passe qui n'expire jamais ; ce sont souvent des comptes de service.
- *Comment un attaquant l'exploite :* Le mot de passe est stocké dans des fichiers de configuration ou des tâches planifiées, et souvent attaquable par Kerberoasting ; une fois trouvé, il reste valable indéfiniment.
- *Ce qu'il obtient :* Accès administrateur permanent au domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer les comptes de service du groupe Domain Admins et leur donner seulement les droits nécessaires.
2. Remplacer par des gMSA (rotation automatique du mot de passe).

**Précautions :**

- Identifier les services et tâches planifiées qui utilisent ces comptes avant de retirer les droits.

**Vérification :** Aucun membre de Domain Admins n'a PasswordNeverExpires à True.

### P-TrustedCredManAccessPrivilege

**Privilège « Accéder au gestionnaire d'informations d'identification » accordé**

*En bref :* Ce privilège permet de lire les identifiants enregistrés des utilisateurs.

**Comprendre la faille**

- *Ce que c'est :* Le privilège « Accéder au gestionnaire d'informations d'identification en tant qu'appelant de confiance » est accordé à des comptes.
- *Comment un attaquant l'exploite :* Il permet de sauvegarder et lire les identifiants enregistrés par les utilisateurs dans le gestionnaire d'identifiants Windows.
- *Ce qu'il obtient :* Vol des mots de passe enregistrés (partages, Bureau à distance, sites internes) des autres utilisateurs.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer l'attribution SeTrustedCredManAccessPrivilege dans la GPO citée.

**Vérification :** SeTrustedCredManAccessPrivilege n'est plus attribué.

### P-UnconstrainedDelegation

**Délégation Kerberos non contrainte**

*En bref :* Un serveur en délégation non contrainte garde en mémoire les tickets de tous ceux qui s'y connectent, y compris les admins et les DC. Le compromettre donne le domaine.

**Comprendre la faille**

- *Ce que c'est :* Des serveurs ont la délégation Kerberos non contrainte : ils reçoivent et gardent en mémoire le ticket complet (TGT) de chaque utilisateur qui s'y connecte.
- *Comment un attaquant l'exploite :* L'attaquant compromet un de ces serveurs, puis force un contrôleur de domaine à s'y connecter (PrinterBug ou PetitPotam) et récupère son ticket avec Rubeus.
- *Ce qu'il obtient :* Avec le ticket du DC, il extrait tous les mots de passe du domaine (DCSync).

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Identifier les services qui ont réellement besoin de délégation.
2. Retirer TrustedForDelegation et, si besoin, configurer une délégation contrainte vers les seuls services utiles.

**Précautions :**

- Une application web à double saut (IIS vers SQL) peut cesser de fonctionner sans délégation contrainte de remplacement.

**Vérification :** Get-ADComputer -Filter {TrustedForDelegation -eq $true} ne renvoie que des DC.

### P-UnkownDelegation

**Délégation vers un compte qui n'existe plus**

*En bref :* Une délégation pointe vers un SID inconnu ; si un attaquant recrée ou réutilise ce SID (migration), il hérite des droits.

**Comprendre la faille**

- *Ce que c'est :* Une délégation de droits pointe vers un SID inconnu : le compte ou le groupe a été supprimé mais ses droits sont restés.
- *Comment un attaquant l'exploite :* Si un compte retrouve ce SID (migration avec SIDHistory, restauration d'objet), il récupère automatiquement ces droits.
- *Ce qu'il obtient :* Des droits d'administration peuvent réapparaître sur un compte inattendu.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Supprimer les ACE dont le bénéficiaire est un SID non résolu.

**Vérification :** Relancer PingCastle ; la délégation n'apparaît plus.

### P-UnprotectedOU

**OU non protégées contre la suppression accidentelle**

*En bref :* Une mauvaise manipulation peut supprimer d'un coup une OU avec tous ses utilisateurs et ordinateurs.

**Comprendre la faille**

- *Ce que c'est :* Des unités d'organisation ne sont pas protégées contre la suppression accidentelle.
- *Comment un attaquant l'exploite :* Pas d'attaque directe : une fausse manipulation, ou un attaquant, supprime d'un clic une OU entière avec tous ses comptes.
- *Ce qu'il obtient :* Perte de comptes et d'ordinateurs, interruption de service, restauration longue.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Activer « Protéger l'objet des suppressions accidentelles » sur toutes les OU.

**Vérification :** Get-ADOrganizationalUnit -Filter * -Properties ProtectedFromAccidentalDeletion \| Where {-not $_.ProtectedFromAccidentalDeletion} ne renvoie rien.

## Relations d'approbation (12 règles)

| Règle | Titre | Gravité | Impact | Mode | Semaine |
|---|---|---|---|---|---|
| [`S-Domain$$$`](#s-domain) | Groupe d'audit de migration (DOMAINE$$$) présent | Moyenne | Faible | Procédure guidée | Semaine 2 |
| [`T-AlgsAES`](#t-algsaes) | Chiffrement AES non activé sur une relation d'approbation | Faible | Modéré | Correction assistée | Semaine 4 |
| [`T-AzureADSSO`](#t-azureadsso) | Mot de passe du compte AZUREADSSOACC (SSO Entra ID) jamais renouvelé | Haute | Faible | Procédure guidée | Semaine 1 |
| [`T-Downlevel`](#t-downlevel) | Relation d'approbation compatible NT4 | Haute | Élevé | Procédure guidée | Semaine 3 |
| [`T-FileDeployedOutOfDomain`](#t-filedeployedoutofdomain) | Fichiers déployés par GPO stockés dans un domaine approuvé | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`T-Inactive`](#t-inactive) | Relation d'approbation inactive | Haute | Faible | Correction assistée | Semaine 1 |
| [`T-SIDFiltering`](#t-sidfiltering) | Filtrage des SID désactivé sur une relation d'approbation | Critique | Modéré | Correction assistée | Semaine 1 |
| [`T-SIDHistoryDangerous`](#t-sidhistorydangerous) | SID dangereux stockés dans un SIDHistory | Critique | Faible | Correction assistée | Semaine 1 |
| [`T-SIDHistorySameDomain`](#t-sidhistorysamedomain) | SIDHistory pointant vers un compte du même domaine | Critique | Faible | Correction assistée | Semaine 1 |
| [`T-SIDHistoryUnknownDomain`](#t-sidhistoryunknowndomain) | SIDHistory provenant d'un domaine qui n'existe plus | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`T-ScriptOutOfDomain`](#t-scriptoutofdomain) | Scripts de connexion stockés dans un domaine approuvé | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`T-TGTDelegation`](#t-tgtdelegation) | Délégation de TGT autorisée sur une approbation de forêt | Haute | Modéré | Correction assistée | Semaine 2 |

### S-Domain$$$

**Groupe d'audit de migration (DOMAINE$$$) présent**

*En bref :* Ce groupe active la création de SIDHistory, utilisée lors des migrations… et par les attaquants pour se donner des droits cachés.

**Comprendre la faille**

- *Ce que c'est :* Un groupe nommé DOMAINE$$$ existe : il active l'audit de migration et autorise l'écriture de SIDHistory, utilisée lors des migrations de domaines.
- *Comment un attaquant l'exploite :* Un attaquant qui contrôle le domaine s'en sert pour ajouter le SID d'un groupe d'administration dans le SIDHistory d'un compte qu'il contrôle.
- *Ce qu'il obtient :* Le compte a des droits d'administrateur invisibles dans les groupes (persistance).

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Si aucune migration n'est en cours, supprimer le groupe (requête (sAMAccountName=*$$$)).

**Vérification :** Get-ADGroup -LDAPFilter "(sAMAccountName=*$$$)" ne renvoie rien.

### T-AlgsAES

**Chiffrement AES non activé sur une relation d'approbation**

*En bref :* Les tickets inter-domaines utilisent RC4, plus faible ; Microsoft retire progressivement RC4.

**Comprendre la faille**

- *Ce que c'est :* Une relation d'approbation n'a pas le chiffrement AES activé : les tickets entre domaines utilisent RC4.
- *Comment un attaquant l'exploite :* Les tickets RC4 sont plus faciles à casser ou à forger ; une approbation RC4 facilite aussi l'attaque par « ticket inter-domaine ».
- *Ce qu'il obtient :* Affaiblissement des échanges entre domaines ; la relation risque aussi de cesser de fonctionner quand RC4 sera désactivé.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Activer AES en conservant RC4 pendant la transition (ksetup /setenctypeattr &lt;trust&gt; RC4-HMAC-MD5 AES128-CTS-HMAC-SHA1-96 AES256-CTS-HMAC-SHA1-96).

**Précautions :**

- Cocher seulement « supporte AES » désactive RC4 : risque de coupure si l'autre domaine n'est pas prêt.

**Vérification :** msDS-SupportedEncryptionTypes de l'objet trust contient AES.

### T-AzureADSSO

**Mot de passe du compte AZUREADSSOACC (SSO Entra ID) jamais renouvelé**

*En bref :* Avec ce secret, un attaquant peut forger des tickets Kerberos pour se connecter au cloud Microsoft au nom de n'importe quel utilisateur.

**Comprendre la faille**

- *Ce que c'est :* Le compte AZUREADSSOACC, utilisé pour l'authentification unique vers Microsoft Entra ID (Azure AD), n'a pas changé de mot de passe depuis longtemps.
- *Comment un attaquant l'exploite :* L'attaquant qui récupère son secret (DCSync) forge des tickets Kerberos (Silver Ticket) acceptés par Entra ID pour n'importe quel utilisateur.
- *Ce qu'il obtient :* Il se connecte à Microsoft 365 et aux applications cloud au nom de n'importe qui, administrateurs compris.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Renouveler la clé de déchiffrement Kerberos du SSO transparent (Update-AzureADSSOForest) depuis le serveur Entra Connect.
2. Planifier ce renouvellement tous les 30 jours.

**Vérification :** pwdLastSet de AZUREADSSOACC a moins de 30 jours.

### T-Downlevel

**Relation d'approbation compatible NT4**

*En bref :* Une approbation au format NT4 n'a pas les protections modernes et utilise des protocoles faibles.

**Comprendre la faille**

- *Ce que c'est :* Une relation d'approbation utilise l'ancien format compatible Windows NT4.
- *Comment un attaquant l'exploite :* Ces approbations reposent sur NTLM et ne bénéficient pas des protections modernes (filtrage, Kerberos).
- *Ce qu'il obtient :* Interception et relais d'authentifications entre domaines plus faciles.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 3

**Actions :**

1. Si le domaine distant n'est pas un NT4, supprimer et recréer l'approbation au format moderne.

**Précautions :**

- Coordination obligatoire avec l'administrateur du domaine distant ; coupure temporaire des accès inter-domaines.

**Vérification :** Get-ADTrust ne liste plus d'approbation de type Downlevel.

### T-FileDeployedOutOfDomain

**Fichiers déployés par GPO stockés dans un domaine approuvé**

*En bref :* Si l'autre domaine est compromis, l'attaquant modifie le fichier et prend le contrôle de vos machines.

**Comprendre la faille**

- *Ce que c'est :* Des GPO de votre domaine déploient des fichiers (MSI, exécutables) stockés sur un serveur d'un autre domaine.
- *Comment un attaquant l'exploite :* L'attaquant qui compromet l'autre domaine remplace ces fichiers par des versions piégées.
- *Ce qu'il obtient :* Ses programmes s'exécutent sur vos machines : il passe d'un domaine à l'autre.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Copier les fichiers sur un partage du domaine et mettre à jour la GPO.

**Vérification :** Plus aucun chemin de déploiement ne pointe vers un autre domaine.

### T-Inactive

**Relation d'approbation inactive**

*En bref :* Une approbation vers un domaine disparu reste une porte dérobée potentielle (son secret permet de forger des tickets).

**Comprendre la faille**

- *Ce que c'est :* Une relation d'approbation pointe vers un domaine qui n'est plus actif.
- *Comment un attaquant l'exploite :* Le secret de l'approbation reste valide ; quiconque l'a récupéré, ou recrée un domaine portant le même nom, peut forger des tickets acceptés par votre domaine.
- *Ce qu'il obtient :* Une porte d'entrée oubliée vers vos ressources.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Vérifier que le domaine distant n'existe plus (ou n'est plus joignable volontairement).
2. Supprimer l'approbation (Remove-ADTrust / netdom trust /remove).

**Vérification :** Get-ADTrust ne liste plus le domaine concerné.

### T-SIDFiltering

**Filtrage des SID désactivé sur une relation d'approbation**

*En bref :* Sans filtrage des SID, un administrateur (ou un attaquant) du domaine approuvé peut se donner les droits d'administrateur de votre domaine. La compromission est immédiate.

**Comprendre la faille**

- *Ce que c'est :* Le filtrage des SID est désactivé sur une relation d'approbation : votre domaine accepte tous les SID présentés par le domaine approuvé, y compris ceux de vos propres groupes d'administration.
- *Comment un attaquant l'exploite :* Un administrateur, ou un attaquant, du domaine approuvé forge un ticket contenant le SID de vos Admins du domaine dans SIDHistory (Golden Ticket inter-domaine avec Mimikatz).
- *Ce qu'il obtient :* Il devient immédiatement administrateur de votre domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Terminer les migrations en cours.
2. Activer la quarantaine (domaine) ou le filtrage des SID (forêt) avec netdom.

**Précautions :**

- Les comptes migrés qui dépendent encore du SIDHistory perdront leurs accès inter-domaines.

**Vérification :** netdom trust &lt;domaine&gt; /domain:&lt;distant&gt; /quarantine renvoie « SID filtering is enabled ».

### T-SIDHistoryDangerous

**SID dangereux stockés dans un SIDHistory**

*En bref :* Un compte porte dans son SIDHistory le SID d'un groupe d'administration : il est admin sans apparaître dans le groupe.

**Comprendre la faille**

- *Ce que c'est :* Le SIDHistory de certains comptes contient le SID d'un groupe d'administration.
- *Comment un attaquant l'exploite :* Le compte a les droits du groupe sans en être membre ; c'est la trace typique d'une porte dérobée posée par un attaquant (Mimikatz « sid::add », DCShadow).
- *Ce qu'il obtient :* Un accès administrateur caché qui survit aux revues des groupes.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Investiguer immédiatement (indicateur fort de compromission).
2. Supprimer la valeur SIDHistory dangereuse des objets listés.

**Vérification :** Plus aucun objet avec un SID privilégié dans sIDHistory.

### T-SIDHistorySameDomain

**SIDHistory pointant vers un compte du même domaine**

*En bref :* Cas quasi impossible légitimement - c'est généralement une porte dérobée posée par un attaquant.

**Comprendre la faille**

- *Ce que c'est :* Le SIDHistory de certains comptes contient un SID de votre propre domaine, ce qui n'arrive pas lors d'une migration normale.
- *Comment un attaquant l'exploite :* C'est généralement une porte dérobée : l'attaquant a donné à un compte les droits d'un autre compte du même domaine, souvent privilégié.
- *Ce qu'il obtient :* Droits cachés, et probable signe d'une compromission passée.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Traiter comme un incident de sécurité - investiguer, puis supprimer la valeur SIDHistory.

**Vérification :** Plus aucun SIDHistory contenant le SID du domaine local.

### T-SIDHistoryUnknownDomain

**SIDHistory provenant d'un domaine qui n'existe plus**

*En bref :* Des comptes migrés gardent des droits d'un ancien domaine ; ils peuvent être réutilisés de façon malveillante.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont un SIDHistory provenant d'un domaine qui n'existe plus.
- *Comment un attaquant l'exploite :* Ces SID restent présents dans les tickets des comptes ; un attaquant qui recrée un domaine avec le même SID ou exploite une approbation peut les réutiliser.
- *Ce qu'il obtient :* Des droits hérités d'une ancienne migration restent exploitables.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Réécrire les permissions avec les nouveaux SID puis supprimer le SIDHistory.

**Précautions :**

- Suppression irréversible ; des accès anciens peuvent être perdus.

**Vérification :** Plus aucun SIDHistory issu de domaines inconnus.

### T-ScriptOutOfDomain

**Scripts de connexion stockés dans un domaine approuvé**

*En bref :* Si l'autre domaine est compromis, l'attaquant modifie le script exécuté par vos utilisateurs à la connexion.

**Comprendre la faille**

- *Ce que c'est :* Des scripts de connexion utilisés par vos comptes sont stockés sur un serveur d'un autre domaine.
- *Comment un attaquant l'exploite :* L'attaquant qui compromet l'autre domaine modifie ces scripts.
- *Ce qu'il obtient :* Son code s'exécute à l'ouverture de session de vos utilisateurs, administrateurs compris.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Copier les scripts dans le NETLOGON du domaine et mettre à jour les comptes / GPO.

**Vérification :** Plus aucun script de connexion pointant vers un autre domaine.

### T-TGTDelegation

**Délégation de TGT autorisée sur une approbation de forêt**

*En bref :* Une forêt approuvée compromise peut récupérer des tickets de vos administrateurs et prendre le contrôle de votre forêt.

**Comprendre la faille**

- *Ce que c'est :* La délégation de tickets (TGT) est autorisée sur une approbation de forêt.
- *Comment un attaquant l'exploite :* Un serveur en délégation non contrainte dans la forêt approuvée reçoit le ticket complet de vos utilisateurs qui s'y connectent ; l'attaquant force vos DC à s'y authentifier (PrinterBug).
- *Ce qu'il obtient :* Avec le ticket d'un de vos DC, l'attaquant prend le contrôle de votre forêt.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver la délégation de TGT (netdom trust ... /EnableTGTDelegation:No).

**Précautions :**

- Les applications utilisant la délégation non contrainte à travers la forêt cesseront de fonctionner.

**Vérification :** L'attribut trustAttributes de l'approbation contient 0x200 (CROSS_ORGANIZATION_NO_TGT_DELEGATION).

## Anomalies (73 règles)

| Règle | Titre | Gravité | Impact | Mode | Semaine |
|---|---|---|---|---|---|
| [`A-AdminSDHolder`](#a-adminsdholder) | Comptes portant encore la marque « administrateur » (adminCount=1) | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-AnonymousAuthorizedGPO`](#a-anonymousauthorizedgpo) | Une GPO autorise l'accès anonyme au domaine | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-AuditDC`](#a-auditdc) | Journalisation de sécurité insuffisante sur les contrôleurs de domaine | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-AuditPowershell`](#a-auditpowershell) | Journalisation PowerShell désactivée | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-BackupMetadata`](#a-backupmetadata) | Sauvegarde de l'Active Directory trop ancienne | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-BadSuccessor`](#a-badsuccessor) | Délégation exploitable par l'attaque « BadSuccessor » (dMSA) | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-CertEnrollChannelBinding`](#a-certenrollchannelbinding) | Inscription de certificats web sans protection étendue (ESC8) | Haute | Modéré | Correction assistée | Semaine 2 |
| [`A-CertEnrollHttp`](#a-certenrollhttp) | Inscription de certificats possible en HTTP (ESC8) | Haute | Modéré | Correction assistée | Semaine 2 |
| [`A-CertROCA`](#a-certroca) | Certificat vulnérable à ROCA (clé privée récupérable) | Haute | Modéré | Procédure guidée | Semaine 2 |
| [`A-CertTempAgent`](#a-certtempagent) | Modèle de certificat « agent d'inscription » ouvert à tous (ESC3) | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-CertTempAnyPurpose`](#a-certtempanypurpose) | Modèle de certificat « tout usage » ou sans EKU (ESC2) | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-CertTempAnyone`](#a-certtempanyone) | Modèle de certificat modifiable par tout le monde (ESC4) | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-CertTempCustomSubject`](#a-certtempcustomsubject) | Modèle de certificat où le demandeur choisit l'identité (ESC1) | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-CertTempNoSecurity`](#a-certtempnosecurity) | Modèle de certificat sans extension de sécurité (ESC9) | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-CertWeakDSA`](#a-certweakdsa) | Certificat signé avec l'algorithme DSA | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-CertWeakRsaComponent`](#a-certweakrsacomponent) | Certificat RSA avec un exposant faible | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-DC-Coerce`](#a-dc-coerce) | Contrôleurs de domaine exposés aux attaques de coercition (PetitPotam…) | Haute | Élevé | Correction assistée | Semaine 3 |
| [`A-DC-Spooler`](#a-dc-spooler) | Service Spouleur d'impression actif sur les contrôleurs de domaine | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-DC-WebClient`](#a-dc-webclient) | Service WebClient actif sur les contrôleurs de domaine | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-DCLdapSign`](#a-dcldapsign) | Signature LDAP non exigée par les contrôleurs de domaine | Haute | Élevé | Correction assistée | Semaine 3 |
| [`A-DCLdapsChannelBinding`](#a-dcldapschannelbinding) | Liaison de canal LDAPS (channel binding) non exigée | Moyenne | Élevé | Correction assistée | Semaine 3 |
| [`A-DCLdapsProtocol`](#a-dcldapsprotocol) | LDAPS accepte des protocoles SSL obsolètes | Haute | Modéré | Correction automatique | Semaine 2 |
| [`A-DCLdapsProtocolAdvanced`](#a-dcldapsprotocoladvanced) | LDAPS accepte encore TLS 1.0 / 1.1 | Faible | Modéré | Correction assistée | Semaine 4 |
| [`A-DCRefuseComputerPwdChange`](#a-dcrefusecomputerpwdchange) | Les DC refusent le changement de mot de passe des ordinateurs | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-DnsZoneAUCreateChild`](#a-dnszoneaucreatechild) | Tous les utilisateurs authentifiés peuvent créer des enregistrements DNS | Faible | Modéré | Procédure guidée | Semaine 4 |
| [`A-DnsZoneTransfert`](#a-dnszonetransfert) | Transfert de zone DNS autorisé vers n'importe quel serveur | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-DnsZoneUpdate1`](#a-dnszoneupdate1) | Zones DNS critiques acceptant les mises à jour anonymes | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-DnsZoneUpdate2`](#a-dnszoneupdate2) | Autres zones DNS acceptant les mises à jour anonymes | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-DsHeuristicsAllowAnonNSPI`](#a-dsheuristicsallowanonnspi) | Accès anonyme au protocole NSPI (carnet d'adresses) autorisé | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-DsHeuristicsAnonymous`](#a-dsheuristicsanonymous) | Accès anonyme à l'annuaire activé au niveau de la forêt | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-DsHeuristicsDoNotVerifyUniqueness`](#a-dsheuristicsdonotverifyuniqueness) | Contrôle d'unicité des UPN/SPN désactivé | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-DsHeuristicsLDAPSecurity`](#a-dsheuristicsldapsecurity) | Protection CVE-2021-42291 non activée | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`A-Guest`](#a-guest) | Compte Invité (Guest) du domaine activé | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-HardenedPaths`](#a-hardenedpaths) | Chemins UNC renforcés (Hardened Paths) mal configurés | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-Krbtgt`](#a-krbtgt) | Mot de passe du compte krbtgt jamais (ou trop rarement) changé | Haute | Modéré | Correction assistée | Semaine 2 |
| [`A-LAPS-Joined-Computers`](#a-laps-joined-computers) | Mots de passe LAPS lisibles par les utilisateurs ayant joint des machines | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-LAPS-Not-Installed`](#a-laps-not-installed) | LAPS non déployé (mots de passe administrateur local identiques) | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-LDAPSigningDisabled`](#a-ldapsigningdisabled) | Signature LDAP côté client explicitement désactivée par GPO | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-LMHashAuthorized`](#a-lmhashauthorized) | Stockage des empreintes LM autorisé par GPO | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-LimitBlankPasswordUse`](#a-limitblankpassworduse) | Comptes sans mot de passe utilisables depuis le réseau | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-MD2IntermediateCert`](#a-md2intermediatecert) | Certificat intermédiaire signé en MD2 | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-MD2RootCert`](#a-md2rootcert) | Certificat racine signé en MD2 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-MD4IntermediateCert`](#a-md4intermediatecert) | Certificat intermédiaire signé en MD4 | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-MD4RootCert`](#a-md4rootcert) | Certificat racine signé en MD4 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-MD5IntermediateCert`](#a-md5intermediatecert) | Certificat intermédiaire signé en MD5 | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-MD5RootCert`](#a-md5rootcert) | Certificat racine signé en MD5 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-MembershipEveryone`](#a-membershipeveryone) | Une GPO ajoute « tout le monde » dans un groupe local sensible | Haute | Modéré | Correction assistée | Semaine 2 |
| [`A-MinPwdLen`](#a-minpwdlen) | Longueur minimale des mots de passe trop courte | Haute | Modéré | Correction assistée | Semaine 2 |
| [`A-NTFRSOnSysvol`](#a-ntfrsonsysvol) | SYSVOL encore répliqué avec l'ancien protocole NTFRS | Moyenne | Élevé | Procédure guidée | Projets structurants |
| [`A-NoGPOLLMNR`](#a-nogpollmnr) | Protocole LLMNR non désactivé | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-NoNetSessionHardening`](#a-nonetsessionhardening) | Énumération des sessions réseau ouverte (NetCease absent) | Faible | Faible | Correction automatique | Semaine 4 |
| [`A-NoServicePolicy`](#a-noservicepolicy) | Pas de politique de mot de passe dédiée aux comptes de service | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-NotEnoughDC`](#a-notenoughdc) | Un seul contrôleur de domaine | Moyenne | Faible | Procédure guidée | Projets structurants |
| [`A-NullSession`](#a-nullsession) | Lecture de l'annuaire possible sans compte (session nulle) | Haute | Faible | Procédure guidée | Semaine 1 |
| [`A-PreWin2000Anonymous`](#a-prewin2000anonymous) | Groupe « Accès compatible pré-Windows 2000 » contenant Anonyme/Tout le monde | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-PreWin2000AuthenticatedUsers`](#a-prewin2000authenticatedusers) | Groupe « Accès compatible pré-Windows 2000 » contenant Authenticated Users | Faible | Modéré | Correction assistée | Semaine 4 |
| [`A-PreWin2000Other`](#a-prewin2000other) | Membres inhabituels dans le groupe « Accès compatible pré-Windows 2000 » | Faible | Faible | Correction automatique | Semaine 4 |
| [`A-ProtectedUsers`](#a-protectedusers) | Groupe Protected Users absent | Faible | Faible | Procédure guidée | Semaine 4 |
| [`A-PwdGPO`](#a-pwdgpo) | Mot de passe présent dans une GPO | Critique | Faible | Correction assistée | Semaine 1 |
| [`A-ReversiblePwd`](#a-reversiblepwd) | Une GPO active le stockage réversible des mots de passe | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-RootDseAnonBinding`](#a-rootdseanonbinding) | Liaison anonyme au RootDSE autorisée | Faible | Modéré | Correction assistée | Semaine 4 |
| [`A-SHA0IntermediateCert`](#a-sha0intermediatecert) | Certificat intermédiaire signé en SHA-0 | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-SHA0RootCert`](#a-sha0rootcert) | Certificat racine signé en SHA-0 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-SHA1IntermediateCert`](#a-sha1intermediatecert) | Certificat intermédiaire signé en SHA-1 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-SHA1RootCert`](#a-sha1rootcert) | Certificat racine signé en SHA-1 | Faible | Faible | Correction assistée | Semaine 4 |
| [`A-SMB2SignatureNotEnabled`](#a-smb2signaturenotenabled) | Signature SMB non activée sur les contrôleurs de domaine | Haute | Faible | Correction automatique | Semaine 1 |
| [`A-SMB2SignatureNotRequired`](#a-smb2signaturenotrequired) | Signature SMB non exigée sur les contrôleurs de domaine | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`A-SmartCardPwdRotation`](#a-smartcardpwdrotation) | Rotation automatique des secrets des comptes carte à puce désactivée | Moyenne | Faible | Correction automatique | Semaine 2 |
| [`A-SmartCardRequired`](#a-smartcardrequired) | Comptes carte à puce dont le secret n'a pas changé depuis longtemps | Haute | Faible | Correction assistée | Semaine 1 |
| [`A-UnixPwd`](#a-unixpwd) | Mots de passe stockés dans les attributs unixUserPassword / userPassword | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`A-WSUS-SslProtocol`](#a-wsus-sslprotocol) | Serveur WSUS utilisant des protocoles SSL obsolètes | Moyenne | Modéré | Correction assistée | Semaine 2 |
| [`A-WeakRSARootCert`](#a-weakrsarootcert) | Certificat avec une clé RSA inférieure à 1024 bits | Moyenne | Faible | Correction assistée | Semaine 2 |
| [`A-WeakRSARootCert2`](#a-weakrsarootcert2) | Certificat avec une clé RSA entre 1024 et 2048 bits | Faible | Faible | Correction assistée | Semaine 4 |

### A-AdminSDHolder

**Comptes portant encore la marque « administrateur » (adminCount=1)**

*En bref :* Des comptes ont gardé l'attribut adminCount=1 alors qu'ils ne sont plus administrateurs. Ils peuvent être d'anciens admins oubliés ou des comptes créés par un attaquant pour garder un accès.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ont gardé l'attribut adminCount=1, la marque des comptes administrateurs, alors qu'ils ne sont plus dans aucun groupe privilégié. Leurs permissions ne sont plus héritées normalement.
- *Comment un attaquant l'exploite :* Ce sont souvent d'anciens administrateurs oubliés, cibles faciles. C'est aussi une trace typique de persistance : l'attaquant a été admin, puis s'est retiré des groupes en gardant des droits particuliers.
- *Ce qu'il obtient :* Des comptes aux permissions anormales restent dans le domaine et peuvent servir de porte dérobée.

Gravité **Haute** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Lister les comptes avec adminCount=1 qui ne sont membres d'aucun groupe privilégié.
2. Vérifier l'historique de chaque compte (dernière connexion, créateur, usage).
3. Remettre adminCount à vide et réactiver l'héritage des permissions sur ces comptes.

**Précautions :**

- Un compte inconnu ou récent avec adminCount=1 peut être la trace d'une compromission ; investiguer avant de nettoyer.

**Vérification :** Get-ADObject -LDAPFilter "(adminCount=1)" ne doit renvoyer que des membres de groupes privilégiés.

### A-AnonymousAuthorizedGPO

**Une GPO autorise l'accès anonyme au domaine**

*En bref :* Une GPO assouplit les paramètres RestrictAnonymous / RestrictAnonymousSAM. Un attaquant sans compte peut alors énumérer utilisateurs et groupes pour préparer son attaque.

**Comprendre la faille**

- *Ce que c'est :* Une GPO assouplit les paramètres RestrictAnonymous / RestrictAnonymousSAM, qui limitent ce qu'un visiteur anonyme peut lire.
- *Comment un attaquant l'exploite :* Sans aucun compte, l'attaquant liste les utilisateurs, groupes et partages (enum4linux, rpcclient) pour préparer une attaque par mot de passe (password spraying).
- *Ce qu'il obtient :* Il obtient la liste des comptes à attaquer, première étape de presque toutes les intrusions.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Identifier la GPO citée dans le rapport.
2. Activer « Accès réseau ne pas autoriser l'énumération anonyme des comptes et partages SAM ».
3. Remettre RestrictAnonymous et RestrictAnonymousSAM à 1.

**Précautions :**

- De très vieux systèmes (NT4, certains NAS) peuvent dépendre de l'accès anonyme.

**Vérification :** Les clés HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa\\RestrictAnonymous(SAM) valent 1 sur les DC.

### A-AuditDC

**Journalisation de sécurité insuffisante sur les contrôleurs de domaine**

*En bref :* Sans audit correct, une attaque (force brute, ajout dans un groupe admin, DCSync…) ne laisse aucune trace exploitable. On ne peut ni la détecter ni l'investiguer.

**Comprendre la faille**

- *Ce que c'est :* La stratégie d'audit des contrôleurs de domaine ne journalise pas les événements clés : connexions, modifications de groupes, accès sensibles à l'annuaire.
- *Comment un attaquant l'exploite :* L'attaquant mène ses actions (force brute, ajout dans les Admins du domaine, DCSync, création de comptes) sans laisser de trace dans les journaux de sécurité.
- *Ce qu'il obtient :* L'intrusion n'est ni détectée ni reconstituable après coup ; on ne sait pas ce qui a été touché.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Créer ou compléter une GPO liée à l'OU Domain Controllers avec la stratégie d'audit avancée recommandée.
2. Activer « Forcer les paramètres de sous-catégorie de la stratégie d'audit ».
3. Augmenter la taille du journal Sécurité (ex. 1 Go).

**Précautions :**

- Vérifier la capacité de stockage et, si possible, centraliser les journaux (SIEM, WEF).

**Vérification :** auditpol /get /category:* sur un DC affiche les sous-catégories attendues en Succès/Échec.

### A-AuditPowershell

**Journalisation PowerShell désactivée**

*En bref :* PowerShell est l'outil préféré des attaquants. Sans journalisation des scripts, leurs commandes restent invisibles.

**Comprendre la faille**

- *Ce que c'est :* La journalisation des scripts PowerShell (Script Block Logging, Module Logging) n'est pas activée.
- *Comment un attaquant l'exploite :* Les attaquants utilisent massivement PowerShell (PowerView, Invoke-Mimikatz, scripts en mémoire) ; sans journalisation, leurs commandes ne laissent aucune trace.
- *Ce qu'il obtient :* Les outils de détection (SIEM, EDR) et l'analyse après incident sont aveugles à une grande partie de l'attaque.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Activer « Turn on PowerShell Script Block Logging ».
2. Activer « Turn on Module Logging » avec la liste de modules « * ».

**Précautions :**

- Le volume du journal Microsoft-Windows-PowerShell/Operational augmente ; ajuster sa taille.

**Vérification :** Événements 4104 présents dans le journal PowerShell Operational après exécution d'un script.

### A-BackupMetadata

**Sauvegarde de l'Active Directory trop ancienne**

*En bref :* En cas d'attaque destructrice (rançongiciel) ou d'erreur grave, sans sauvegarde récente l'annuaire ne peut pas être restauré : c'est toute l'entreprise qui s'arrête.

**Comprendre la faille**

- *Ce que c'est :* La dernière sauvegarde de l'Active Directory est trop ancienne, ou n'a jamais été faite.
- *Comment un attaquant l'exploite :* Pas d'attaque directe : un rançongiciel ou un attaquant qui détruit l'annuaire (suppression d'objets, chiffrement des DC) le rend irrécupérable.
- *Ce qu'il obtient :* Sans sauvegarde récente, il faut reconstruire le domaine de zéro : l'entreprise peut être arrêtée des semaines.

Gravité **Haute** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Mettre en place une sauvegarde « état du système » quotidienne d'au moins un DC par domaine.
2. Conserver une copie hors ligne / immuable.
3. Tester une restauration en environnement isolé.

**Précautions :**

- Une sauvegarde accessible depuis le domaine peut être chiffrée par un attaquant : isoler la cible.

**Vérification :** repadmin /showbackup affiche une date de moins de 24 h à 7 jours.

### A-BadSuccessor

**Délégation exploitable par l'attaque « BadSuccessor » (dMSA)**

*En bref :* Des utilisateurs non privilégiés peuvent créer des comptes de service dMSA (Windows Server 2025) et s'en servir pour usurper n'importe quel compte, y compris administrateur du domaine.

**Comprendre la faille**

- *Ce que c'est :* Des utilisateurs non privilégiés peuvent créer des comptes de service délégués (dMSA), une fonctionnalité de Windows Server 2025.
- *Comment un attaquant l'exploite :* L'attaquant crée un dMSA et le déclare « successeur » d'un compte existant, par exemple un administrateur : le DC lui donne alors les droits et les clés de ce compte (attaque BadSuccessor, 2025).
- *Ce qu'il obtient :* Un simple droit de création d'objets dans une OU suffit à usurper n'importe quel compte, y compris un administrateur du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Lister les OU où des non-admins peuvent créer des objets msDS-DelegatedManagedServiceAccount.
2. Retirer ces droits (Create Child, WriteDACL, WriteOwner, GenericAll) aux comptes non privilégiés.

**Précautions :**

- Sauvegarder l'ACL de chaque OU avant modification (le script le fait).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### A-CertEnrollChannelBinding

**Inscription de certificats web sans protection étendue (ESC8)**

*En bref :* Sans « Extended Protection », un attaquant peut relayer l'authentification d'une machine (même un DC) vers le service web de certificats et obtenir un certificat à son nom.

**Comprendre la faille**

- *Ce que c'est :* Le service web d'inscription de certificats (AD CS) n'exige pas la protection étendue (« Extended Protection for Authentication »).
- *Comment un attaquant l'exploite :* L'attaquant force un DC à s'authentifier vers lui (PetitPotam) et relaie cette authentification vers le service web (ntlmrelayx, attaque ESC8) pour obtenir un certificat au nom du DC.
- *Ce qu'il obtient :* Avec ce certificat, il s'authentifie comme le DC et extrait tous les mots de passe du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Dans IIS, sur /certsrv et les services CES, régler Extended Protection sur « Required ».
2. Exiger HTTPS (voir A-CertEnrollHttp).

**Précautions :**

- Des clients anciens ou des proxys TLS peuvent ne plus réussir à s'inscrire.

**Vérification :** Paramètre extendedProtection tokenChecking=Require dans la configuration IIS.

**À traiter après :** A-CertEnrollHttp

### A-CertEnrollHttp

**Inscription de certificats possible en HTTP (ESC8)**

*En bref :* L'interface web de l'autorité de certification accepte le HTTP non chiffré, ce qui permet les attaques par relais NTLM menant à la compromission du domaine.

**Comprendre la faille**

- *Ce que c'est :* L'interface web d'inscription de certificats accepte les connexions en HTTP non chiffré.
- *Comment un attaquant l'exploite :* Le HTTP permet de relayer facilement une authentification NTLM : l'attaquant force un DC à s'authentifier (PetitPotam) et relaie vers ce service (ESC8).
- *Ce qu'il obtient :* Il obtient un certificat au nom du DC, puis le contrôle du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Dans IIS, supprimer la liaison HTTP du site d'inscription et ne garder que HTTPS.
2. Si l'inscription web n'est pas utilisée, désinstaller le rôle Web Enrollment.

**Précautions :**

- Prévenir les équipes qui utilisent l'URL http://serveur/certsrv.

**Vérification :** Une requête http://&lt;serveur&gt;/certsrv échoue.

### A-CertROCA

**Certificat vulnérable à ROCA (clé privée récupérable)**

*En bref :* La clé a été générée par une puce défectueuse : un attaquant peut recalculer la clé privée à partir du certificat public et se faire passer pour son propriétaire.

**Comprendre la faille**

- *Ce que c'est :* Un certificat a été généré par une puce (TPM ou carte à puce) touchée par la faille ROCA : sa clé privée peut être recalculée à partir de la clé publique.
- *Comment un attaquant l'exploite :* L'attaquant récupère le certificat public et calcule la clé privée correspondante.
- *Ce qu'il obtient :* Il se fait passer pour le propriétaire du certificat (utilisateur, serveur ou service).

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Révoquer les certificats concernés encore valides.
2. Réémettre de nouveaux certificats sur un matériel non vulnérable.
3. Supprimer les certificats expirés concernés.

**Précautions :**

- Identifier les services qui utilisent ces certificats avant révocation.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### A-CertTempAgent

**Modèle de certificat « agent d'inscription » ouvert à tous (ESC3)**

*En bref :* N'importe quel utilisateur peut obtenir un certificat d'agent d'inscription et demander ensuite des certificats au nom d'autres utilisateurs, y compris des administrateurs.

**Comprendre la faille**

- *Ce que c'est :* Un modèle de certificat « agent d'inscription » est accessible à tous les utilisateurs.
- *Comment un attaquant l'exploite :* L'attaquant obtient ce certificat d'agent, puis demande en son nom un certificat pour un administrateur (attaque ESC3, avec Certify ou Certipy).
- *Ce qu'il obtient :* Il s'authentifie comme l'administrateur choisi et prend le contrôle du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le droit Enroll aux groupes larges (Domain Users, Authenticated Users…) sur le modèle.
2. Restreindre les agents autorisés dans les propriétés de l'autorité de certification.

**Précautions :**

- Vérifier qui utilise réellement ce modèle (cartes à puce, MDM).

**Vérification :** Get-ADObject sur le modèle ; l'ACL ne contient plus de groupe large avec Enroll.

### A-CertTempAnyPurpose

**Modèle de certificat « tout usage » ou sans EKU (ESC2)**

*En bref :* Un certificat sans restriction d'usage peut servir à s'authentifier, signer du code ou agir comme agent d'inscription : un utilisateur standard peut s'en servir pour devenir administrateur.

**Comprendre la faille**

- *Ce que c'est :* Un modèle de certificat accessible aux utilisateurs a l'usage « tout usage », ou aucune restriction d'usage.
- *Comment un attaquant l'exploite :* Le certificat obtenu peut servir à s'authentifier, à signer ou à agir comme agent d'inscription ; l'attaquant s'en sert pour demander des certificats au nom d'autres comptes (ESC2).
- *Ce qu'il obtient :* Usurpation d'autres utilisateurs, jusqu'aux administrateurs du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Restreindre les droits d'inscription du modèle aux seuls groupes qui en ont besoin.
2. Remplacer « Any Purpose » par les EKU strictement nécessaires.
3. Activer l'approbation par un gestionnaire si le modèle doit rester ouvert.

**Vérification :** Le modèle n'a plus d'EKU « Any Purpose » ou n'est plus inscriptible par des groupes larges.

### A-CertTempAnyone

**Modèle de certificat modifiable par tout le monde (ESC4)**

*En bref :* Tout utilisateur peut modifier le modèle pour le rendre vulnérable puis obtenir un certificat d'administrateur.

**Comprendre la faille**

- *Ce que c'est :* Un modèle de certificat peut être modifié par tous les utilisateurs.
- *Comment un attaquant l'exploite :* L'attaquant modifie le modèle pour qu'il permette de choisir l'identité dans le certificat, puis demande un certificat au nom d'un administrateur (ESC4, avec Certipy).
- *Ce qu'il obtient :* Il devient administrateur du domaine, puis remet le modèle en état pour effacer ses traces.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture (Write, WriteDACL, WriteOwner, FullControl) aux groupes larges.

**Vérification :** L'ACL du modèle ne donne plus d'écriture à Everyone, Authenticated Users, Domain Users ou Domain Computers.

### A-CertTempCustomSubject

**Modèle de certificat où le demandeur choisit l'identité (ESC1)**

*En bref :* Le demandeur peut indiquer n'importe quel nom dans le certificat, par exemple celui de l'administrateur du domaine, et s'authentifier ensuite à sa place. C'est l'une des attaques AD les plus simples et les plus utilisées.

**Comprendre la faille**

- *Ce que c'est :* Un modèle de certificat ouvert aux utilisateurs laisse le demandeur indiquer lui-même l'identité (nom, UPN) inscrite dans le certificat.
- *Comment un attaquant l'exploite :* L'attaquant demande un certificat en indiquant le nom d'un administrateur du domaine (ESC1, avec Certify ou Certipy), puis s'authentifie avec (PKINIT).
- *Ce qu'il obtient :* Il devient administrateur du domaine en quelques minutes, et le certificat reste valable même si le mot de passe change.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « Fournir dans la demande » (Supply in the request) dans l'onglet Nom du sujet.
2. À défaut, restreindre l'inscription et activer l'approbation par un gestionnaire.

**Précautions :**

- Certains usages légitimes (certificats serveurs web) utilisent ce mode : passer par l'approbation.

**Vérification :** msPKI-Certificate-Name-Flag n'a plus le bit ENROLLEE_SUPPLIES_SUBJECT (1).

### A-CertTempNoSecurity

**Modèle de certificat sans extension de sécurité (ESC9)**

*En bref :* Le certificat ne contient pas le SID de son propriétaire. Combiné à une modification de nom, il permet d'usurper un autre compte.

**Comprendre la faille**

- *Ce que c'est :* Un modèle de certificat n'inclut pas l'extension de sécurité qui lie le certificat au SID de son propriétaire (drapeau CT_FLAG_NO_SECURITY_EXTENSION).
- *Comment un attaquant l'exploite :* L'attaquant qui peut modifier l'UPN d'un compte lui donne temporairement celui d'un administrateur, demande un certificat, puis remet l'UPN d'origine (ESC9).
- *Ce qu'il obtient :* Le certificat permet de s'authentifier comme l'administrateur.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau CT_FLAG_NO_SECURITY_EXTENSION (0x80000) de msPKI-Enrollment-Flag.

**Vérification :** msPKI-Enrollment-Flag ne contient plus la valeur 524288.

### A-CertWeakDSA

**Certificat signé avec l'algorithme DSA**

*En bref :* DSA est un algorithme de signature obsolète et affaibli ; un certificat qui l'utilise n'offre plus de garantie fiable.

**Comprendre la faille**

- *Ce que c'est :* Un certificat de la PKI est signé avec l'algorithme DSA, obsolète et affaibli.
- *Comment un attaquant l'exploite :* Avec des moyens importants, un attaquant peut fabriquer de faux certificats ou de fausses signatures passant pour légitimes.
- *Ce qu'il obtient :* La confiance accordée à ce certificat (authentification, signature) n'est plus garantie.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat de la GPO qui le distribue.
2. Réémettre si nécessaire les certificats qui en dépendent.

**Vérification :** Le certificat n'apparaît plus dans les GPO (Configuration ordinateur &gt; Stratégies de clé publique).

### A-CertWeakRsaComponent

**Certificat RSA avec un exposant faible**

*En bref :* Un exposant RSA trop petit rend certaines attaques mathématiques possibles sur la signature.

**Comprendre la faille**

- *Ce que c'est :* Un certificat RSA utilise un exposant public trop petit.
- *Comment un attaquant l'exploite :* Certaines attaques mathématiques sur la signature ou le chiffrement deviennent possibles.
- *Ce qu'il obtient :* Un attaquant pourrait falsifier des signatures ou se faire passer pour le détenteur du certificat.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue.
2. Réémettre les certificats dépendants avec une clé conforme.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-DC-Coerce

**Contrôleurs de domaine exposés aux attaques de coercition (PetitPotam…)**

*En bref :* Un attaquant peut forcer un DC à s'authentifier vers sa machine puis relayer cette authentification (vers l'AD CS par exemple) pour prendre le contrôle du domaine.

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine exposent des interfaces RPC (MS-EFSR, MS-DFSNM, MS-FSRVP…) qui permettent de les forcer à s'authentifier vers une autre machine.
- *Comment un attaquant l'exploite :* Avec PetitPotam, DFSCoerce ou Coercer, l'attaquant force le DC à s'authentifier vers lui, puis relaie cette authentification vers AD CS ou LDAP (ntlmrelayx).
- *Ce qu'il obtient :* Il obtient un certificat ou des droits au nom du DC, puis le contrôle du domaine.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Auditer d'abord le trafic NTLM sortant des DC (mode audit de « Restreindre NTLM »).
2. Appliquer « Restreindre NTLM - trafic NTLM sortant vers des serveurs distants » sur l'OU Domain Controllers.
3. Corriger les vulnérabilités de relais en aval (A-CertEnrollHttp, signature LDAP/SMB).

**Précautions :**

- Les sauvegardes et copies de fichiers qui reposent sur NTLM depuis les DC peuvent casser.

**Vérification :** Plus d'événements 8001 inattendus après passage en mode blocage.

### A-DC-Spooler

**Service Spouleur d'impression actif sur les contrôleurs de domaine**

*En bref :* Le spouleur permet de forcer un DC à s'authentifier vers une machine pirate (PrinterBug) ; c'est une étape classique de prise de contrôle du domaine.

**Comprendre la faille**

- *Ce que c'est :* Le service Spouleur d'impression est actif sur les contrôleurs de domaine, qui n'ont pourtant pas à imprimer.
- *Comment un attaquant l'exploite :* Avec PrinterBug (SpoolSample), n'importe quel utilisateur force le DC à s'authentifier vers sa machine ; le service a aussi connu des failles critiques comme PrintNightmare.
- *Ce qu'il obtient :* Relais ou capture de l'authentification du DC, voire exécution de code sur le DC : prise du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Arrêter et désactiver le service Spooler sur tous les DC (par GPO pour que ce soit durable).

**Précautions :**

- Le nettoyage automatique des imprimantes publiées (printer pruning) ne fonctionnera plus.

**Vérification :** Get-Service Spooler sur chaque DC renvoie Stopped / Disabled.

### A-DC-WebClient

**Service WebClient actif sur les contrôleurs de domaine**

*En bref :* Le service WebClient permet de forcer une authentification HTTP du DC, facilement relayable vers d'autres services.

**Comprendre la faille**

- *Ce que c'est :* Le service WebClient (WebDAV) est actif sur les contrôleurs de domaine.
- *Comment un attaquant l'exploite :* Il permet de forcer une authentification du DC en HTTP, qui contrairement à SMB se relaie facilement vers LDAP ou AD CS (ntlmrelayx).
- *Ce qu'il obtient :* L'attaquant agit au nom du DC, jusqu'à la prise de contrôle du domaine.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver le service WebClient sur les DC (sauf usage officiel, ex. logiciel de sauvegarde).

**Vérification :** Get-Service WebClient sur chaque DC renvoie Stopped / Disabled.

### A-DCLdapSign

**Signature LDAP non exigée par les contrôleurs de domaine**

*En bref :* Sans signature, un attaquant placé sur le réseau peut intercepter ou relayer des connexions LDAP pour modifier l'annuaire à la place d'un utilisateur légitime.

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine n'exigent pas la signature des connexions LDAP.
- *Comment un attaquant l'exploite :* L'attaquant capture ou force l'authentification d'une machine ou d'un utilisateur et la relaie vers LDAP (ntlmrelayx) pour modifier l'annuaire à sa place.
- *Ce qu'il obtient :* Il configure une délégation (RBCD), ajoute un compte dans un groupe ou se donne des droits : élévation de privilèges, parfois jusqu'au domaine.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Activer l'audit des liaisons LDAP non signées (événements 2889) pendant 1 à 2 semaines.
2. Corriger les clients identifiés (copieurs, applications, Linux).
3. Passer « Contrôleur de domaine - conditions requises pour la signature LDAP » à « Exiger la signature ».

**Précautions :**

- Les équipements qui font des liaisons LDAP simples en clair (scanners, NAS) ne pourront plus s'authentifier.

**Vérification :** Plus aucun événement 2889 et la valeur LDAPServerIntegrity = 2 sur les DC.

**À traiter après :** A-LDAPSigningDisabled

### A-DCLdapsChannelBinding

**Liaison de canal LDAPS (channel binding) non exigée**

*En bref :* Sans channel binding, une connexion LDAPS peut être relayée par un attaquant comme une connexion LDAP classique.

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine n'exigent pas la liaison de canal (channel binding) sur les connexions LDAPS.
- *Comment un attaquant l'exploite :* L'attaquant relaie une authentification NTLM vers LDAPS ; sans channel binding, rien ne vérifie que l'authentification appartient bien à cette connexion chiffrée.
- *Ce qu'il obtient :* Il modifie l'annuaire au nom de la victime, comme avec LDAP non signé.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Activer la journalisation (diagnostic « 16 LDAP Interface Events ») pour repérer les clients incompatibles.
2. Passer LdapEnforceChannelBinding à 1 (si supporté) puis 2.

**Précautions :**

- Clients anciens ou non mis à jour depuis 2020 : vérifier avant de passer à 2.

**Vérification :** LdapEnforceChannelBinding = 2 sur chaque DC et plus d'événements 3039.

### A-DCLdapsProtocol

**LDAPS accepte des protocoles SSL obsolètes**

*En bref :* SSL 2.0/3.0 sont cassés ; un attaquant peut déchiffrer les échanges LDAPS (mots de passe compris).

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine acceptent SSL 2.0 ou SSL 3.0 pour LDAPS, des protocoles cassés.
- *Comment un attaquant l'exploite :* L'attaquant placé sur le réseau force l'usage de ces protocoles et déchiffre les échanges (attaques de type POODLE).
- *Ce qu'il obtient :* Il lit les données échangées avec l'annuaire, mots de passe compris lors des changements de mot de passe.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver SSL 2.0 et SSL 3.0 côté serveur (clés SCHANNEL) sur chaque DC.
2. Redémarrer le DC pour prise en compte.

**Précautions :**

- Planifier le redémarrage DC par DC.

**Vérification :** Les clés SCHANNEL\\Protocols\\SSL 3.0\\Server\\Enabled valent 0.

### A-DCLdapsProtocolAdvanced

**LDAPS accepte encore TLS 1.0 / 1.1**

*En bref :* TLS 1.0 et 1.1 sont dépréciés et affaiblis ; ils doivent céder la place à TLS 1.2 et plus.

**Comprendre la faille**

- *Ce que c'est :* Les contrôleurs de domaine acceptent encore TLS 1.0 et TLS 1.1 pour LDAPS.
- *Comment un attaquant l'exploite :* Ces versions sont dépréciées et affaiblies ; un attaquant peut tenter de forcer leur usage pour affaiblir le chiffrement.
- *Ce qu'il obtient :* Le risque immédiat est limité, mais ces protocoles ne doivent plus être utilisés et seront refusés par les clients récents.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que les clients supportent TLS 1.2.
2. Désactiver TLS 1.0 et 1.1 côté serveur sur les DC puis redémarrer.

**Précautions :**

- Vieilles applications Java ou .NET peuvent ne plus se connecter.

**Vérification :** Les clés SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled valent 0.

**À traiter après :** A-DCLdapsProtocol

### A-DCRefuseComputerPwdChange

**Les DC refusent le changement de mot de passe des ordinateurs**

*En bref :* Les mots de passe des comptes machines ne changent plus ; un mot de passe volé reste utilisable indéfiniment.

**Comprendre la faille**

- *Ce que c'est :* Une GPO demande aux contrôleurs de domaine de refuser le changement de mot de passe des comptes ordinateurs (RefusePasswordChange).
- *Comment un attaquant l'exploite :* Les mots de passe machine ne changent plus ; un secret volé une fois reste utilisable indéfiniment, par exemple pour forger des tickets (Silver Ticket).
- *Ce qu'il obtient :* Accès durable aux machines concernées pour un attaquant passé.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Dans la GPO citée, passer « Contrôleur de domaine - refuser les modifications de mot de passe du compte d'ordinateur » à Désactivé.

**Vérification :** RefusePasswordChange = 0 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\Netlogon\\Parameters des DC.

### A-DnsZoneAUCreateChild

**Tous les utilisateurs authentifiés peuvent créer des enregistrements DNS**

*En bref :* Configuration par défaut, mais un utilisateur peut créer un enregistrement (ex. « wpad ») pour détourner du trafic vers sa machine.

**Comprendre la faille**

- *Ce que c'est :* Tous les utilisateurs authentifiés peuvent créer des enregistrements dans les zones DNS intégrées à AD (réglage par défaut).
- *Comment un attaquant l'exploite :* L'attaquant crée un enregistrement qui n'existe pas encore, comme « wpad » ou un joker « * » (outil dnstool.py de krbrelayx), qui pointe vers sa machine.
- *Ce qu'il obtient :* Il détourne du trafic, capture des authentifications et peut les relayer.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer un groupe dédié aux enregistrements dynamiques et lui déléguer CreateChild.
2. Retirer CreateChild à Authenticated Users sur les zones intégrées AD.

**Précautions :**

- Les postes qui s'enregistrent eux-mêmes dans le DNS doivent rester couverts (via DHCP ou le groupe dédié).

**Vérification :** L'ACL de la zone ne donne plus CreateChild à Authenticated Users.

### A-DnsZoneTransfert

**Transfert de zone DNS autorisé vers n'importe quel serveur**

*En bref :* N'importe qui peut télécharger toute la zone DNS, c'est-à-dire la cartographie complète du réseau.

**Comprendre la faille**

- *Ce que c'est :* Les zones DNS peuvent être transférées vers n'importe quel serveur qui le demande.
- *Comment un attaquant l'exploite :* L'attaquant récupère toute la zone en une commande (dig AXFR, nslookup).
- *Ce qu'il obtient :* Il obtient la carte complète du réseau : noms et adresses de tous les serveurs, postes et services.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Interdire les transferts de zone ou les limiter aux serveurs DNS secondaires explicites.

**Vérification :** Get-DnsServerZone \| Select ZoneName, SecureSecondaries ne montre plus TransferAnyServer.

### A-DnsZoneUpdate1

**Zones DNS critiques acceptant les mises à jour anonymes**

*En bref :* N'importe quel appareil, sans compte, peut modifier les enregistrements de la zone du domaine et rediriger le trafic vers un serveur pirate.

**Comprendre la faille**

- *Ce que c'est :* Les zones DNS critiques du domaine acceptent les mises à jour non sécurisées, c'est-à-dire sans authentification.
- *Comment un attaquant l'exploite :* Sans aucun compte, un appareil branché au réseau modifie ou crée des enregistrements, par exemple pour remplacer l'adresse d'un serveur.
- *Ce qu'il obtient :* Le trafic des utilisateurs est redirigé vers la machine de l'attaquant (vol d'identifiants, relais).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Passer les mises à jour dynamiques des zones concernées à « Sécurisées uniquement ».

**Précautions :**

- Les équipements non membres du domaine qui s'enregistraient eux-mêmes devront passer par DHCP.

**Vérification :** Get-DnsServerZone \| Where DynamicUpdate -eq 'NonsecureAndSecure' ne renvoie rien.

### A-DnsZoneUpdate2

**Autres zones DNS acceptant les mises à jour anonymes**

*En bref :* Des zones secondaires peuvent être modifiées sans authentification, ce qui permet de détourner du trafic.

**Comprendre la faille**

- *Ce que c'est :* Des zones DNS secondaires acceptent les mises à jour sans authentification.
- *Comment un attaquant l'exploite :* Comme pour la zone principale, n'importe quel appareil peut créer ou modifier des enregistrements de ces zones.
- *Ce qu'il obtient :* Détournement du trafic vers les services concernés et capture d'authentifications.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Passer les mises à jour dynamiques de toutes les zones à « Sécurisées uniquement ».

**Vérification :** Aucune zone en NonsecureAndSecure.

**À traiter après :** A-DnsZoneUpdate1

### A-DsHeuristicsAllowAnonNSPI

**Accès anonyme au protocole NSPI (carnet d'adresses) autorisé**

*En bref :* Un attaquant sans compte peut interroger le carnet d'adresses et énumérer les utilisateurs.

**Comprendre la faille**

- *Ce que c'est :* L'accès anonyme au protocole NSPI, qui sert au carnet d'adresses (Exchange, Outlook), est autorisé.
- *Comment un attaquant l'exploite :* Sans compte, l'attaquant interroge le carnet d'adresses et récupère la liste des utilisateurs.
- *Ce qu'il obtient :* Il prépare des attaques par mot de passe ou par hameçonnage ciblé sur des comptes réels.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 8e caractère de l'attribut dSHeuristics.

**Précautions :**

- Attribut à l'échelle de la forêt ; sauvegarder la valeur avant modification (le script le fait).

**Vérification :** Le 8e caractère de dSHeuristics vaut 0 (ou l'attribut est vide).

### A-DsHeuristicsAnonymous

**Accès anonyme à l'annuaire activé au niveau de la forêt**

*En bref :* N'importe qui sur le réseau peut lire l'annuaire sans compte (utilisateurs, groupes, machines).

**Comprendre la faille**

- *Ce que c'est :* Le 7e caractère de l'attribut dSHeuristics est à 2 : les opérations LDAP anonymes sont autorisées dans toute la forêt.
- *Comment un attaquant l'exploite :* N'importe qui sur le réseau lit l'annuaire sans compte (ldapsearch, windapsearch) : utilisateurs, groupes, machines, descriptions.
- *Ce qu'il obtient :* Reconnaissance complète du domaine sans aucun identifiant, parfois avec des mots de passe laissés dans les descriptions.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre à 0 le 7e caractère de l'attribut dSHeuristics s'il vaut 2.

**Vérification :** Le 7e caractère de dSHeuristics vaut 0.

### A-DsHeuristicsDoNotVerifyUniqueness

**Contrôle d'unicité des UPN/SPN désactivé**

*En bref :* Des comptes peuvent porter le même UPN ou SPN, ce qui permet des usurpations d'identité Kerberos.

**Comprendre la faille**

- *Ce que c'est :* Le contrôle d'unicité des UPN et SPN est désactivé dans dSHeuristics : deux comptes peuvent porter le même nom de connexion ou de service.
- *Comment un attaquant l'exploite :* L'attaquant donne à un compte qu'il contrôle le même UPN ou SPN qu'un compte légitime ; Kerberos peut alors confondre les deux.
- *Ce qu'il obtient :* Usurpation d'identité et interception de tickets destinés à un autre compte.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 21e caractère de l'attribut dSHeuristics.
2. Rechercher et corriger les doublons existants (setspn -X).

**Vérification :** Le 21e caractère de dSHeuristics vaut 0 et setspn -X ne trouve aucun doublon.

### A-DsHeuristicsLDAPSecurity

**Protection CVE-2021-42291 non activée**

*En bref :* Sans cette protection, des utilisateurs peuvent créer ou modifier des objets ordinateurs de manière à élever leurs privilèges.

**Comprendre la faille**

- *Ce que c'est :* Les protections de la CVE-2021-42291 ne sont pas activées dans dSHeuristics (28e et 29e caractères).
- *Comment un attaquant l'exploite :* Un utilisateur qui crée un compte ordinateur peut modifier des attributs sensibles de cet objet pour élever ses privilèges (famille d'attaques proche de noPac).
- *Ce qu'il obtient :* Élévation de privilèges à partir d'un compte utilisateur ordinaire.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Suivre KB5008383 et passer les 28e et 29e caractères de dSHeuristics à 1 (LDAPAddAutZVerifications, LDAPOwnerModify).

**Précautions :**

- Attention aux caractères de contrôle aux positions 10 et 20 ; le script recalcule la chaîne correctement.

**Vérification :** Les 28e et 29e caractères de dSHeuristics valent 1.

### A-Guest

**Compte Invité (Guest) du domaine activé**

*En bref :* Le compte Invité permet un accès au domaine sans identité réelle et souvent sans mot de passe.

**Comprendre la faille**

- *Ce que c'est :* Le compte Invité (Guest) du domaine est activé.
- *Comment un attaquant l'exploite :* L'attaquant l'utilise pour se connecter sans identité réelle, souvent sans mot de passe, et lire les partages ou l'annuaire accessibles à tous.
- *Ce qu'il obtient :* Accès au domaine sans aucun identifiant légitime.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver le compte Invité du domaine (SID se terminant par -501).

**Vérification :** (Get-ADUser -Identity "&lt;SID domaine&gt;-501").Enabled vaut False.

### A-HardenedPaths

**Chemins UNC renforcés (Hardened Paths) mal configurés**

*En bref :* Sans « Hardened Paths » sur SYSVOL et NETLOGON, un attaquant réseau peut injecter de fausses GPO et prendre le contrôle des postes.

**Comprendre la faille**

- *Ce que c'est :* Les chemins UNC renforcés (Hardened Paths) ne protègent pas les partages SYSVOL et NETLOGON, d'où les postes téléchargent leurs GPO et scripts.
- *Comment un attaquant l'exploite :* Un attaquant sur le réseau intercepte la connexion (attaque de l'homme du milieu) et sert de fausses GPO aux postes (vulnérabilités MS15-011 / MS15-014).
- *Ce qu'il obtient :* Exécution de code en SYSTEM sur les postes qui appliquent les stratégies.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Configurer \\\\*\\SYSVOL et \\\\*\\NETLOGON avec RequireMutualAuthentication=1, RequireIntegrity=1.
2. Supprimer les exceptions qui affaiblissent ces chemins.

**Vérification :** Les valeurs sont présentes dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\NetworkProvider\\HardenedPaths.

### A-Krbtgt

**Mot de passe du compte krbtgt jamais (ou trop rarement) changé**

*En bref :* Le compte krbtgt signe tous les tickets Kerberos. Si son secret a fuité, un attaquant peut fabriquer des « Golden Tickets » et rester administrateur du domaine indéfiniment.

**Comprendre la faille**

- *Ce que c'est :* Le mot de passe du compte krbtgt, qui signe tous les tickets Kerberos du domaine, n'a pas changé depuis longtemps.
- *Comment un attaquant l'exploite :* Un attaquant qui a volé ce secret une fois (DCSync) fabrique des « Golden Tickets » avec Mimikatz : des tickets valides pour n'importe quel compte, avec n'importe quels droits.
- *Ce qu'il obtient :* Il reste administrateur du domaine tant que le mot de passe de krbtgt n'est pas changé deux fois, même après un nettoyage complet des comptes.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vérifier que la réplication AD fonctionne parfaitement (repadmin /replsummary).
2. Changer une première fois le mot de passe krbtgt et attendre la réplication complète.
3. Attendre au moins 10 heures (durée de vie d'un ticket), puis changer une seconde fois.
4. Planifier ensuite un changement régulier (tous les 6 mois par exemple).

**Précautions :**

- Deux changements trop rapprochés invalident tous les tickets et peuvent bloquer les DC non répliqués.

**Vérification :** (Get-ADUser krbtgt -Properties PasswordLastSet).PasswordLastSet récent.

### A-LAPS-Joined-Computers

**Mots de passe LAPS lisibles par les utilisateurs ayant joint des machines**

*En bref :* L'utilisateur qui a joint une machine au domaine en reste propriétaire et peut lire le mot de passe administrateur local géré par LAPS.

**Comprendre la faille**

- *Ce que c'est :* Les utilisateurs qui ont joint des ordinateurs au domaine en sont restés propriétaires et peuvent lire le mot de passe administrateur local géré par LAPS.
- *Comment un attaquant l'exploite :* L'attaquant qui contrôle un tel compte lit le mot de passe LAPS de ces machines (Get-LapsADPassword, LAPSDumper).
- *Ce qu'il obtient :* Il devient administrateur local de ces machines et peut y voler les identifiants présents.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Changer le propriétaire des objets ordinateurs listés en « Domain Admins ».
2. Retirer au créateur les droits « All extended rights » et d'écriture sur ces objets.

**Vérification :** L'ACL des ordinateurs listés ne mentionne plus l'utilisateur créateur.

### A-LAPS-Not-Installed

**LAPS non déployé (mots de passe administrateur local identiques)**

*En bref :* Souvent le même mot de passe administrateur local sur tous les postes : un seul poste compromis suffit pour se propager à tout le parc.

**Comprendre la faille**

- *Ce que c'est :* LAPS n'est pas déployé : le mot de passe du compte administrateur local est souvent le même sur tous les postes.
- *Comment un attaquant l'exploite :* L'attaquant récupère l'empreinte de ce mot de passe sur un seul poste (Mimikatz) et la réutilise partout (pass-the-hash, avec CrackMapExec ou NetExec).
- *Ce qu'il obtient :* Un seul poste compromis donne l'accès administrateur à tout le parc, puis aux sessions des administrateurs du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Déployer Windows LAPS (intégré depuis avril 2023) via GPO ou Intune.
2. Mettre à jour le schéma si besoin (Update-LapsADSchema) et déléguer les droits de lecture.
3. Activer la rotation automatique des mots de passe.

**Précautions :**

- Définir qui peut lire les mots de passe avant de déployer.

**Vérification :** Get-LapsADPassword -Identity &lt;poste&gt; renvoie un mot de passe récent.

### A-LDAPSigningDisabled

**Signature LDAP côté client explicitement désactivée par GPO**

*En bref :* Une GPO interdit la signature LDAP aux clients : leurs échanges avec l'annuaire peuvent être interceptés ou modifiés.

**Comprendre la faille**

- *Ce que c'est :* Une GPO désactive explicitement la signature LDAP côté client.
- *Comment un attaquant l'exploite :* Les échanges des machines avec l'annuaire ne sont pas signés : un attaquant sur le réseau peut les intercepter, les modifier ou les relayer.
- *Ce qu'il obtient :* Modification de l'annuaire au nom des machines ou des utilisateurs concernés.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Dans la GPO citée, passer « Sécurité réseau - conditions requises pour la signature de client LDAP » à « Négocier la signature ».

**Vérification :** LDAPClientIntegrity &gt;= 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\LDAP.

### A-LMHashAuthorized

**Stockage des empreintes LM autorisé par GPO**

*En bref :* L'empreinte LM se casse en quelques secondes ; tout mot de passe stocké ainsi est quasiment en clair.

**Comprendre la faille**

- *Ce que c'est :* Une GPO autorise le stockage de l'empreinte LM des mots de passe, un format des années 1980.
- *Comment un attaquant l'exploite :* L'empreinte LM découpe le mot de passe en deux moitiés de 7 caractères en majuscules ; l'attaquant qui récupère la base (DCSync, SAM) la casse en quelques secondes (tables arc-en-ciel, hashcat).
- *Ce qu'il obtient :* Les mots de passe concernés sont quasiment stockés en clair.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Sécurité réseau - ne pas stocker de valeurs de hachage de niveau LAN Manager ».
2. Faire changer les mots de passe des comptes concernés pour effacer les anciennes empreintes LM.

**Vérification :** NoLMHash = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa.

### A-LimitBlankPasswordUse

**Comptes sans mot de passe utilisables depuis le réseau**

*En bref :* Un compte local sans mot de passe devient accessible à distance, sans aucune authentification réelle.

**Comprendre la faille**

- *Ce que c'est :* Le paramètre qui interdit l'usage réseau des comptes locaux sans mot de passe est désactivé.
- *Comment un attaquant l'exploite :* Un compte local au mot de passe vide devient utilisable à distance (partages, services) sans aucune authentification réelle.
- *Ce qu'il obtient :* Accès à distance aux machines concernées sans identifiant.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Comptes - restreindre l'utilisation de mots de passe vides par le compte local à l'ouverture de session console ».

**Vérification :** LimitBlankPasswordUse = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa.

### A-MD2IntermediateCert

**Certificat intermédiaire signé en MD2**

*En bref :* MD2 est cassé ; un faux certificat peut être fabriqué avec la même signature.

**Comprendre la faille**

- *Ce que c'est :* Un certificat intermédiaire de la PKI est signé avec l'algorithme de hachage MD2, cassé.
- *Comment un attaquant l'exploite :* Un attaquant peut fabriquer un faux certificat qui porte une signature valide de cette autorité intermédiaire.
- *Ce qu'il obtient :* Il émet des certificats reconnus comme légitimes (sites, authentification, signature de code).

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD2RootCert

**Certificat racine signé en MD2**

*En bref :* Algorithme de hachage obsolète ; pour une racine, le risque est plus limité mais le certificat doit être remplacé.

**Comprendre la faille**

- *Ce que c'est :* Un certificat racine est signé avec MD2.
- *Comment un attaquant l'exploite :* La signature d'une racine est peu exploitable puisqu'elle est déjà de confiance, mais c'est le signe d'une PKI très ancienne aux pratiques dépassées.
- *Ce qu'il obtient :* Risque limité, mais la PKI doit être modernisée et ce certificat remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD4IntermediateCert

**Certificat intermédiaire signé en MD4**

*En bref :* MD4 est cassé ; un faux certificat peut être fabriqué avec la même signature.

**Comprendre la faille**

- *Ce que c'est :* Un certificat intermédiaire est signé avec MD4, un algorithme cassé.
- *Comment un attaquant l'exploite :* Un attaquant peut fabriquer un faux certificat avec une signature valide de cette autorité.
- *Ce qu'il obtient :* Émission de certificats frauduleux reconnus par vos machines.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD4RootCert

**Certificat racine signé en MD4**

*En bref :* Algorithme de hachage obsolète ; le certificat doit être remplacé.

**Comprendre la faille**

- *Ce que c'est :* Un certificat racine est signé avec MD4.
- *Comment un attaquant l'exploite :* Comme pour MD2, l'attaque directe est limitée pour une racine, mais l'algorithme est cassé.
- *Ce qu'il obtient :* Le certificat doit être remplacé pour garder une PKI fiable.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD5IntermediateCert

**Certificat intermédiaire signé en MD5**

*En bref :* MD5 permet des collisions pratiques ; des faux certificats ont déjà été fabriqués ainsi (Flame).

**Comprendre la faille**

- *Ce que c'est :* Un certificat intermédiaire est signé avec MD5, qui permet des collisions pratiques.
- *Comment un attaquant l'exploite :* Des attaquants ont déjà fabriqué de faux certificats par collision MD5 (logiciel espion Flame en 2012 pour signer de fausses mises à jour Windows).
- *Ce qu'il obtient :* Émission de certificats frauduleux, y compris pour signer du code.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD5RootCert

**Certificat racine signé en MD5**

*En bref :* Algorithme de hachage obsolète ; le certificat doit être remplacé.

**Comprendre la faille**

- *Ce que c'est :* Un certificat racine est signé avec MD5.
- *Comment un attaquant l'exploite :* La signature d'une racine est peu exploitable, mais l'algorithme est cassé et signale une PKI vieillissante.
- *Ce qu'il obtient :* Le certificat doit être remplacé lors du renouvellement de la PKI.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MembershipEveryone

**Une GPO ajoute « tout le monde » dans un groupe local sensible**

*En bref :* Une GPO place Everyone / Authenticated Users dans un groupe local (Administrateurs, Bureau à distance…) : tous les utilisateurs du domaine obtiennent ces droits sur les machines visées.

**Comprendre la faille**

- *Ce que c'est :* Une GPO ajoute « Tout le monde » ou « Utilisateurs authentifiés » dans un groupe local sensible (Administrateurs, Utilisateurs du Bureau à distance…).
- *Comment un attaquant l'exploite :* N'importe quel compte du domaine se connecte aux machines visées avec ces droits, par exemple en administrateur local.
- *Ce qu'il obtient :* Vol des identifiants présents sur ces machines et propagation dans le réseau.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Modifier la GPO citée pour remplacer le groupe large par un groupe ciblé.

**Précautions :**

- Identifier qui utilise réellement ces accès avant de les retirer.

**Vérification :** La GPO ne contient plus de membre Everyone / Authenticated Users / Domain Users dans un groupe local sensible.

### A-MinPwdLen

**Longueur minimale des mots de passe trop courte**

*En bref :* Des mots de passe de moins de 8 caractères se cassent en quelques minutes hors ligne.

**Comprendre la faille**

- *Ce que c'est :* La politique de mot de passe du domaine autorise des mots de passe de moins de 8 caractères.
- *Comment un attaquant l'exploite :* L'attaquant teste des mots de passe courts et courants sur tous les comptes (password spraying), ou casse hors ligne les empreintes récupérées (hashcat) : un mot de passe de 7 caractères tombe en quelques minutes.
- *Ce qu'il obtient :* Prise de comptes utilisateurs, parfois privilégiés, en très peu de temps.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Fixer la longueur minimale à 12 caractères minimum (recommandation ANSSI) dans la Default Domain Policy ou via FGPP.
2. Communiquer auprès des utilisateurs avant l'expiration suivante.

**Précautions :**

- Le changement ne s'applique qu'au prochain changement de mot de passe.

**Vérification :** (Get-ADDefaultDomainPasswordPolicy).MinPasswordLength &gt;= 12.

### A-NTFRSOnSysvol

**SYSVOL encore répliqué avec l'ancien protocole NTFRS**

*En bref :* NTFRS est obsolète, non supporté et peu fiable ; il empêche aussi de monter en version de DC.

**Comprendre la faille**

- *Ce que c'est :* Le partage SYSVOL est encore répliqué avec NTFRS, l'ancien protocole remplacé par DFSR.
- *Comment un attaquant l'exploite :* Pas d'attaque directe : NTFRS n'est plus supporté et peut répliquer des GPO incohérentes entre DC.
- *Ce qu'il obtient :* Il bloque l'ajout de contrôleurs de domaine récents (Windows Server 2019 et plus) et la montée de version.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Migrer SYSVOL de FRS vers DFSR avec dfsrmig (états Prepared, Redirected, Eliminated).

**Précautions :**

- Vérifier la santé de la réplication avant chaque étape ; prévoir une fenêtre de maintenance.

**Vérification :** dfsrmig /getglobalstate renvoie « Eliminated ».

### A-NoGPOLLMNR

**Protocole LLMNR non désactivé**

*En bref :* LLMNR permet à un attaquant sur le réseau local de répondre à la place d'un serveur et de récupérer les empreintes de mots de passe (outil Responder). C'est l'attaque n°1 des tests d'intrusion internes.

**Comprendre la faille**

- *Ce que c'est :* Le protocole LLMNR n'est pas désactivé : quand un nom n'est pas trouvé dans le DNS, les postes demandent à tout le réseau local qui le possède.
- *Comment un attaquant l'exploite :* Avec Responder, l'attaquant répond « c'est moi » à ces demandes ; le poste s'authentifie alors chez lui et lui envoie l'empreinte NTLM de l'utilisateur.
- *Ce qu'il obtient :* Il casse cette empreinte ou la relaie vers un autre serveur pour accéder aux ressources de l'utilisateur.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Désactiver la résolution de noms multidiffusion » dans une GPO appliquée à tout le domaine.
2. Désactiver aussi NetBIOS sur TCP/IP (DHCP ou script) dans la mesure du possible.

**Vérification :** EnableMulticast = 0 dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows NT\\DNSClient.

### A-NoNetSessionHardening

**Énumération des sessions réseau ouverte (NetCease absent)**

*En bref :* N'importe quel utilisateur peut savoir où sont connectés les administrateurs, ce qui guide les attaquants (BloodHound).

**Comprendre la faille**

- *Ce que c'est :* N'importe quel utilisateur peut lister les sessions ouvertes sur les serveurs et contrôleurs de domaine (absence du durcissement NetCease).
- *Comment un attaquant l'exploite :* BloodHound (collecteur SharpHound) utilise cette information pour savoir sur quelle machine chaque administrateur est connecté.
- *Ce qu'il obtient :* L'attaquant sait précisément quelle machine compromettre pour voler les identifiants d'un administrateur.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Restreindre l'énumération SrvsvcSessionInfo aux administrateurs (script NetCease ou GPO registre).

**Vérification :** La valeur SrvsvcSessionInfo du registre LanmanServer\\DefaultSecurity est durcie.

### A-NoServicePolicy

**Pas de politique de mot de passe dédiée aux comptes de service**

*En bref :* Les comptes de service ont souvent des mots de passe faibles et jamais changés, cible du Kerberoasting.

**Comprendre la faille**

- *Ce que c'est :* Aucune stratégie de mot de passe affinée n'impose des mots de passe longs (20 caractères et plus) aux comptes de service.
- *Comment un attaquant l'exploite :* Les comptes de service ont souvent un mot de passe court et jamais changé ; l'attaquant les cible par Kerberoasting et casse leur mot de passe hors ligne.
- *Ce qu'il obtient :* Prise de comptes de service, souvent administrateurs de serveurs ou de bases de données.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer une stratégie de mot de passe affinée (FGPP) exigeant 20+ caractères pour les comptes de service.
2. Migrer les comptes de service vers des gMSA quand c'est possible.

**Vérification :** Get-ADFineGrainedPasswordPolicy liste une stratégie appliquée au groupe des comptes de service.

### A-NotEnoughDC

**Un seul contrôleur de domaine**

*En bref :* La panne de l'unique DC arrête toute l'entreprise (authentification, GPO, DNS).

**Comprendre la faille**

- *Ce que c'est :* Le domaine n'a qu'un seul contrôleur de domaine.
- *Comment un attaquant l'exploite :* Pas d'attaque directe : une panne, une corruption ou un rançongiciel sur ce serveur arrête tout (connexions, GPO, DNS).
- *Ce qu'il obtient :* Interruption complète de l'activité jusqu'à la restauration ; dans un lab, ce point peut être accepté.

Gravité **Moyenne** · Impact production **Faible** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer au moins un second contrôleur de domaine sur un autre hôte physique.

**Vérification :** (Get-ADDomainController -Filter *).Count &gt;= 2.

### A-NullSession

**Lecture de l'annuaire possible sans compte (session nulle)**

*En bref :* Un attaquant sans identifiant récupère la liste des utilisateurs, groupes et la politique de mot de passe.

**Comprendre la faille**

- *Ce que c'est :* L'annuaire peut être lu sans compte, par une « session nulle » (connexion anonyme).
- *Comment un attaquant l'exploite :* L'attaquant récupère sans identifiant la liste des utilisateurs, des groupes et la politique de mot de passe (enum4linux, rpcclient).
- *Ce qu'il obtient :* Il prépare une attaque par mot de passe calibrée pour ne pas déclencher les verrouillages.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Corriger les règles qui en sont la cause (A-PreWin2000Anonymous, A-DsHeuristicsAnonymous, A-AnonymousAuthorizedGPO).
2. Vérifier avec le mode scanner de PingCastle ou rpcclient -U "" -N.

**Vérification :** Une session anonyme ne permet plus d'énumérer les utilisateurs.

**À traiter après :** A-PreWin2000Anonymous, A-DsHeuristicsAnonymous, A-AnonymousAuthorizedGPO

### A-PreWin2000Anonymous

**Groupe « Accès compatible pré-Windows 2000 » contenant Anonyme/Tout le monde**

*En bref :* Ce groupe donne un droit de lecture large sur l'annuaire ; avec Anonyme dedans, l'annuaire est lisible sans compte.

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Accès compatible pré-Windows 2000 » contient « Anonyme » ou « Tout le monde ».
- *Comment un attaquant l'exploite :* Ce groupe a un droit de lecture large sur les comptes : l'attaquant lit l'annuaire sans aucun compte.
- *Ce qu'il obtient :* Reconnaissance complète du domaine sans identifiant.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer Everyone et Anonymous Logon du groupe en gardant Authenticated Users.
2. Redémarrer les DC (ou attendre le rafraîchissement des jetons) pour prise en compte.

**Vérification :** Get-ADGroupMember « Pre-Windows 2000 Compatible Access » ne contient plus S-1-1-0 ni S-1-5-7.

### A-PreWin2000AuthenticatedUsers

**Groupe « Accès compatible pré-Windows 2000 » contenant Authenticated Users**

*En bref :* Configuration héritée qui donne plus de droits de lecture que nécessaire à tous les utilisateurs.

**Comprendre la faille**

- *Ce que c'est :* Le groupe « Accès compatible pré-Windows 2000 » contient « Utilisateurs authentifiés », un réglage hérité des anciennes installations.
- *Comment un attaquant l'exploite :* Tout compte du domaine obtient des droits de lecture plus larges que nécessaire sur les autres comptes.
- *Ce qu'il obtient :* Reconnaissance facilitée pour un attaquant qui a compromis n'importe quel compte.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer Authenticated Users du groupe (recommandation avancée).

**Précautions :**

- Certaines applications anciennes lisant des attributs utilisateurs peuvent échouer ; tester d'abord.

**Vérification :** Le groupe est vide.

**À traiter après :** A-PreWin2000Anonymous

### A-PreWin2000Other

**Membres inhabituels dans le groupe « Accès compatible pré-Windows 2000 »**

*En bref :* Des comptes ont été ajoutés à ce groupe et disposent d'un droit de lecture étendu sur l'annuaire.

**Comprendre la faille**

- *Ce que c'est :* Des comptes ou groupes inhabituels ont été ajoutés au groupe « Accès compatible pré-Windows 2000 ».
- *Comment un attaquant l'exploite :* Ils disposent d'un droit de lecture étendu sur l'annuaire ; c'est parfois la trace d'un ancien besoin applicatif oublié.
- *Ce qu'il obtient :* Des comptes peuvent lire plus d'informations que nécessaire.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer les membres ajoutés en gardant Authenticated Users, puis redémarrer les DC.

**Vérification :** Le groupe ne contient plus que Authenticated Users.

### A-ProtectedUsers

**Groupe Protected Users absent**

*En bref :* Ce groupe apporte des protections fortes aux comptes sensibles ; son absence signale un schéma ou des DC trop anciens.

**Comprendre la faille**

- *Ce que c'est :* Le groupe Protected Users n'existe pas dans le domaine, ce qui signale des contrôleurs de domaine ou un niveau fonctionnel trop anciens.
- *Comment un attaquant l'exploite :* Les comptes sensibles ne peuvent pas bénéficier de ses protections : leurs identifiants peuvent être mis en cache, utilisés en NTLM et délégués.
- *Ce qu'il obtient :* Le vol des identifiants des administrateurs reste plus facile (Mimikatz, pass-the-hash).

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Transférer le rôle PDC à un DC Windows Server 2012 R2 ou plus récent ; le groupe est alors créé automatiquement.

**Vérification :** Get-ADGroup "$((Get-ADDomain).DomainSID)-525" renvoie le groupe Protected Users.

### A-PwdGPO

**Mot de passe présent dans une GPO**

*En bref :* Les mots de passe des préférences GPO sont chiffrés avec une clé publiée par Microsoft : tout utilisateur du domaine peut les lire en clair. Ils doivent être considérés comme compromis.

**Comprendre la faille**

- *Ce que c'est :* Des préférences de GPO contiennent des mots de passe (attribut cpassword), par exemple pour créer un compte administrateur local.
- *Comment un attaquant l'exploite :* Microsoft a publié en 2012 la clé de chiffrement utilisée : tout utilisateur du domaine lit ces fichiers dans SYSVOL et déchiffre les mots de passe (gpp-decrypt, Get-GPPPassword).
- *Ce qu'il obtient :* Récupération immédiate de mots de passe, souvent administrateur local sur tout le parc.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Supprimer l'élément de préférence contenant le mot de passe (fichier Groups.xml, Services.xml…).
2. Changer immédiatement le mot de passe exposé partout où il est utilisé.
3. Remplacer l'usage par LAPS s'il s'agit de l'administrateur local.

**Vérification :** Aucun attribut cpassword dans \\\\&lt;domaine&gt;\\SYSVOL (findstr /S /I cpassword).

### A-ReversiblePwd

**Une GPO active le stockage réversible des mots de passe**

*En bref :* Les mots de passe sont stockés de manière déchiffrable, c'est-à-dire quasiment en clair dans l'annuaire.

**Comprendre la faille**

- *Ce que c'est :* Une GPO active le stockage des mots de passe avec un chiffrement réversible.
- *Comment un attaquant l'exploite :* Un attaquant qui obtient la base AD (DCSync) lit directement les mots de passe en clair des comptes concernés.
- *Ce qu'il obtient :* Réutilisation de ces mots de passe sur d'autres applications et services.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver « Enregistrer les mots de passe en utilisant un chiffrement réversible » dans la GPO citée.
2. Faire changer le mot de passe des comptes concernés.

**Vérification :** (Get-ADDefaultDomainPasswordPolicy).ReversibleEncryptionEnabled vaut False.

### A-RootDseAnonBinding

**Liaison anonyme au RootDSE autorisée**

*En bref :* Un anonyme peut interroger les informations de base de l'annuaire (noms, versions), utiles à la reconnaissance.

**Comprendre la faille**

- *Ce que c'est :* Les liaisons anonymes au RootDSE, l'entrée de base de l'annuaire, sont autorisées.
- *Comment un attaquant l'exploite :* Sans compte, l'attaquant lit le nom du domaine, la version des DC et les fonctionnalités supportées.
- *Ce qu'il obtient :* Informations utiles à la reconnaissance ; le risque reste limité, l'accès étant nécessaire au fonctionnement de certains clients.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Ajouter « DenyUnauthenticatedBind=1 » à msDS-Other-Settings (CN=Directory Service,…).

**Précautions :**

- Certains équipements découvrent le domaine via un RootDSE anonyme ; tester.

**Vérification :** msDS-Other-Settings contient DenyUnauthenticatedBind=1.

### A-SHA0IntermediateCert

**Certificat intermédiaire signé en SHA-0**

*En bref :* SHA-0 est cassé ; un faux certificat peut être fabriqué.

**Comprendre la faille**

- *Ce que c'est :* Un certificat intermédiaire est signé avec SHA-0, un algorithme cassé.
- *Comment un attaquant l'exploite :* Un attaquant peut fabriquer un faux certificat avec une signature valide de cette autorité.
- *Ce qu'il obtient :* Émission de certificats frauduleux reconnus par vos machines.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA0RootCert

**Certificat racine signé en SHA-0**

*En bref :* Algorithme obsolète ; le certificat doit être remplacé.

**Comprendre la faille**

- *Ce que c'est :* Un certificat racine est signé avec SHA-0.
- *Comment un attaquant l'exploite :* L'attaque directe est limitée pour une racine, mais l'algorithme est cassé.
- *Ce qu'il obtient :* Le certificat doit être remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA1IntermediateCert

**Certificat intermédiaire signé en SHA-1**

*En bref :* SHA-1 permet des collisions démontrées ; il n'est plus accepté par les navigateurs.

**Comprendre la faille**

- *Ce que c'est :* Un certificat intermédiaire est signé avec SHA-1, pour lequel des collisions ont été démontrées (SHAttered, 2017).
- *Comment un attaquant l'exploite :* Avec des moyens importants, un attaquant peut fabriquer un faux certificat signé par cette autorité.
- *Ce qu'il obtient :* Risque de certificats frauduleux, et refus progressif de ces certificats par les navigateurs et systèmes.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Réémettre le certificat intermédiaire en SHA-256 puis retirer l'ancien de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA1RootCert

**Certificat racine signé en SHA-1**

*En bref :* Algorithme déprécié ; à remplacer lors du prochain renouvellement de la PKI.

**Comprendre la faille**

- *Ce que c'est :* Un certificat racine est signé avec SHA-1.
- *Comment un attaquant l'exploite :* La signature de la racine elle-même est peu exploitable, mais l'algorithme est déprécié.
- *Ce qu'il obtient :* À remplacer lors du prochain renouvellement de la PKI.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Planifier le renouvellement de la racine en SHA-256 et retirer l'ancienne de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SMB2SignatureNotEnabled

**Signature SMB non activée sur les contrôleurs de domaine**

*En bref :* Sans signature SMB, un attaquant peut relayer ou modifier les échanges de fichiers (y compris les GPO).

**Comprendre la faille**

- *Ce que c'est :* La signature SMB n'est pas activée sur les contrôleurs de domaine.
- *Comment un attaquant l'exploite :* Un attaquant sur le réseau intercepte ou relaie les connexions SMB (ntlmrelayx), et peut modifier les fichiers échangés, y compris les GPO téléchargées depuis SYSVOL.
- *Ce qu'il obtient :* Prise de contrôle de sessions et injection de fausses GPO.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Serveur réseau Microsoft - communications signées numériquement (lorsque le client l'accepte) ».

**Vérification :** EnableSecuritySignature = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\LanmanServer\\Parameters.

### A-SMB2SignatureNotRequired

**Signature SMB non exigée sur les contrôleurs de domaine**

*En bref :* Tant que la signature n'est pas obligatoire, un attaquant peut forcer une session non signée et la relayer.

**Comprendre la faille**

- *Ce que c'est :* La signature SMB est proposée mais pas exigée sur les contrôleurs de domaine.
- *Comment un attaquant l'exploite :* Tant qu'elle n'est pas obligatoire, l'attaquant négocie une session non signée et relaie une authentification capturée vers le DC (ntlmrelayx).
- *Ce qu'il obtient :* Il accède au DC avec les droits de la victime.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Activer « Serveur réseau Microsoft - communications signées numériquement (toujours) » sur l'OU Domain Controllers.

**Précautions :**

- Très vieux clients SMB (imprimantes, NAS) peuvent ne plus accéder aux partages SYSVOL/NETLOGON.

**Vérification :** RequireSecuritySignature = 1 dans LanmanServer\\Parameters sur les DC.

**À traiter après :** A-SMB2SignatureNotEnabled

### A-SmartCardPwdRotation

**Rotation automatique des secrets des comptes carte à puce désactivée**

*En bref :* Le secret NTLM des comptes « carte à puce obligatoire » ne change jamais ; s'il est volé, il reste valable à vie.

**Comprendre la faille**

- *Ce que c'est :* La rotation automatique des secrets des comptes « carte à puce obligatoire » est désactivée.
- *Comment un attaquant l'exploite :* Ces comptes ont un secret NTLM caché que l'utilisateur ne connaît pas ; l'attaquant qui l'a volé une fois (Mimikatz) le réutilise indéfiniment (pass-the-hash).
- *Ce qu'il obtient :* Accès permanent au compte, même si la carte à puce est retirée ou remplacée.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Vérifier le niveau fonctionnel (Windows Server 2016 minimum).
2. Mettre msDS-ExpirePasswordsOnSmartCardOnlyAccounts à TRUE à la racine du domaine.

**Vérification :** Get-ADObject &lt;racine&gt; -Properties msDS-ExpirePasswordsOnSmartCardOnlyAccounts renvoie True.

### A-SmartCardRequired

**Comptes carte à puce dont le secret n'a pas changé depuis longtemps**

*En bref :* Ces comptes possèdent un secret NTLM caché qui ne change pas ; volé une fois, il donne un accès permanent.

**Comprendre la faille**

- *Ce que c'est :* Des comptes « carte à puce obligatoire » ont un secret NTLM qui n'a pas changé depuis longtemps.
- *Comment un attaquant l'exploite :* Ce secret, volé une fois sur une machine (Mimikatz), permet de s'authentifier sans la carte (pass-the-hash).
- *Ce qu'il obtient :* Accès durable au compte, souvent privilégié, sans avoir la carte à puce.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Activer la rotation automatique (A-SmartCardPwdRotation).
2. Pour un effet immédiat, décocher puis recocher « carte à puce requise » afin de régénérer le secret.

**Vérification :** pwdLastSet des comptes concernés est récent.

**À traiter après :** A-SmartCardPwdRotation

### A-UnixPwd

**Mots de passe stockés dans les attributs unixUserPassword / userPassword**

*En bref :* Ces attributs peuvent contenir des mots de passe lisibles par d'autres utilisateurs de l'annuaire.

**Comprendre la faille**

- *Ce que c'est :* Des mots de passe sont stockés dans les attributs unixUserPassword ou userPassword des comptes.
- *Comment un attaquant l'exploite :* Ces attributs sont souvent lisibles par d'autres utilisateurs : l'attaquant les récupère par une simple requête LDAP.
- *Ce qu'il obtient :* Il obtient des mots de passe, parfois en clair, et les réutilise.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider les attributs unixUserPassword et userPassword des comptes listés.
2. Changer le mot de passe des comptes concernés.

**Précautions :**

- Vérifier qu'aucun système Unix/Linux ne s'appuie encore sur ces attributs.

**Vérification :** Get-ADUser -LDAPFilter "(\|(unixUserPassword=*)(userPassword=*))" ne renvoie rien.

### A-WSUS-SslProtocol

**Serveur WSUS utilisant des protocoles SSL obsolètes**

*En bref :* Les mises à jour peuvent être interceptées et altérées si le canal chiffré est faible.

**Comprendre la faille**

- *Ce que c'est :* Le serveur WSUS accepte des protocoles SSL/TLS obsolètes.
- *Comment un attaquant l'exploite :* Un attaquant placé sur le réseau peut affaiblir le chiffrement et tenter d'intercepter ou modifier les mises à jour.
- *Ce qu'il obtient :* Risque d'injection de fausses mises à jour exécutées en SYSTEM sur les postes.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver SSL 2.0/3.0 (et idéalement TLS 1.0/1.1) sur le serveur WSUS puis redémarrer.

**Vérification :** Les clés SCHANNEL du serveur WSUS désactivent les protocoles obsolètes.

### A-WeakRSARootCert

**Certificat avec une clé RSA inférieure à 1024 bits**

*En bref :* Une clé RSA aussi courte peut être cassée ; le certificat n'offre plus aucune garantie.

**Comprendre la faille**

- *Ce que c'est :* Un certificat utilise une clé RSA de moins de 1024 bits.
- *Comment un attaquant l'exploite :* Une clé aussi courte peut être factorisée avec des moyens raisonnables ; l'attaquant retrouve alors la clé privée.
- *Ce qu'il obtient :* Il se fait passer pour le détenteur du certificat ou émet de faux certificats.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO et réémettre les certificats dépendants avec une clé d'au moins 2048 bits.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-WeakRSARootCert2

**Certificat avec une clé RSA entre 1024 et 2048 bits**

*En bref :* Ces clés sont considérées comme trop faibles pour une utilisation à long terme.

**Comprendre la faille**

- *Ce que c'est :* Un certificat utilise une clé RSA entre 1024 et 2048 bits.
- *Comment un attaquant l'exploite :* Ces clés ne sont pas cassées en pratique, mais ne sont plus considérées comme sûres sur le long terme.
- *Ce qu'il obtient :* Le certificat doit être remplacé par une clé de 2048 bits ou plus lors du prochain renouvellement.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Planifier le remplacement par un certificat RSA 2048 bits minimum puis retirer l'ancien de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.
