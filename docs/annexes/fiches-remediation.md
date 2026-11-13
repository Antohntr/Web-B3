# Fiches de remédiation PingCastle

187 règles couvertes. Document généré automatiquement depuis `data/remediation/*.yaml` par `tools/export_fiches_markdown.py` : ne pas modifier à la main.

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

*Pourquoi c'est dangereux :* Par défaut, chaque utilisateur peut créer 10 comptes ordinateurs (MachineAccountQuota). Un attaquant s'en sert dans de nombreuses attaques (RBCD, relais, noPac).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Passer ms-DS-MachineAccountQuota à 0.
2. Déléguer le droit de joindre des postes à un groupe de techniciens sur l'OU des ordinateurs.

**Précautions :**

- Les techniciens qui joignaient des postes avec un compte standard devront utiliser le groupe délégué.

**Vérification :** (Get-ADDomain \| Get-ADObject -Properties ms-DS-MachineAccountQuota).'ms-DS-MachineAccountQuota' vaut 0.

### S-ADRegistrationSchema

**Classe du schéma permettant de créer des objets arbitraires**

*Pourquoi c'est dangereux :* Une modification du schéma (possSuperior) permet de créer des comptes ordinateurs ou utilisateurs là où ce ne devrait pas être possible.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer « computer » ou « user » de l'attribut possSuperior de la classe concernée (script fourni par PingCastle).

**Précautions :**

- Modification du schéma, irréversible : sauvegarder la forêt et tester en préproduction.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-AesNotEnabled

**Comptes de service sans chiffrement Kerberos AES**

*Pourquoi c'est dangereux :* Sans AES, les tickets utilisent RC4, plus facile à casser (Kerberoasting). Microsoft retire RC4 par défaut à partir de 2026 : ces services risquent aussi de tomber en panne.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Activer AES128 et AES256 (msDS-SupportedEncryptionTypes = 24) sur les comptes listés.
2. Changer ensuite le mot de passe du compte pour générer les clés AES.

**Précautions :**

- Vérifier que l'application derrière le compte supporte AES (vieux Java, keytabs Linux à régénérer).

**Vérification :** msDS-SupportedEncryptionTypes des comptes listés contient 0x18.

### S-C-Inactive

**Ordinateurs inactifs**

*Pourquoi c'est dangereux :* Des postes ou serveurs disparus restent actifs dans l'annuaire ; leurs comptes peuvent être réutilisés par un attaquant.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver les comptes ordinateurs sans connexion depuis plus de 180 jours et les déplacer dans une OU « À supprimer ».
2. Les supprimer après une période d'observation (ex. 30 jours sans réclamation).

**Précautions :**

- Exclure les machines rarement allumées mais légitimes (PC de secours, serveurs de PRA).

**Vérification :** Search-ADAccount -AccountInactive -ComputersOnly -TimeSpan 180 \| Where Enabled ne renvoie rien.

### S-C-PrimaryGroup

**Ordinateurs avec un groupe principal inhabituel**

*Pourquoi c'est dangereux :* Le groupe principal permet de cacher une appartenance à un groupe (même admin) qui n'apparaît pas dans la liste des membres.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre primaryGroupID à 515 (Domain Computers) pour les ordinateurs, 516/521 pour les DC.

**Précautions :**

- Une valeur anormale peut être une trace de compromission ; investiguer.

**Vérification :** Aucun ordinateur n'a un primaryGroupID différent de 515, 516 ou 521.

### S-C-Reversible

**Comptes ordinateurs avec mot de passe à chiffrement réversible**

*Pourquoi c'est dangereux :* Le mot de passe est stocké de manière déchiffrable dans l'annuaire.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le drapeau ENCRYPTED_TEXT_PWD_ALLOWED (0x80) des comptes listés.
2. Le secret en clair disparaît au prochain changement de mot de passe machine.

**Vérification :** Get-ADComputer -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=128)" ne renvoie rien.

### S-DC-2000

**Contrôleur de domaine sous Windows 2000**

*Pourquoi c'est dangereux :* Système abandonné depuis 2010, truffé de failles critiques connues et sans correctif.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows 2000.

### S-DC-2003

**Contrôleur de domaine sous Windows Server 2003**

*Pourquoi c'est dangereux :* Système abandonné depuis 2015, vulnérable à de nombreuses failles exploitées (MS17-010…).

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2003.

### S-DC-2008

**Contrôleur de domaine sous Windows Server 2008**

*Pourquoi c'est dangereux :* Plus de correctifs de sécurité depuis 2020 (hors support étendu payant).

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sur un système supporté, transférer les rôles FSMO, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2008.

### S-DC-2012

**Contrôleur de domaine sous Windows Server 2012**

*Pourquoi c'est dangereux :* Fin du support en octobre 2023 ; les nouvelles failles ne sont plus corrigées.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer un nouveau DC sous Windows Server 2022/2025, transférer les rôles, puis rétrograder l'ancien.

**Vérification :** Plus aucun DC sous Windows Server 2012.

### S-DC-Inactive

**Contrôleur de domaine inactif**

*Pourquoi c'est dangereux :* Un DC déclaré mais disparu perturbe la réplication et peut laisser des objets et secrets orphelins.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Si le DC n'existe plus, faire un nettoyage des métadonnées (ntdsutil ou console Sites et services).

**Précautions :**

- S'assurer que le DC ne détenait pas de rôle FSMO ; sinon, les saisir sur un DC sain.

**Vérification :** Le DC n'apparaît plus dans Get-ADDomainController -Filter *.

### S-DC-NotUpdated

**Contrôleurs de domaine non mis à jour depuis plus de 6 mois**

*Pourquoi c'est dangereux :* Un DC non patché est exposé à des failles publiques permettant de prendre le domaine en quelques minutes.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer les mises à jour cumulatives sur chaque DC, un par un, avec redémarrage.
2. Mettre en place un créneau mensuel de mise à jour.

**Précautions :**

- Ne jamais redémarrer tous les DC en même temps ; vérifier la réplication entre chaque.

**Vérification :** La date de dernier démarrage de chaque DC a moins d'un mois.

### S-DC-SubnetMissing

**Sous-réseaux non déclarés dans Sites et services**

*Pourquoi c'est dangereux :* Les machines ne savent pas quel DC est le plus proche ; authentification lente et comportements imprévisibles.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Déclarer les sous-réseaux manquants et les associer au bon site AD.

**Vérification :** Plus d'événements NETLOGON 5807 sur les DC.

### S-DCRegistration

**Contrôleur de domaine mal enregistré**

*Pourquoi c'est dangereux :* Un objet DC incohérent peut provenir d'une mauvaise manipulation… ou d'une attaque (DCShadow).

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Analyser l'anomalie signalée (userAccountControl, objet de configuration manquant).
2. Corriger l'attribut ou nettoyer l'objet selon le cas ; investiguer une possible compromission.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-DefaultOUChanged

**Emplacement par défaut des nouveaux comptes modifié**

*Pourquoi c'est dangereux :* Information - les nouveaux comptes sont créés dans une OU personnalisée ; à vérifier que c'est voulu.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que l'OU cible est protégée et soumise aux bonnes GPO ; sinon revenir au défaut avec redircmp / redirusr.

**Vérification :** L'emplacement par défaut est documenté et maîtrisé.

### S-DefenderASR

**Règles Defender ASR (réduction de surface d'attaque) non activées**

*Pourquoi c'est dangereux :* Les règles ASR bloquent des techniques courantes (macros malveillantes, vol d'identifiants LSASS).

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Activer les règles ASR recommandées en mode Audit via GPO, analyser 2 semaines, puis passer en Blocage.

**Précautions :**

- Le mode blocage peut gêner certaines macros métier ; commencer en audit.

**Vérification :** Get-MpPreference \| Select AttackSurfaceReductionRules_Ids liste les règles.

### S-DesEnabled

**Comptes autorisant le chiffrement Kerberos DES**

*Pourquoi c'est dangereux :* DES se casse en quelques heures ; un ticket chiffré en DES révèle rapidement le secret du compte.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « Utiliser les types de chiffrement DES Kerberos pour ce compte » (USE_DES_KEY_ONLY, 0x200000).
2. Retirer les bits DES de msDS-SupportedEncryptionTypes.

**Vérification :** Get-ADObject -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=2097152)" ne renvoie rien.

### S-Duplicate

**Objets en double dans l'annuaire**

*Pourquoi c'est dangereux :* Des doublons (conflits de réplication CNF) indiquent des erreurs de processus et créent des ambiguïtés exploitables.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Lister les objets *CNF:* et les doublons de sAMAccountName, puis supprimer l'exemplaire en trop.

**Vérification :** Get-ADObject -LDAPFilter "(cn=*\\0ACNF:*)" ne renvoie rien.

### S-FirewallScript

**Moteurs de script autorisés à se connecter à Internet**

*Pourquoi c'est dangereux :* Les malwares utilisent PowerShell, wscript ou mshta pour télécharger leur charge depuis Internet.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer par GPO des règles de pare-feu sortantes bloquant wscript, cscript, mshta, powershell vers Internet (hors réseaux internes).

**Précautions :**

- Certains scripts d'administration légitimes accèdent à Internet ; prévoir des exceptions.

**Vérification :** Les règles sont visibles dans Get-NetFirewallRule -PolicyStore ActiveStore.

### S-FolderOptions

**Fichiers de script exécutés par un simple double-clic**

*Pourquoi c'est dangereux :* Un utilisateur qui ouvre une pièce jointe .js ou .vbs exécute du code au lieu de l'afficher.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Par GPO (Préférences &gt; Options des dossiers), associer .js, .jse, .vbs, .vbe, .wsf, .hta à Notepad.

**Vérification :** Double-cliquer un .vbs de test ouvre le Bloc-notes.

### S-FunctionalLevel1

**Niveau fonctionnel du domaine ou de la forêt très ancien**

*Pourquoi c'est dangereux :* Un niveau fonctionnel ancien prive le domaine de protections majeures (AES, Protected Users, Kerberos durci).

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

*Pourquoi c'est dangereux :* Certaines protections (Protected Users côté DC, politiques d'authentification) ne sont pas disponibles.

Gravité **Faible** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Élever le niveau fonctionnel après remplacement des DC anciens.

**Vérification :** (Get-ADDomain).DomainMode au niveau visé.

**À traiter après :** S-DC-2008, S-DC-2012

### S-FunctionalLevel4

**Niveau fonctionnel antérieur à Windows Server 2016**

*Pourquoi c'est dangereux :* Des protections récentes (rotation automatique des secrets carte à puce, PAM) ne sont pas disponibles.

Gravité **Faible** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Élever le niveau fonctionnel à Windows Server 2016 après remplacement des DC anciens.

**Vérification :** (Get-ADDomain).DomainMode = Windows2016Domain ou plus.

**À traiter après :** S-DC-2012

### S-Inactive

**Comptes utilisateurs inactifs**

*Pourquoi c'est dangereux :* Comptes d'anciens salariés ou prestataires encore actifs : personne ne remarquera qu'un attaquant les utilise.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver les comptes sans connexion depuis plus de 90 jours et les déplacer dans une OU « À supprimer ».
2. Supprimer après une période d'observation et validation RH.

**Précautions :**

- Exclure les comptes de service, krbtgt, Invité et les comptes en congé longue durée.

**Vérification :** Search-ADAccount -AccountInactive -UsersOnly -TimeSpan 90 \| Where Enabled ne renvoie rien.

### S-JavaSchema

**Extension de schéma Java (RFC 2713) présente**

*Pourquoi c'est dangereux :* Des objets Java stockés dans l'annuaire peuvent être utilisés pour faire exécuter du code par une application Java (type Log4Shell).

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier qu'aucun objet n'utilise les attributs javaCodebase / javaSerializedData.
2. Dans les applications Java, régler com.sun.jndi.ldap.object.trustURLCodebase à false.

**Vérification :** Aucun objet avec javaCodebase renseigné.

### S-KerberosArmoring

**Blindage Kerberos (FAST) non activé côté clients**

*Pourquoi c'est dangereux :* Sans blindage, les échanges Kerberos initiaux sont plus exposés aux attaques hors ligne.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Activer « Prise en charge du client Kerberos pour les revendications, l'authentification composée et le blindage Kerberos ».

**Vérification :** EnableCbacAndArmor = 1 sur les postes.

**À traiter après :** S-KerberosArmoringDC

### S-KerberosArmoringDC

**Blindage Kerberos (FAST) non activé sur les DC**

*Pourquoi c'est dangereux :* Les DC ne proposent pas le blindage Kerberos ; les clients ne peuvent pas en bénéficier.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Activer « Prise en charge du KDC pour les revendications, l'authentification composée et le blindage Kerberos » sur « Pris en charge ».

**Vérification :** EnableCbacAndArmor = 1 sur les DC.

### S-NoPreAuth

**Comptes sans pré-authentification Kerberos (AS-REP Roasting)**

*Pourquoi c'est dangereux :* N'importe qui peut obtenir une réponse chiffrée avec le mot de passe du compte et le casser hors ligne.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « La pré-authentification Kerberos n'est pas nécessaire » (DONT_REQ_PREAUTH, 0x400000).

**Précautions :**

- De rares applications anciennes (Unix) en dépendent ; vérifier avant.

**Vérification :** Get-ADUser -Filter {DoesNotRequirePreAuth -eq $true} ne renvoie rien.

### S-NoPreAuthAdmin

**Comptes administrateurs sans pré-authentification Kerberos**

*Pourquoi c'est dangereux :* Le mot de passe d'un administrateur peut être cassé hors ligne par n'importe quel attaquant.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Rétablir la pré-authentification Kerberos sur les comptes administrateurs listés.
2. Changer leur mot de passe.

**Vérification :** Aucun compte admin avec DoesNotRequirePreAuth à True.

### S-OS-2000

**Ordinateurs sous Windows 2000**

*Pourquoi c'est dangereux :* Système abandonné depuis 2010 ; une seule machine suffit à servir de point d'entrée.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier les machines (script), isoler celles qui doivent rester (VLAN dédié), migrer ou retirer les autres.

**Vérification :** Plus aucun ordinateur actif sous Windows 2000.

### S-OS-2003

**Serveurs sous Windows Server 2003**

*Pourquoi c'est dangereux :* Système abandonné depuis 2015, vulnérable à des failles exploitées massivement (MS17-010).

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler, puis migrer les applications vers un serveur supporté.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2003.

### S-OS-2008

**Serveurs sous Windows Server 2008**

*Pourquoi c'est dangereux :* Plus de correctifs de sécurité publics depuis 2020.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler, puis migrer vers Windows Server 2022/2025.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2008.

### S-OS-2012

**Serveurs sous Windows Server 2012**

*Pourquoi c'est dangereux :* Fin de support en octobre 2023 ; les nouvelles failles ne sont plus corrigées.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis planifier la migration vers Windows Server 2022/2025.

**Vérification :** Plus aucun ordinateur actif sous Windows Server 2012.

### S-OS-NT

**Ordinateurs sous Windows NT**

*Pourquoi c'est dangereux :* Système des années 1990, sans aucune protection moderne ; compromission quasi immédiate.

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler immédiatement du réseau principal, puis remplacer.

**Vérification :** Plus aucun ordinateur actif sous Windows NT.

### S-OS-Vista

**Postes sous Windows Vista**

*Pourquoi c'est dangereux :* Système abandonné depuis 2017, sans correctifs de sécurité.

Gravité **Haute** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis remplacer ou réinstaller les postes sous un Windows supporté.

**Vérification :** Plus aucun ordinateur actif sous Windows Vista.

### S-OS-W10

**Versions de Windows 10/11 plus supportées**

*Pourquoi c'est dangereux :* Une version de Windows 10/11 hors support ne reçoit plus de correctifs de sécurité.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier les versions (script), puis déployer la mise à jour de fonctionnalités vers une version supportée (WSUS, Intune).

**Vérification :** Plus aucune version hors support dans l'inventaire.

### S-OS-Win7

**Postes sous Windows 7**

*Pourquoi c'est dangereux :* Plus de correctifs depuis janvier 2020 (hors ESU payant).

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis migrer les postes vers Windows 11.

**Vérification :** Plus aucun ordinateur actif sous Windows 7.

### S-OS-Win8

**Postes sous Windows 8 / 8.1**

*Pourquoi c'est dangereux :* Plus de correctifs depuis janvier 2023.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier puis migrer les postes vers Windows 11.

**Vérification :** Plus aucun ordinateur actif sous Windows 8.

### S-OS-XP

**Postes sous Windows XP**

*Pourquoi c'est dangereux :* Système abandonné depuis 2014, vulnérable à des vers réseau (WannaCry).

Gravité **Critique** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Inventorier, isoler les machines indispensables (automates, machines-outils) dans un VLAN dédié, remplacer les autres.

**Vérification :** Plus aucun ordinateur actif sous Windows XP sur le réseau principal.

### S-OldNtlm

**Protocoles NTLMv1 et LM encore autorisés**

*Pourquoi c'est dangereux :* Une réponse NTLMv1 capturée sur le réseau se casse en quelques heures (voire instantanément) et donne le mot de passe du compte, y compris celui des DC.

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

*Pourquoi c'est dangereux :* Le groupe principal permet de cacher une appartenance à un groupe sensible ; c'est une technique de persistance connue.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre primaryGroupID à 513 (Domain Users) ou 514 (Domain Guests).

**Précautions :**

- Une valeur 512 (Domain Admins) cachée est un fort indicateur de compromission ; investiguer.

**Vérification :** Aucun utilisateur n'a un primaryGroupID différent de 513 ou 514.

### S-PwdLastSet-45

**Ordinateurs ne changeant plus leur mot de passe machine**

*Pourquoi c'est dangereux :* Un mot de passe machine figé reste exploitable longtemps s'il est volé ; c'est aussi parfois un signe de compromission.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que DisablePasswordChange = 0 et MaximumPasswordAge = 30 sur les postes (GPO).
2. Pour les machines Linux, vérifier la rotation dans sssd/winbind.

**Vérification :** pwdLastSet des ordinateurs actifs a moins de 45 jours.

### S-PwdLastSet-90

**Ordinateurs dont le mot de passe n'a pas changé depuis 3 mois**

*Pourquoi c'est dangereux :* Machines qui ne renouvellent plus leur secret ; possible blocage par GPO ou signe de compromission.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Identifier la cause (GPO, machine éteinte, système non Windows) et corriger.
2. Réinitialiser le compte machine si besoin (Reset-ComputerMachinePassword).

**Vérification :** pwdLastSet des ordinateurs actifs a moins de 90 jours.

**À traiter après :** S-PwdLastSet-45

### S-PwdLastSet-Cluster

**Comptes de cluster dont le mot de passe ne change pas**

*Pourquoi c'est dangereux :* Les secrets des objets de cluster (CNO/VCO) figés depuis des années augmentent la surface d'attaque.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Examiner la configuration et les journaux du cluster ; réparer l'objet cluster (Repair-ClusterNameAccount).

**Vérification :** pwdLastSet des objets cluster est récent.

### S-PwdLastSet-DC

**Contrôleurs de domaine ne changeant plus leur mot de passe machine**

*Pourquoi c'est dangereux :* Le secret d'un DC qui ne change plus permet, s'il est volé, de forger des tickets durablement (Silver Ticket).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Vérifier DisablePasswordChange et MaximumPasswordAge sur les DC ; corriger la GPO en cause.

**Vérification :** pwdLastSet des DC a moins de 45 jours.

### S-PwdNeverExpires

**Comptes dont le mot de passe n'expire jamais**

*Pourquoi c'est dangereux :* Un mot de passe jamais changé peut avoir fuité il y a des années et rester valide.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Comptes humains - retirer « Le mot de passe n'expire jamais » et forcer un changement.
2. Comptes de service - migrer vers des gMSA ou documenter une rotation manuelle.

**Précautions :**

- Retirer l'option sur un compte de service peut provoquer une panne à l'expiration : traiter les comptes de service à part.

**Vérification :** Get-ADUser -Filter {PasswordNeverExpires -eq $true -and Enabled -eq $true} ne renvoie que des comptes documentés.

### S-PwdNotRequired

**Comptes pouvant avoir un mot de passe vide**

*Pourquoi c'est dangereux :* Le drapeau PASSWD_NOTREQD autorise un mot de passe vide ; le compte peut alors être utilisé sans mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau PASSWD_NOTREQD (0x20) des comptes listés (hors comptes de trust).
2. Définir un mot de passe pour les comptes qui n'en ont pas.

**Précautions :**

- Retirer le drapeau sur un compte sans mot de passe échoue : le script le signale.

**Vérification :** Get-ADUser -Filter {PasswordNotRequired -eq $true} ne renvoie rien.

### S-Reversible

**Comptes utilisateurs avec mot de passe à chiffrement réversible**

*Pourquoi c'est dangereux :* Le mot de passe est stocké de façon déchiffrable : un attaquant avec accès à la base AD le lit en clair.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau « Enregistrer le mot de passe en utilisant un chiffrement réversible » (0x80).
2. Forcer le changement de mot de passe pour effacer la version déchiffrable.

**Vérification :** Get-ADUser -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=128)" ne renvoie rien.

### S-SIDHistory

**Attribut SIDHistory encore présent après migration**

*Pourquoi c'est dangereux :* Le SIDHistory donne les droits d'un ancien compte ; un attaquant peut l'utiliser pour se cacher des privilèges.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Réécrire les permissions (partages, ACL) avec les nouveaux SID (re-ACL).
2. Supprimer ensuite l'attribut SIDHistory des objets listés.

**Précautions :**

- Suppression irréversible ; des accès peuvent être perdus si le re-ACL est incomplet.

**Vérification :** Get-ADObject -LDAPFilter "(sIDHistory=*)" ne renvoie rien.

### S-SMB-v1

**SMBv1 activé sur les contrôleurs de domaine**

*Pourquoi c'est dangereux :* SMBv1 est le protocole exploité par WannaCry et NotPetya ; il ne doit plus exister sur un réseau.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Auditer l'usage de SMBv1 (Set-SmbServerConfiguration -AuditSmb1Access $true, événements 3000).
2. Désactiver SMBv1 sur les DC (Set-SmbServerConfiguration -EnableSMB1Protocol $false).

**Précautions :**

- Vieux copieurs « scan to folder », NAS et Windows XP/2003 ne pourront plus accéder aux partages.

**Vérification :** (Get-SmbServerConfiguration).EnableSMB1Protocol vaut False sur chaque DC.

### S-TerminalServicesGPO

**Bonnes pratiques Bureau à distance non appliquées**

*Pourquoi c'est dangereux :* Sessions RDP déconnectées laissées ouvertes indéfiniment et redirections non maîtrisées facilitent le vol de session.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Fixer une limite aux sessions déconnectées (2 h) et inactives (par exemple 4 h) par GPO.
2. Désactiver les redirections inutiles (imprimantes, presse-papiers sur les serveurs sensibles).

**Vérification :** MaxDisconnectionTime est défini dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows NT\\Terminal Services.

### S-Vuln-MS14-068

**DC vulnérable à MS14-068 (forge de ticket Kerberos)**

*Pourquoi c'est dangereux :* N'importe quel utilisateur peut devenir administrateur du domaine en quelques secondes avec un outil public.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer immédiatement les mises à jour de sécurité sur tous les DC.
2. Rechercher des traces d'exploitation passée (événements 4769 anormaux).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-Vuln-MS17_010

**DC vulnérable à MS17-010 (EternalBlue)**

*Pourquoi c'est dangereux :* Faille exploitée par WannaCry - exécution de code à distance sur le DC sans aucun compte.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Appliquer immédiatement les mises à jour de sécurité sur tous les DC.
2. Désactiver SMBv1 (voir S-SMB-v1).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### S-WSUS-HTTP

**WSUS accessible en HTTP**

*Pourquoi c'est dangereux :* Un attaquant sur le réseau peut injecter une fausse mise à jour et exécuter du code en SYSTEM sur les postes.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Configurer WSUS en HTTPS (certificat sur IIS, port 8531).
2. Mettre à jour la GPO « Spécifier l'emplacement intranet du service de mise à jour » avec l'URL HTTPS.

**Vérification :** La valeur WUServer des postes commence par https://.

### S-WSUS-NoPinning

**Épinglage de certificat WSUS désactivé**

*Pourquoi c'est dangereux :* Sans épinglage, un proxy malveillant peut s'interposer entre le poste et WSUS.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Supprimer le paramètre qui désactive l'épinglage (DoNotEnforceEnterpriseTLSCertPinningForUpdateDetection).

**Vérification :** La valeur n'existe plus ou vaut 0 sur les postes.

**À traiter après :** S-WSUS-HTTP

### S-WSUS-UserProxy

**WSUS autorisé à utiliser le proxy de l'utilisateur**

*Pourquoi c'est dangereux :* Un utilisateur (ou un malware) peut définir un proxy et intercepter les mises à jour.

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

*Pourquoi c'est dangereux :* Un compte admin qui reçoit des e-mails peut être piégé par un simple hameçonnage : le pirate obtient directement des droits d'administration.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Séparer les comptes : un compte bureautique (mail, web) et un compte admin dédié sans messagerie.
2. Vider l'attribut mail des comptes administrateurs.

**Vérification :** Aucun membre de groupe privilégié n'a d'attribut mail renseigné.

### P-AdminLogin

**Compte Administrateur natif utilisé au quotidien**

*Pourquoi c'est dangereux :* Le compte Administrateur intégré est la première cible des attaquants ; l'utiliser au quotidien expose son mot de passe sur de nombreuses machines.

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

*Pourquoi c'est dangereux :* Chaque compte admin supplémentaire est une porte d'entrée vers la prise de contrôle totale du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Exporter la liste des membres des groupes privilégiés (script de revue).
2. Valider chaque membre avec son responsable et retirer les droits non justifiés.
3. Mettre en place une délégation fine (OU) pour les tâches courantes.

**Vérification :** Moins de 10 membres cumulés dans les groupes privilégiés (objectif PME).

### P-AdminPwdTooOld

**Mots de passe administrateurs inchangés depuis plus de 3 ans**

*Pourquoi c'est dangereux :* Plus un mot de passe admin est ancien, plus il a de chances d'avoir fuité sans qu'on le sache.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Demander aux administrateurs concernés de changer leur mot de passe (forcer le changement à la prochaine connexion).
2. Mettre en place une politique de rotation pour les comptes admins (FGPP).

**Vérification :** pwdLastSet de chaque compte admin date de moins d'un an.

### P-ControlPathIndirectEveryone

**Chemin de prise de contrôle accessible à tous les utilisateurs**

*Pourquoi c'est dangereux :* Une permission mal placée permet à n'importe quel utilisateur, par rebonds successifs, d'arriver jusqu'aux droits d'administrateur du domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Analyser le graphe de contrôle du rapport PingCastle pour identifier l'objet fautif.
2. Retirer la permission d'écriture accordée à Everyone / Authenticated Users / Domain Users.

**Précautions :**

- Sauvegarder l'ACL avant modification ; vérifier qu'une délégation légitime n'est pas en cause.

**Vérification :** Relancer PingCastle ; le chemin ne doit plus apparaître.

### P-ControlPathIndirectMany

**Chemin de prise de contrôle accessible à un grand nombre de comptes**

*Pourquoi c'est dangereux :* De nombreux comptes peuvent, via des permissions en cascade, obtenir des privilèges élevés.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Identifier dans le rapport les objets qui donnent trop de droits d'écriture.
2. Restreindre ces permissions selon le modèle de délégation.

**Vérification :** Relancer PingCastle ; le nombre de comptes concernés diminue fortement.

### P-DCOwner

**Contrôleur de domaine avec un propriétaire incorrect**

*Pourquoi c'est dangereux :* Le propriétaire d'un objet DC peut réécrire ses permissions et en prendre le contrôle.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre « Domain Admins » comme propriétaire des objets ordinateurs des DC.

**Vérification :** (Get-Acl "AD:&lt;DN du DC&gt;").Owner vaut &lt;DOMAINE&gt;\\Domain Admins.

### P-DNSAdmin

**Groupe DnsAdmins non vide**

*Pourquoi c'est dangereux :* Avant le correctif d'octobre 2021, un membre de DnsAdmins pouvait faire exécuter du code par le service DNS du DC.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que les DC sont à jour (CVE-2021-40469).
2. Retirer les membres de DnsAdmins et passer par la délégation standard.

**Vérification :** Get-ADGroupMember DnsAdmins ne renvoie rien.

### P-DNSDelegation

**Délégation explicite sur le service DNS**

*Pourquoi c'est dangereux :* Une délégation d'écriture sur l'objet DNS permettait historiquement une élévation de privilèges.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que les DC sont à jour (CVE-2021-40469).
2. Retirer la délégation d'écriture explicite sur CN=MicrosoftDNS.

**Vérification :** L'ACL de CN=MicrosoftDNS ne contient plus de délégation explicite non standard.

### P-DangerousExtendedRight

**Droits étendus dangereux délégués sur une OU**

*Pourquoi c'est dangereux :* Une délégation accorde des droits sensibles (réinitialisation de mot de passe, réplication…) sur une partie de l'annuaire ; mal ciblée, elle permet de prendre le contrôle de comptes.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Justifier chaque délégation listée ; supprimer celles sans justification.
2. Investiguer l'origine des délégations inconnues (possible trace de compromission).

**Vérification :** Relancer PingCastle ; les délégations restantes sont documentées.

### P-Delegated

**Comptes administrateurs délégables**

*Pourquoi c'est dangereux :* Un serveur configuré en délégation peut réutiliser l'identité d'un admin qui s'y connecte. Compromettre ce serveur revient alors à compromettre l'administrateur.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Cocher « Le compte est sensible et ne peut pas être délégué » sur tous les comptes administrateurs.

**Précautions :**

- Rare impact : une application qui aurait besoin de déléguer l'identité d'un admin cesserait de fonctionner.

**Vérification :** Les comptes admins ont le bit NOT_DELEGATED (0x100000) dans userAccountControl.

### P-DelegationDCa2d2

**Délégation contrainte vers un contrôleur de domaine**

*Pourquoi c'est dangereux :* Un compte autorisé à déléguer vers un service de DC peut s'authentifier sur le DC au nom de n'importe qui.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les SPN de DC de l'attribut msDS-AllowedToDelegateTo des comptes listés.

**Précautions :**

- Identifier l'application qui utilisait cette délégation et proposer une alternative.

**Vérification :** Aucun compte n'a de SPN de DC dans msDS-AllowedToDelegateTo.

### P-DelegationDCsourcedeleg

**Délégation basée sur les ressources (RBCD) configurée sur un DC**

*Pourquoi c'est dangereux :* Les comptes listés dans l'attribut RBCD d'un DC peuvent usurper n'importe quel utilisateur auprès de ce DC.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Vider msDS-AllowedToActOnBehalfOfOtherIdentity sur tous les DC.

**Précautions :**

- Une valeur inexpliquée est un indicateur de compromission ; investiguer.

**Vérification :** Get-ADComputer &lt;DC&gt; -Properties PrincipalsAllowedToDelegateToAccount renvoie vide.

### P-DelegationDCt2a4d

**Délégation avec transition de protocole vers un DC**

*Pourquoi c'est dangereux :* Avec la transition de protocole, un compte peut obtenir un ticket pour le DC au nom de n'importe qui, sans même son mot de passe.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les SPN de DC de msDS-AllowedToDelegateTo et désactiver TRUSTED_TO_AUTH_FOR_DELEGATION.

**Vérification :** Aucun compte n'a de SPN de DC dans msDS-AllowedToDelegateTo.

### P-DelegationEveryone

**Délégation accordée à tout le monde**

*Pourquoi c'est dangereux :* Une délégation d'administration est donnée à Everyone ou Authenticated Users : chaque utilisateur en hérite.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remplacer le bénéficiaire de la délégation par un groupe ciblé.

**Vérification :** Relancer PingCastle ; la délégation n'apparaît plus.

### P-DelegationFileDeployed

**Fichiers déployés par GPO modifiables par tous**

*Pourquoi c'est dangereux :* Un utilisateur peut remplacer un fichier déployé par GPO (MSI, script) et faire exécuter son code sur tous les postes.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture des groupes larges sur les fichiers et dossiers cités.

**Vérification :** icacls sur le fichier ne montre plus de droit (M) ou (F) pour Everyone / Domain Users.

### P-DelegationGPOData

**GPO modifiables par des utilisateurs standards**

*Pourquoi c'est dangereux :* Modifier une GPO permet d'exécuter du code sur toutes les machines où elle s'applique, y compris les DC.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les permissions d'écriture des groupes larges sur l'objet GPO et son dossier SYSVOL.

**Vérification :** Get-GPPermission ne montre plus de GpoEdit pour des groupes larges.

### P-DelegationKeyAdmin

**Permissions erronées introduites par la préparation AD 2016 (Key Admins)**

*Pourquoi c'est dangereux :* Un bug de adprep donne au groupe Key Admins des droits trop larges sur la racine du domaine.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Appliquer le correctif de permissions publié par Microsoft (MSRC) sur la racine du domaine.

**Vérification :** L'ACE Key Admins sur la racine est limitée à msDS-KeyCredentialLink.

### P-DelegationLoginScript

**Scripts de connexion modifiables par des utilisateurs standards**

*Pourquoi c'est dangereux :* Un utilisateur peut modifier un script exécuté à l'ouverture de session d'autres utilisateurs (y compris des admins).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture des groupes larges sur les scripts et leurs dossiers.

**Vérification :** icacls ne montre plus d'écriture pour des groupes larges.

### P-DisplaySpecifier

**Display Specifiers personnalisés hors SYSVOL**

*Pourquoi c'est dangereux :* Des scripts lancés par les consoles d'administration sont stockés à un emplacement modifiable ; un admin peut exécuter un code piégé.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Déplacer les scripts dans SYSVOL et sécuriser leurs permissions.
2. Mettre à jour les Display Specifiers pour pointer vers le nouvel emplacement.

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### P-DsHeuristicsAdminSDExMask

**Protection AdminSDHolder désactivée pour certains groupes**

*Pourquoi c'est dangereux :* Des groupes d'opérateurs ne sont plus protégés ; leurs permissions peuvent être modifiées discrètement.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 16e caractère de dSHeuristics.

**Vérification :** Le 16e caractère de dSHeuristics vaut 0.

### P-DsHeuristicsDoListObject

**Mode DoListObject activé**

*Pourquoi c'est dangereux :* Information : ce mode change la manière dont les droits de lecture sont évalués ; mal maîtrisé, il complique la sécurité.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Si ce mode n'est pas voulu, remettre à 0 le 3e caractère de dSHeuristics.

**Vérification :** Le 3e caractère de dSHeuristics vaut 0.

### P-ExchangeAdminSDHolder

**Exchange a modifié l'AdminSDHolder**

*Pourquoi c'est dangereux :* Les objets Exchange ont des droits sur tous les comptes protégés (admins) via l'AdminSDHolder.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer les ACE Exchange de l'objet AdminSDHolder après étude d'impact.

**Vérification :** L'ACL de CN=AdminSDHolder ne contient plus d'ACE Exchange.

### P-ExchangePrivEsc

**Élévation de privilèges introduite par Exchange**

*Pourquoi c'est dangereux :* Le groupe « Exchange Windows Permissions » peut modifier les permissions de la racine du domaine et se donner les droits de réplication (DCSync).

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Passer l'ACE WriteDACL d'Exchange Windows Permissions en « Inherit Only » (script Fix-DomainObjectDACL.ps1 de Microsoft).
2. Appliquer les dernières mises à jour cumulatives d'Exchange.

**Vérification :** L'ACE n'est plus effective sur l'objet racine du domaine.

### P-Inactive

**Comptes administrateurs inactifs**

*Pourquoi c'est dangereux :* Un compte admin inutilisé n'est surveillé par personne ; s'il est compromis, personne ne le remarquera.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les comptes inactifs des groupes privilégiés.
2. Désactiver les comptes administrateurs inutilisés.

**Vérification :** Aucun compte membre d'un groupe privilégié sans connexion depuis plus de 90 jours.

### P-Kerberoasting

**Comptes administrateurs vulnérables au Kerberoasting**

*Pourquoi c'est dangereux :* Tout utilisateur peut demander un ticket pour un compte possédant un SPN et casser son mot de passe hors ligne. Si ce compte est administrateur, c'est le domaine entier qui tombe.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Compte de service - le retirer des groupes privilégiés et lui donner un mot de passe de 25+ caractères (ou passer en gMSA).
2. Compte humain - supprimer le SPN inutile.

**Précautions :**

- Vérifier les services qui utilisent le SPN avant de le supprimer.

**Vérification :** Aucun membre de groupe privilégié n'a d'attribut servicePrincipalName.

### P-LoginDCEveryone

**Ouverture de session sur les DC autorisée à tous**

*Pourquoi c'est dangereux :* N'importe quel utilisateur peut ouvrir une session sur un DC, première étape pour l'attaquer localement.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer Everyone, Authenticated Users, Domain Users et Domain Computers des droits « Ouvrir une session localement » et « via les services Bureau à distance » sur les DC.

**Vérification :** secedit /export sur un DC - SeInteractiveLogonRight ne contient que des groupes d'administration.

### P-LogonDenied

**Pas d'isolation des comptes administrateurs (tiering)**

*Pourquoi c'est dangereux :* Les admins du domaine peuvent se connecter sur des postes de travail ; leur mot de passe peut y être volé (mimikatz).

Gravité **Moyenne** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Créer une GPO sur les OU postes et serveurs qui refuse l'ouverture de session (locale et RDP) aux groupes Domain Admins et Administrators.

**Précautions :**

- Les admins doivent disposer d'un compte séparé pour l'administration des postes avant activation.

**Vérification :** SeDenyInteractiveLogonRight contient Domain Admins sur les postes.

### P-OperatorsEmpty

**Groupes d'opérateurs non vides**

*Pourquoi c'est dangereux :* Les groupes Account/Server/Backup/Print Operators ont des droits indirects permettant de prendre le contrôle du domaine.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider les groupes d'opérateurs et remplacer par une délégation fine sur les OU.

**Vérification :** Get-ADGroupMember sur chaque groupe d'opérateurs ne renvoie rien.

### P-PrivilegeEveryone

**Privilèges dangereux accordés à tout le monde par GPO**

*Pourquoi c'est dangereux :* Des privilèges comme SeDebug ou SeBackup permettent d'extraire des mots de passe ou de lire n'importe quel fichier.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le privilège cité aux groupes larges dans la GPO concernée.

**Vérification :** Le privilège n'est plus accordé à Everyone, Authenticated Users, Domain Users ou Domain Computers.

### P-ProtectedUsers

**Comptes privilégiés hors du groupe Protected Users**

*Pourquoi c'est dangereux :* Protected Users empêche le cache des identifiants, NTLM et la délégation ; sans lui, les mots de passe admins sont plus faciles à voler.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Ajouter d'abord un seul compte admin de test et vérifier ses usages pendant quelques jours.
2. Ajouter ensuite les autres comptes administrateurs humains (jamais les comptes de service).

**Précautions :**

- Plus de NTLM, plus de DES/RC4, pas de cache hors ligne ; garder un compte admin « bris de glace » hors du groupe.

**Vérification :** Les admins humains apparaissent dans Get-ADGroupMember "Protected Users".

**À traiter après :** P-Delegated

### P-RODCAdminRevealed

**Secrets d'administrateurs présents sur un RODC**

*Pourquoi c'est dangereux :* Un contrôleur en lecture seule (souvent en site distant) détient le mot de passe d'un admin ; le voler suffit à compromettre le domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Réinitialiser le mot de passe des administrateurs dont les secrets ont été répliqués.
2. Empêcher leur réplication future (P-RODCNeverReveal).

**Vérification :** msDS-RevealedList du RODC ne contient plus d'administrateurs.

### P-RODCAllowedGroup

**Groupe « Allowed RODC Password Replication Group » non vide**

*Pourquoi c'est dangereux :* Les membres de ce groupe voient leurs secrets copiés sur tous les RODC.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider le groupe et utiliser des groupes dédiés par RODC.

**Vérification :** Le groupe est vide.

### P-RODCDeniedGroup

**Membres par défaut manquants dans « Denied RODC Password Replication Group »**

*Pourquoi c'est dangereux :* Des comptes sensibles risquent de voir leurs secrets copiés sur les RODC.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Réajouter les membres par défaut manquants (Domain Admins, Enterprise Admins, Schema Admins, Cert Publishers, krbtgt…).

**Vérification :** Le groupe contient tous ses membres par défaut.

### P-RODCKrbtgtOrphan

**Comptes krbtgt de RODC orphelins**

*Pourquoi c'est dangereux :* Des comptes krbtgt de RODC supprimés restent dans l'annuaire avec un secret encore valide.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Vérifier que le RODC associé a bien été décommissionné (Get-ADDomainController -Filter {IsReadOnly -eq $true}).
2. Supprimer le compte krbtgt_XXXXX orphelin.

**Vérification :** Chaque compte krbtgt_* est rattaché à un RODC existant.

### P-RODCNeverReveal

**Protection « ne jamais révéler » incomplète sur les RODC**

*Pourquoi c'est dangereux :* Des groupes privilégiés pourraient voir leurs secrets répliqués sur un RODC.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Ajouter Administrators, Server/Account/Backup Operators et Denied RODC Password Replication Group à msDS-NeverRevealGroup.

**Vérification :** msDS-NeverRevealGroup de chaque RODC contient les groupes attendus.

### P-RODCRevealOnDemand

**Groupe privilégié autorisé à être révélé sur un RODC**

*Pourquoi c'est dangereux :* Les secrets d'un groupe privilégié peuvent être copiés sur un RODC, souvent moins protégé physiquement.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le groupe ou l'utilisateur privilégié de msDS-RevealOnDemandGroup.

**Vérification :** msDS-RevealOnDemandGroup ne contient plus de compte privilégié.

### P-RODCSYSVOLWrite

**RODC disposant d'un accès en écriture à SYSVOL**

*Pourquoi c'est dangereux :* Un RODC compromis pourrait modifier les GPO répliquées vers tout le domaine.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Passer msDFSR-ReadOnly à TRUE sur CN=Domain System Volume du RODC.

**Vérification :** msDFSR-ReadOnly vaut TRUE.

### P-RecoveryModeUnprotected

**Ouverture de session automatique en console de récupération**

*Pourquoi c'est dangereux :* Quiconque a un accès physique peut démarrer en mode récupération et obtenir les droits administrateur sans mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver « Console de récupération - autoriser l'ouverture de session d'administration automatique ».

**Vérification :** SecurityLevel = 0 dans HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Setup\\RecoveryConsole.

### P-RecycleBin

**Corbeille Active Directory non activée**

*Pourquoi c'est dangereux :* Une suppression accidentelle ou malveillante d'objets (OU entière) ne peut pas être annulée simplement.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vérifier le niveau fonctionnel de forêt (2008 R2 minimum).
2. Activer la corbeille avec Enable-ADOptionalFeature 'Recycle Bin Feature'.

**Précautions :**

- Opération irréversible (mais sans risque pour la production).

**Vérification :** (Get-ADOptionalFeature 'Recycle Bin Feature').EnabledScopes n'est pas vide.

### P-SchemaAdmin

**Groupe Schema Admins non vide**

*Pourquoi c'est dangereux :* Une modification du schéma est irréversible et peut obliger à reconstruire la forêt ; ce droit doit être vide par défaut.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer tous les membres de Schema Admins ; ne les ajouter que temporairement lors d'une extension de schéma.

**Vérification :** Get-ADGroupMember "Schema Admins" ne renvoie rien.

### P-ServiceDomainAdmin

**Comptes à mot de passe non expirant parmi les administrateurs du domaine**

*Pourquoi c'est dangereux :* Un compte de service admin dont le mot de passe ne change jamais est une cible de choix ; s'il fuit, l'accès est permanent.

Gravité **Haute** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer les comptes de service du groupe Domain Admins et leur donner seulement les droits nécessaires.
2. Remplacer par des gMSA (rotation automatique du mot de passe).

**Précautions :**

- Identifier les services et tâches planifiées qui utilisent ces comptes avant de retirer les droits.

**Vérification :** Aucun membre de Domain Admins n'a PasswordNeverExpires à True.

### P-TrustedCredManAccessPrivilege

**Privilège « Accéder au gestionnaire d'informations d'identification » accordé**

*Pourquoi c'est dangereux :* Ce privilège permet de lire les identifiants enregistrés des utilisateurs.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer l'attribution SeTrustedCredManAccessPrivilege dans la GPO citée.

**Vérification :** SeTrustedCredManAccessPrivilege n'est plus attribué.

### P-UnconstrainedDelegation

**Délégation Kerberos non contrainte**

*Pourquoi c'est dangereux :* Un serveur en délégation non contrainte garde en mémoire les tickets de tous ceux qui s'y connectent, y compris les admins et les DC. Le compromettre donne le domaine.

Gravité **Critique** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Identifier les services qui ont réellement besoin de délégation.
2. Retirer TrustedForDelegation et, si besoin, configurer une délégation contrainte vers les seuls services utiles.

**Précautions :**

- Une application web à double saut (IIS vers SQL) peut cesser de fonctionner sans délégation contrainte de remplacement.

**Vérification :** Get-ADComputer -Filter {TrustedForDelegation -eq $true} ne renvoie que des DC.

### P-UnkownDelegation

**Délégation vers un compte qui n'existe plus**

*Pourquoi c'est dangereux :* Une délégation pointe vers un SID inconnu ; si un attaquant recrée ou réutilise ce SID (migration), il hérite des droits.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Supprimer les ACE dont le bénéficiaire est un SID non résolu.

**Vérification :** Relancer PingCastle ; la délégation n'apparaît plus.

### P-UnprotectedOU

**OU non protégées contre la suppression accidentelle**

*Pourquoi c'est dangereux :* Une mauvaise manipulation peut supprimer d'un coup une OU avec tous ses utilisateurs et ordinateurs.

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

*Pourquoi c'est dangereux :* Ce groupe active la création de SIDHistory, utilisée lors des migrations… et par les attaquants pour se donner des droits cachés.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Si aucune migration n'est en cours, supprimer le groupe (requête (sAMAccountName=*$$$)).

**Vérification :** Get-ADGroup -LDAPFilter "(sAMAccountName=*$$$)" ne renvoie rien.

### T-AlgsAES

**Chiffrement AES non activé sur une relation d'approbation**

*Pourquoi c'est dangereux :* Les tickets inter-domaines utilisent RC4, plus faible ; Microsoft retire progressivement RC4.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Activer AES en conservant RC4 pendant la transition (ksetup /setenctypeattr &lt;trust&gt; RC4-HMAC-MD5 AES128-CTS-HMAC-SHA1-96 AES256-CTS-HMAC-SHA1-96).

**Précautions :**

- Cocher seulement « supporte AES » désactive RC4 : risque de coupure si l'autre domaine n'est pas prêt.

**Vérification :** msDS-SupportedEncryptionTypes de l'objet trust contient AES.

### T-AzureADSSO

**Mot de passe du compte AZUREADSSOACC (SSO Entra ID) jamais renouvelé**

*Pourquoi c'est dangereux :* Avec ce secret, un attaquant peut forger des tickets Kerberos pour se connecter au cloud Microsoft au nom de n'importe quel utilisateur.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Renouveler la clé de déchiffrement Kerberos du SSO transparent (Update-AzureADSSOForest) depuis le serveur Entra Connect.
2. Planifier ce renouvellement tous les 30 jours.

**Vérification :** pwdLastSet de AZUREADSSOACC a moins de 30 jours.

### T-Downlevel

**Relation d'approbation compatible NT4**

*Pourquoi c'est dangereux :* Une approbation au format NT4 n'a pas les protections modernes et utilise des protocoles faibles.

Gravité **Haute** · Impact production **Élevé** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 3

**Actions :**

1. Si le domaine distant n'est pas un NT4, supprimer et recréer l'approbation au format moderne.

**Précautions :**

- Coordination obligatoire avec l'administrateur du domaine distant ; coupure temporaire des accès inter-domaines.

**Vérification :** Get-ADTrust ne liste plus d'approbation de type Downlevel.

### T-FileDeployedOutOfDomain

**Fichiers déployés par GPO stockés dans un domaine approuvé**

*Pourquoi c'est dangereux :* Si l'autre domaine est compromis, l'attaquant modifie le fichier et prend le contrôle de vos machines.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Copier les fichiers sur un partage du domaine et mettre à jour la GPO.

**Vérification :** Plus aucun chemin de déploiement ne pointe vers un autre domaine.

### T-Inactive

**Relation d'approbation inactive**

*Pourquoi c'est dangereux :* Une approbation vers un domaine disparu reste une porte dérobée potentielle (son secret permet de forger des tickets).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Vérifier que le domaine distant n'existe plus (ou n'est plus joignable volontairement).
2. Supprimer l'approbation (Remove-ADTrust / netdom trust /remove).

**Vérification :** Get-ADTrust ne liste plus le domaine concerné.

### T-SIDFiltering

**Filtrage des SID désactivé sur une relation d'approbation**

*Pourquoi c'est dangereux :* Sans filtrage des SID, un administrateur (ou un attaquant) du domaine approuvé peut se donner les droits d'administrateur de votre domaine. La compromission est immédiate.

Gravité **Critique** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Terminer les migrations en cours.
2. Activer la quarantaine (domaine) ou le filtrage des SID (forêt) avec netdom.

**Précautions :**

- Les comptes migrés qui dépendent encore du SIDHistory perdront leurs accès inter-domaines.

**Vérification :** netdom trust &lt;domaine&gt; /domain:&lt;distant&gt; /quarantine renvoie « SID filtering is enabled ».

### T-SIDHistoryDangerous

**SID dangereux stockés dans un SIDHistory**

*Pourquoi c'est dangereux :* Un compte porte dans son SIDHistory le SID d'un groupe d'administration : il est admin sans apparaître dans le groupe.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Investiguer immédiatement (indicateur fort de compromission).
2. Supprimer la valeur SIDHistory dangereuse des objets listés.

**Vérification :** Plus aucun objet avec un SID privilégié dans sIDHistory.

### T-SIDHistorySameDomain

**SIDHistory pointant vers un compte du même domaine**

*Pourquoi c'est dangereux :* Cas quasi impossible légitimement - c'est généralement une porte dérobée posée par un attaquant.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Traiter comme un incident de sécurité - investiguer, puis supprimer la valeur SIDHistory.

**Vérification :** Plus aucun SIDHistory contenant le SID du domaine local.

### T-SIDHistoryUnknownDomain

**SIDHistory provenant d'un domaine qui n'existe plus**

*Pourquoi c'est dangereux :* Des comptes migrés gardent des droits d'un ancien domaine ; ils peuvent être réutilisés de façon malveillante.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Réécrire les permissions avec les nouveaux SID puis supprimer le SIDHistory.

**Précautions :**

- Suppression irréversible ; des accès anciens peuvent être perdus.

**Vérification :** Plus aucun SIDHistory issu de domaines inconnus.

### T-ScriptOutOfDomain

**Scripts de connexion stockés dans un domaine approuvé**

*Pourquoi c'est dangereux :* Si l'autre domaine est compromis, l'attaquant modifie le script exécuté par vos utilisateurs à la connexion.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 2

**Actions :**

1. Copier les scripts dans le NETLOGON du domaine et mettre à jour les comptes / GPO.

**Vérification :** Plus aucun script de connexion pointant vers un autre domaine.

### T-TGTDelegation

**Délégation de TGT autorisée sur une approbation de forêt**

*Pourquoi c'est dangereux :* Une forêt approuvée compromise peut récupérer des tickets de vos administrateurs et prendre le contrôle de votre forêt.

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

*Pourquoi c'est dangereux :* Des comptes ont gardé l'attribut adminCount=1 alors qu'ils ne sont plus administrateurs. Ils peuvent être d'anciens admins oubliés ou des comptes créés par un attaquant pour garder un accès.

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

*Pourquoi c'est dangereux :* Une GPO assouplit les paramètres RestrictAnonymous / RestrictAnonymousSAM. Un attaquant sans compte peut alors énumérer utilisateurs et groupes pour préparer son attaque.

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

*Pourquoi c'est dangereux :* Sans audit correct, une attaque (force brute, ajout dans un groupe admin, DCSync…) ne laisse aucune trace exploitable. On ne peut ni la détecter ni l'investiguer.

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

*Pourquoi c'est dangereux :* PowerShell est l'outil préféré des attaquants. Sans journalisation des scripts, leurs commandes restent invisibles.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Activer « Turn on PowerShell Script Block Logging ».
2. Activer « Turn on Module Logging » avec la liste de modules « * ».

**Précautions :**

- Le volume du journal Microsoft-Windows-PowerShell/Operational augmente ; ajuster sa taille.

**Vérification :** Événements 4104 présents dans le journal PowerShell Operational après exécution d'un script.

### A-BackupMetadata

**Sauvegarde de l'Active Directory trop ancienne**

*Pourquoi c'est dangereux :* En cas d'attaque destructrice (rançongiciel) ou d'erreur grave, sans sauvegarde récente l'annuaire ne peut pas être restauré : c'est toute l'entreprise qui s'arrête.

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

*Pourquoi c'est dangereux :* Des utilisateurs non privilégiés peuvent créer des comptes de service dMSA (Windows Server 2025) et s'en servir pour usurper n'importe quel compte, y compris administrateur du domaine.

Gravité **Critique** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Lister les OU où des non-admins peuvent créer des objets msDS-DelegatedManagedServiceAccount.
2. Retirer ces droits (Create Child, WriteDACL, WriteOwner, GenericAll) aux comptes non privilégiés.

**Précautions :**

- Sauvegarder l'ACL de chaque OU avant modification (le script le fait).

**Vérification :** Relancer PingCastle ; la règle ne doit plus apparaître.

### A-CertEnrollChannelBinding

**Inscription de certificats web sans protection étendue (ESC8)**

*Pourquoi c'est dangereux :* Sans « Extended Protection », un attaquant peut relayer l'authentification d'une machine (même un DC) vers le service web de certificats et obtenir un certificat à son nom.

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

*Pourquoi c'est dangereux :* L'interface web de l'autorité de certification accepte le HTTP non chiffré, ce qui permet les attaques par relais NTLM menant à la compromission du domaine.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Dans IIS, supprimer la liaison HTTP du site d'inscription et ne garder que HTTPS.
2. Si l'inscription web n'est pas utilisée, désinstaller le rôle Web Enrollment.

**Précautions :**

- Prévenir les équipes qui utilisent l'URL http://serveur/certsrv.

**Vérification :** Une requête http://&lt;serveur&gt;/certsrv échoue.

### A-CertROCA

**Certificat vulnérable à ROCA (clé privée récupérable)**

*Pourquoi c'est dangereux :* La clé a été générée par une puce défectueuse : un attaquant peut recalculer la clé privée à partir du certificat public et se faire passer pour son propriétaire.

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

*Pourquoi c'est dangereux :* N'importe quel utilisateur peut obtenir un certificat d'agent d'inscription et demander ensuite des certificats au nom d'autres utilisateurs, y compris des administrateurs.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le droit Enroll aux groupes larges (Domain Users, Authenticated Users…) sur le modèle.
2. Restreindre les agents autorisés dans les propriétés de l'autorité de certification.

**Précautions :**

- Vérifier qui utilise réellement ce modèle (cartes à puce, MDM).

**Vérification :** Get-ADObject sur le modèle ; l'ACL ne contient plus de groupe large avec Enroll.

### A-CertTempAnyPurpose

**Modèle de certificat « tout usage » ou sans EKU (ESC2)**

*Pourquoi c'est dangereux :* Un certificat sans restriction d'usage peut servir à s'authentifier, signer du code ou agir comme agent d'inscription : un utilisateur standard peut s'en servir pour devenir administrateur.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Restreindre les droits d'inscription du modèle aux seuls groupes qui en ont besoin.
2. Remplacer « Any Purpose » par les EKU strictement nécessaires.
3. Activer l'approbation par un gestionnaire si le modèle doit rester ouvert.

**Vérification :** Le modèle n'a plus d'EKU « Any Purpose » ou n'est plus inscriptible par des groupes larges.

### A-CertTempAnyone

**Modèle de certificat modifiable par tout le monde (ESC4)**

*Pourquoi c'est dangereux :* Tout utilisateur peut modifier le modèle pour le rendre vulnérable puis obtenir un certificat d'administrateur.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer les droits d'écriture (Write, WriteDACL, WriteOwner, FullControl) aux groupes larges.

**Vérification :** L'ACL du modèle ne donne plus d'écriture à Everyone, Authenticated Users, Domain Users ou Domain Computers.

### A-CertTempCustomSubject

**Modèle de certificat où le demandeur choisit l'identité (ESC1)**

*Pourquoi c'est dangereux :* Le demandeur peut indiquer n'importe quel nom dans le certificat, par exemple celui de l'administrateur du domaine, et s'authentifier ensuite à sa place. C'est l'une des attaques AD les plus simples et les plus utilisées.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Décocher « Fournir dans la demande » (Supply in the request) dans l'onglet Nom du sujet.
2. À défaut, restreindre l'inscription et activer l'approbation par un gestionnaire.

**Précautions :**

- Certains usages légitimes (certificats serveurs web) utilisent ce mode : passer par l'approbation.

**Vérification :** msPKI-Certificate-Name-Flag n'a plus le bit ENROLLEE_SUPPLIES_SUBJECT (1).

### A-CertTempNoSecurity

**Modèle de certificat sans extension de sécurité (ESC9)**

*Pourquoi c'est dangereux :* Le certificat ne contient pas le SID de son propriétaire. Combiné à une modification de nom, il permet d'usurper un autre compte.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer le drapeau CT_FLAG_NO_SECURITY_EXTENSION (0x80000) de msPKI-Enrollment-Flag.

**Vérification :** msPKI-Enrollment-Flag ne contient plus la valeur 524288.

### A-CertWeakDSA

**Certificat signé avec l'algorithme DSA**

*Pourquoi c'est dangereux :* DSA est un algorithme de signature obsolète et affaibli ; un certificat qui l'utilise n'offre plus de garantie fiable.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat de la GPO qui le distribue.
2. Réémettre si nécessaire les certificats qui en dépendent.

**Vérification :** Le certificat n'apparaît plus dans les GPO (Configuration ordinateur &gt; Stratégies de clé publique).

### A-CertWeakRsaComponent

**Certificat RSA avec un exposant faible**

*Pourquoi c'est dangereux :* Un exposant RSA trop petit rend certaines attaques mathématiques possibles sur la signature.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue.
2. Réémettre les certificats dépendants avec une clé conforme.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-DC-Coerce

**Contrôleurs de domaine exposés aux attaques de coercition (PetitPotam…)**

*Pourquoi c'est dangereux :* Un attaquant peut forcer un DC à s'authentifier vers sa machine puis relayer cette authentification (vers l'AD CS par exemple) pour prendre le contrôle du domaine.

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

*Pourquoi c'est dangereux :* Le spouleur permet de forcer un DC à s'authentifier vers une machine pirate (PrinterBug) ; c'est une étape classique de prise de contrôle du domaine.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Arrêter et désactiver le service Spooler sur tous les DC (par GPO pour que ce soit durable).

**Précautions :**

- Le nettoyage automatique des imprimantes publiées (printer pruning) ne fonctionnera plus.

**Vérification :** Get-Service Spooler sur chaque DC renvoie Stopped / Disabled.

### A-DC-WebClient

**Service WebClient actif sur les contrôleurs de domaine**

*Pourquoi c'est dangereux :* Le service WebClient permet de forcer une authentification HTTP du DC, facilement relayable vers d'autres services.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver le service WebClient sur les DC (sauf usage officiel, ex. logiciel de sauvegarde).

**Vérification :** Get-Service WebClient sur chaque DC renvoie Stopped / Disabled.

### A-DCLdapSign

**Signature LDAP non exigée par les contrôleurs de domaine**

*Pourquoi c'est dangereux :* Sans signature, un attaquant placé sur le réseau peut intercepter ou relayer des connexions LDAP pour modifier l'annuaire à la place d'un utilisateur légitime.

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

*Pourquoi c'est dangereux :* Sans channel binding, une connexion LDAPS peut être relayée par un attaquant comme une connexion LDAP classique.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 3

**Actions :**

1. Activer la journalisation (diagnostic « 16 LDAP Interface Events ») pour repérer les clients incompatibles.
2. Passer LdapEnforceChannelBinding à 1 (si supporté) puis 2.

**Précautions :**

- Clients anciens ou non mis à jour depuis 2020 : vérifier avant de passer à 2.

**Vérification :** LdapEnforceChannelBinding = 2 sur chaque DC et plus d'événements 3039.

### A-DCLdapsProtocol

**LDAPS accepte des protocoles SSL obsolètes**

*Pourquoi c'est dangereux :* SSL 2.0/3.0 sont cassés ; un attaquant peut déchiffrer les échanges LDAPS (mots de passe compris).

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver SSL 2.0 et SSL 3.0 côté serveur (clés SCHANNEL) sur chaque DC.
2. Redémarrer le DC pour prise en compte.

**Précautions :**

- Planifier le redémarrage DC par DC.

**Vérification :** Les clés SCHANNEL\\Protocols\\SSL 3.0\\Server\\Enabled valent 0.

### A-DCLdapsProtocolAdvanced

**LDAPS accepte encore TLS 1.0 / 1.1**

*Pourquoi c'est dangereux :* TLS 1.0 et 1.1 sont dépréciés et affaiblis ; ils doivent céder la place à TLS 1.2 et plus.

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

*Pourquoi c'est dangereux :* Les mots de passe des comptes machines ne changent plus ; un mot de passe volé reste utilisable indéfiniment.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Dans la GPO citée, passer « Contrôleur de domaine - refuser les modifications de mot de passe du compte d'ordinateur » à Désactivé.

**Vérification :** RefusePasswordChange = 0 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\Netlogon\\Parameters des DC.

### A-DnsZoneAUCreateChild

**Tous les utilisateurs authentifiés peuvent créer des enregistrements DNS**

*Pourquoi c'est dangereux :* Configuration par défaut, mais un utilisateur peut créer un enregistrement (ex. « wpad ») pour détourner du trafic vers sa machine.

Gravité **Faible** · Impact production **Modéré** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer un groupe dédié aux enregistrements dynamiques et lui déléguer CreateChild.
2. Retirer CreateChild à Authenticated Users sur les zones intégrées AD.

**Précautions :**

- Les postes qui s'enregistrent eux-mêmes dans le DNS doivent rester couverts (via DHCP ou le groupe dédié).

**Vérification :** L'ACL de la zone ne donne plus CreateChild à Authenticated Users.

### A-DnsZoneTransfert

**Transfert de zone DNS autorisé vers n'importe quel serveur**

*Pourquoi c'est dangereux :* N'importe qui peut télécharger toute la zone DNS, c'est-à-dire la cartographie complète du réseau.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Interdire les transferts de zone ou les limiter aux serveurs DNS secondaires explicites.

**Vérification :** Get-DnsServerZone \| Select ZoneName, SecureSecondaries ne montre plus TransferAnyServer.

### A-DnsZoneUpdate1

**Zones DNS critiques acceptant les mises à jour anonymes**

*Pourquoi c'est dangereux :* N'importe quel appareil, sans compte, peut modifier les enregistrements de la zone du domaine et rediriger le trafic vers un serveur pirate.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Passer les mises à jour dynamiques des zones concernées à « Sécurisées uniquement ».

**Précautions :**

- Les équipements non membres du domaine qui s'enregistraient eux-mêmes devront passer par DHCP.

**Vérification :** Get-DnsServerZone \| Where DynamicUpdate -eq 'NonsecureAndSecure' ne renvoie rien.

### A-DnsZoneUpdate2

**Autres zones DNS acceptant les mises à jour anonymes**

*Pourquoi c'est dangereux :* Des zones secondaires peuvent être modifiées sans authentification, ce qui permet de détourner du trafic.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Passer les mises à jour dynamiques de toutes les zones à « Sécurisées uniquement ».

**Vérification :** Aucune zone en NonsecureAndSecure.

**À traiter après :** A-DnsZoneUpdate1

### A-DsHeuristicsAllowAnonNSPI

**Accès anonyme au protocole NSPI (carnet d'adresses) autorisé**

*Pourquoi c'est dangereux :* Un attaquant sans compte peut interroger le carnet d'adresses et énumérer les utilisateurs.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 8e caractère de l'attribut dSHeuristics.

**Précautions :**

- Attribut à l'échelle de la forêt ; sauvegarder la valeur avant modification (le script le fait).

**Vérification :** Le 8e caractère de dSHeuristics vaut 0 (ou l'attribut est vide).

### A-DsHeuristicsAnonymous

**Accès anonyme à l'annuaire activé au niveau de la forêt**

*Pourquoi c'est dangereux :* N'importe qui sur le réseau peut lire l'annuaire sans compte (utilisateurs, groupes, machines).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Remettre à 0 le 7e caractère de l'attribut dSHeuristics s'il vaut 2.

**Vérification :** Le 7e caractère de dSHeuristics vaut 0.

### A-DsHeuristicsDoNotVerifyUniqueness

**Contrôle d'unicité des UPN/SPN désactivé**

*Pourquoi c'est dangereux :* Des comptes peuvent porter le même UPN ou SPN, ce qui permet des usurpations d'identité Kerberos.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Remettre à 0 le 21e caractère de l'attribut dSHeuristics.
2. Rechercher et corriger les doublons existants (setspn -X).

**Vérification :** Le 21e caractère de dSHeuristics vaut 0 et setspn -X ne trouve aucun doublon.

### A-DsHeuristicsLDAPSecurity

**Protection CVE-2021-42291 non activée**

*Pourquoi c'est dangereux :* Sans cette protection, des utilisateurs peuvent créer ou modifier des objets ordinateurs de manière à élever leurs privilèges.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Suivre KB5008383 et passer les 28e et 29e caractères de dSHeuristics à 1 (LDAPAddAutZVerifications, LDAPOwnerModify).

**Précautions :**

- Attention aux caractères de contrôle aux positions 10 et 20 ; le script recalcule la chaîne correctement.

**Vérification :** Les 28e et 29e caractères de dSHeuristics valent 1.

### A-Guest

**Compte Invité (Guest) du domaine activé**

*Pourquoi c'est dangereux :* Le compte Invité permet un accès au domaine sans identité réelle et souvent sans mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver le compte Invité du domaine (SID se terminant par -501).

**Vérification :** (Get-ADUser -Identity "&lt;SID domaine&gt;-501").Enabled vaut False.

### A-HardenedPaths

**Chemins UNC renforcés (Hardened Paths) mal configurés**

*Pourquoi c'est dangereux :* Sans « Hardened Paths » sur SYSVOL et NETLOGON, un attaquant réseau peut injecter de fausses GPO et prendre le contrôle des postes.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Configurer \\\\*\\SYSVOL et \\\\*\\NETLOGON avec RequireMutualAuthentication=1, RequireIntegrity=1.
2. Supprimer les exceptions qui affaiblissent ces chemins.

**Vérification :** Les valeurs sont présentes dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\NetworkProvider\\HardenedPaths.

### A-Krbtgt

**Mot de passe du compte krbtgt jamais (ou trop rarement) changé**

*Pourquoi c'est dangereux :* Le compte krbtgt signe tous les tickets Kerberos. Si son secret a fuité, un attaquant peut fabriquer des « Golden Tickets » et rester administrateur du domaine indéfiniment.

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

*Pourquoi c'est dangereux :* L'utilisateur qui a joint une machine au domaine en reste propriétaire et peut lire le mot de passe administrateur local géré par LAPS.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Changer le propriétaire des objets ordinateurs listés en « Domain Admins ».
2. Retirer au créateur les droits « All extended rights » et d'écriture sur ces objets.

**Vérification :** L'ACL des ordinateurs listés ne mentionne plus l'utilisateur créateur.

### A-LAPS-Not-Installed

**LAPS non déployé (mots de passe administrateur local identiques)**

*Pourquoi c'est dangereux :* Souvent le même mot de passe administrateur local sur tous les postes : un seul poste compromis suffit pour se propager à tout le parc.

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

*Pourquoi c'est dangereux :* Une GPO interdit la signature LDAP aux clients : leurs échanges avec l'annuaire peuvent être interceptés ou modifiés.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Dans la GPO citée, passer « Sécurité réseau - conditions requises pour la signature de client LDAP » à « Négocier la signature ».

**Vérification :** LDAPClientIntegrity &gt;= 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\LDAP.

### A-LMHashAuthorized

**Stockage des empreintes LM autorisé par GPO**

*Pourquoi c'est dangereux :* L'empreinte LM se casse en quelques secondes ; tout mot de passe stocké ainsi est quasiment en clair.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Sécurité réseau - ne pas stocker de valeurs de hachage de niveau LAN Manager ».
2. Faire changer les mots de passe des comptes concernés pour effacer les anciennes empreintes LM.

**Vérification :** NoLMHash = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa.

### A-LimitBlankPasswordUse

**Comptes sans mot de passe utilisables depuis le réseau**

*Pourquoi c'est dangereux :* Un compte local sans mot de passe devient accessible à distance, sans aucune authentification réelle.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Comptes - restreindre l'utilisation de mots de passe vides par le compte local à l'ouverture de session console ».

**Vérification :** LimitBlankPasswordUse = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Control\\Lsa.

### A-MD2IntermediateCert

**Certificat intermédiaire signé en MD2**

*Pourquoi c'est dangereux :* MD2 est cassé ; un faux certificat peut être fabriqué avec la même signature.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD2RootCert

**Certificat racine signé en MD2**

*Pourquoi c'est dangereux :* Algorithme de hachage obsolète ; pour une racine, le risque est plus limité mais le certificat doit être remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD4IntermediateCert

**Certificat intermédiaire signé en MD4**

*Pourquoi c'est dangereux :* MD4 est cassé ; un faux certificat peut être fabriqué avec la même signature.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD4RootCert

**Certificat racine signé en MD4**

*Pourquoi c'est dangereux :* Algorithme de hachage obsolète ; le certificat doit être remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD5IntermediateCert

**Certificat intermédiaire signé en MD5**

*Pourquoi c'est dangereux :* MD5 permet des collisions pratiques ; des faux certificats ont déjà été fabriqués ainsi (Flame).

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MD5RootCert

**Certificat racine signé en MD5**

*Pourquoi c'est dangereux :* Algorithme de hachage obsolète ; le certificat doit être remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-MembershipEveryone

**Une GPO ajoute « tout le monde » dans un groupe local sensible**

*Pourquoi c'est dangereux :* Une GPO place Everyone / Authenticated Users dans un groupe local (Administrateurs, Bureau à distance…) : tous les utilisateurs du domaine obtiennent ces droits sur les machines visées.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Modifier la GPO citée pour remplacer le groupe large par un groupe ciblé.

**Précautions :**

- Identifier qui utilise réellement ces accès avant de les retirer.

**Vérification :** La GPO ne contient plus de membre Everyone / Authenticated Users / Domain Users dans un groupe local sensible.

### A-MinPwdLen

**Longueur minimale des mots de passe trop courte**

*Pourquoi c'est dangereux :* Des mots de passe de moins de 8 caractères se cassent en quelques minutes hors ligne.

Gravité **Haute** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Fixer la longueur minimale à 12 caractères minimum (recommandation ANSSI) dans la Default Domain Policy ou via FGPP.
2. Communiquer auprès des utilisateurs avant l'expiration suivante.

**Précautions :**

- Le changement ne s'applique qu'au prochain changement de mot de passe.

**Vérification :** (Get-ADDefaultDomainPasswordPolicy).MinPasswordLength &gt;= 12.

### A-NTFRSOnSysvol

**SYSVOL encore répliqué avec l'ancien protocole NTFRS**

*Pourquoi c'est dangereux :* NTFRS est obsolète, non supporté et peu fiable ; il empêche aussi de monter en version de DC.

Gravité **Moyenne** · Impact production **Élevé** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Migrer SYSVOL de FRS vers DFSR avec dfsrmig (états Prepared, Redirected, Eliminated).

**Précautions :**

- Vérifier la santé de la réplication avant chaque étape ; prévoir une fenêtre de maintenance.

**Vérification :** dfsrmig /getglobalstate renvoie « Eliminated ».

### A-NoGPOLLMNR

**Protocole LLMNR non désactivé**

*Pourquoi c'est dangereux :* LLMNR permet à un attaquant sur le réseau local de répondre à la place d'un serveur et de récupérer les empreintes de mots de passe (outil Responder). C'est l'attaque n°1 des tests d'intrusion internes.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Désactiver la résolution de noms multidiffusion » dans une GPO appliquée à tout le domaine.
2. Désactiver aussi NetBIOS sur TCP/IP (DHCP ou script) dans la mesure du possible.

**Vérification :** EnableMulticast = 0 dans HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows NT\\DNSClient.

### A-NoNetSessionHardening

**Énumération des sessions réseau ouverte (NetCease absent)**

*Pourquoi c'est dangereux :* N'importe quel utilisateur peut savoir où sont connectés les administrateurs, ce qui guide les attaquants (BloodHound).

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Restreindre l'énumération SrvsvcSessionInfo aux administrateurs (script NetCease ou GPO registre).

**Vérification :** La valeur SrvsvcSessionInfo du registre LanmanServer\\DefaultSecurity est durcie.

### A-NoServicePolicy

**Pas de politique de mot de passe dédiée aux comptes de service**

*Pourquoi c'est dangereux :* Les comptes de service ont souvent des mots de passe faibles et jamais changés, cible du Kerberoasting.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Créer une stratégie de mot de passe affinée (FGPP) exigeant 20+ caractères pour les comptes de service.
2. Migrer les comptes de service vers des gMSA quand c'est possible.

**Vérification :** Get-ADFineGrainedPasswordPolicy liste une stratégie appliquée au groupe des comptes de service.

### A-NotEnoughDC

**Un seul contrôleur de domaine**

*Pourquoi c'est dangereux :* La panne de l'unique DC arrête toute l'entreprise (authentification, GPO, DNS).

Gravité **Moyenne** · Impact production **Faible** · Effort **Élevé** · Procédure guidée · Semaine par défaut : Projets structurants

**Actions :**

1. Installer au moins un second contrôleur de domaine sur un autre hôte physique.

**Vérification :** (Get-ADDomainController -Filter *).Count &gt;= 2.

### A-NullSession

**Lecture de l'annuaire possible sans compte (session nulle)**

*Pourquoi c'est dangereux :* Un attaquant sans identifiant récupère la liste des utilisateurs, groupes et la politique de mot de passe.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Procédure guidée · Semaine par défaut : Semaine 1

**Actions :**

1. Corriger les règles qui en sont la cause (A-PreWin2000Anonymous, A-DsHeuristicsAnonymous, A-AnonymousAuthorizedGPO).
2. Vérifier avec le mode scanner de PingCastle ou rpcclient -U "" -N.

**Vérification :** Une session anonyme ne permet plus d'énumérer les utilisateurs.

**À traiter après :** A-PreWin2000Anonymous, A-DsHeuristicsAnonymous, A-AnonymousAuthorizedGPO

### A-PreWin2000Anonymous

**Groupe « Accès compatible pré-Windows 2000 » contenant Anonyme/Tout le monde**

*Pourquoi c'est dangereux :* Ce groupe donne un droit de lecture large sur l'annuaire ; avec Anonyme dedans, l'annuaire est lisible sans compte.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Retirer Everyone et Anonymous Logon du groupe en gardant Authenticated Users.
2. Redémarrer les DC (ou attendre le rafraîchissement des jetons) pour prise en compte.

**Vérification :** Get-ADGroupMember « Pre-Windows 2000 Compatible Access » ne contient plus S-1-1-0 ni S-1-5-7.

### A-PreWin2000AuthenticatedUsers

**Groupe « Accès compatible pré-Windows 2000 » contenant Authenticated Users**

*Pourquoi c'est dangereux :* Configuration héritée qui donne plus de droits de lecture que nécessaire à tous les utilisateurs.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer Authenticated Users du groupe (recommandation avancée).

**Précautions :**

- Certaines applications anciennes lisant des attributs utilisateurs peuvent échouer ; tester d'abord.

**Vérification :** Le groupe est vide.

**À traiter après :** A-PreWin2000Anonymous

### A-PreWin2000Other

**Membres inhabituels dans le groupe « Accès compatible pré-Windows 2000 »**

*Pourquoi c'est dangereux :* Des comptes ont été ajoutés à ce groupe et disposent d'un droit de lecture étendu sur l'annuaire.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer les membres ajoutés en gardant Authenticated Users, puis redémarrer les DC.

**Vérification :** Le groupe ne contient plus que Authenticated Users.

### A-ProtectedUsers

**Groupe Protected Users absent**

*Pourquoi c'est dangereux :* Ce groupe apporte des protections fortes aux comptes sensibles ; son absence signale un schéma ou des DC trop anciens.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Procédure guidée · Semaine par défaut : Semaine 4

**Actions :**

1. Transférer le rôle PDC à un DC Windows Server 2012 R2 ou plus récent ; le groupe est alors créé automatiquement.

**Vérification :** Get-ADGroup "Protected Users" renvoie le groupe.

### A-PwdGPO

**Mot de passe présent dans une GPO**

*Pourquoi c'est dangereux :* Les mots de passe des préférences GPO sont chiffrés avec une clé publiée par Microsoft : tout utilisateur du domaine peut les lire en clair. Ils doivent être considérés comme compromis.

Gravité **Critique** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Supprimer l'élément de préférence contenant le mot de passe (fichier Groups.xml, Services.xml…).
2. Changer immédiatement le mot de passe exposé partout où il est utilisé.
3. Remplacer l'usage par LAPS s'il s'agit de l'administrateur local.

**Vérification :** Aucun attribut cpassword dans \\\\&lt;domaine&gt;\\SYSVOL (findstr /S /I cpassword).

### A-ReversiblePwd

**Une GPO active le stockage réversible des mots de passe**

*Pourquoi c'est dangereux :* Les mots de passe sont stockés de manière déchiffrable, c'est-à-dire quasiment en clair dans l'annuaire.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Désactiver « Enregistrer les mots de passe en utilisant un chiffrement réversible » dans la GPO citée.
2. Faire changer le mot de passe des comptes concernés.

**Vérification :** (Get-ADDefaultDomainPasswordPolicy).ReversibleEncryptionEnabled vaut False.

### A-RootDseAnonBinding

**Liaison anonyme au RootDSE autorisée**

*Pourquoi c'est dangereux :* Un anonyme peut interroger les informations de base de l'annuaire (noms, versions), utiles à la reconnaissance.

Gravité **Faible** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Ajouter « DenyUnauthenticatedBind=1 » à msDS-Other-Settings (CN=Directory Service,…).

**Précautions :**

- Certains équipements découvrent le domaine via un RootDSE anonyme ; tester.

**Vérification :** msDS-Other-Settings contient DenyUnauthenticatedBind=1.

### A-SHA0IntermediateCert

**Certificat intermédiaire signé en SHA-0**

*Pourquoi c'est dangereux :* SHA-0 est cassé ; un faux certificat peut être fabriqué.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO qui le distribue et réémettre les certificats dépendants.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA0RootCert

**Certificat racine signé en SHA-0**

*Pourquoi c'est dangereux :* Algorithme obsolète ; le certificat doit être remplacé.

Gravité **Faible** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Retirer le certificat racine de la GPO et le remplacer si besoin.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA1IntermediateCert

**Certificat intermédiaire signé en SHA-1**

*Pourquoi c'est dangereux :* SHA-1 permet des collisions démontrées ; il n'est plus accepté par les navigateurs.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Réémettre le certificat intermédiaire en SHA-256 puis retirer l'ancien de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SHA1RootCert

**Certificat racine signé en SHA-1**

*Pourquoi c'est dangereux :* Algorithme déprécié ; à remplacer lors du prochain renouvellement de la PKI.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Planifier le renouvellement de la racine en SHA-256 et retirer l'ancienne de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-SMB2SignatureNotEnabled

**Signature SMB non activée sur les contrôleurs de domaine**

*Pourquoi c'est dangereux :* Sans signature SMB, un attaquant peut relayer ou modifier les échanges de fichiers (y compris les GPO).

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 1

**Actions :**

1. Activer « Serveur réseau Microsoft - communications signées numériquement (lorsque le client l'accepte) ».

**Vérification :** EnableSecuritySignature = 1 dans HKLM\\SYSTEM\\CurrentControlSet\\Services\\LanmanServer\\Parameters.

### A-SMB2SignatureNotRequired

**Signature SMB non exigée sur les contrôleurs de domaine**

*Pourquoi c'est dangereux :* Tant que la signature n'est pas obligatoire, un attaquant peut forcer une session non signée et la relayer.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Activer « Serveur réseau Microsoft - communications signées numériquement (toujours) » sur l'OU Domain Controllers.

**Précautions :**

- Très vieux clients SMB (imprimantes, NAS) peuvent ne plus accéder aux partages SYSVOL/NETLOGON.

**Vérification :** RequireSecuritySignature = 1 dans LanmanServer\\Parameters sur les DC.

**À traiter après :** A-SMB2SignatureNotEnabled

### A-SmartCardPwdRotation

**Rotation automatique des secrets des comptes carte à puce désactivée**

*Pourquoi c'est dangereux :* Le secret NTLM des comptes « carte à puce obligatoire » ne change jamais ; s'il est volé, il reste valable à vie.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction automatique · Semaine par défaut : Semaine 2

**Actions :**

1. Vérifier le niveau fonctionnel (Windows Server 2016 minimum).
2. Mettre msDS-ExpirePasswordsOnSmartCardOnlyAccounts à TRUE à la racine du domaine.

**Vérification :** Get-ADObject &lt;racine&gt; -Properties msDS-ExpirePasswordsOnSmartCardOnlyAccounts renvoie True.

### A-SmartCardRequired

**Comptes carte à puce dont le secret n'a pas changé depuis longtemps**

*Pourquoi c'est dangereux :* Ces comptes possèdent un secret NTLM caché qui ne change pas ; volé une fois, il donne un accès permanent.

Gravité **Haute** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 1

**Actions :**

1. Activer la rotation automatique (A-SmartCardPwdRotation).
2. Pour un effet immédiat, décocher puis recocher « carte à puce requise » afin de régénérer le secret.

**Vérification :** pwdLastSet des comptes concernés est récent.

**À traiter après :** A-SmartCardPwdRotation

### A-UnixPwd

**Mots de passe stockés dans les attributs unixUserPassword / userPassword**

*Pourquoi c'est dangereux :* Ces attributs peuvent contenir des mots de passe lisibles par d'autres utilisateurs de l'annuaire.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Vider les attributs unixUserPassword et userPassword des comptes listés.
2. Changer le mot de passe des comptes concernés.

**Précautions :**

- Vérifier qu'aucun système Unix/Linux ne s'appuie encore sur ces attributs.

**Vérification :** Get-ADUser -LDAPFilter "(\|(unixUserPassword=*)(userPassword=*))" ne renvoie rien.

### A-WSUS-SslProtocol

**Serveur WSUS utilisant des protocoles SSL obsolètes**

*Pourquoi c'est dangereux :* Les mises à jour peuvent être interceptées et altérées si le canal chiffré est faible.

Gravité **Moyenne** · Impact production **Modéré** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Désactiver SSL 2.0/3.0 (et idéalement TLS 1.0/1.1) sur le serveur WSUS puis redémarrer.

**Vérification :** Les clés SCHANNEL du serveur WSUS désactivent les protocoles obsolètes.

### A-WeakRSARootCert

**Certificat avec une clé RSA inférieure à 1024 bits**

*Pourquoi c'est dangereux :* Une clé RSA aussi courte peut être cassée ; le certificat n'offre plus aucune garantie.

Gravité **Moyenne** · Impact production **Faible** · Effort **Faible** · Correction assistée · Semaine par défaut : Semaine 2

**Actions :**

1. Retirer le certificat de la GPO et réémettre les certificats dépendants avec une clé d'au moins 2048 bits.

**Vérification :** Le certificat n'apparaît plus dans les GPO.

### A-WeakRSARootCert2

**Certificat avec une clé RSA entre 1024 et 2048 bits**

*Pourquoi c'est dangereux :* Ces clés sont considérées comme trop faibles pour une utilisation à long terme.

Gravité **Faible** · Impact production **Faible** · Effort **Moyen** · Correction assistée · Semaine par défaut : Semaine 4

**Actions :**

1. Planifier le remplacement par un certificat RSA 2048 bits minimum puis retirer l'ancien de la GPO.

**Vérification :** Le certificat n'apparaît plus dans les GPO.
