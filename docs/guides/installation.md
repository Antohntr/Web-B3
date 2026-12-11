# Guide d'installation — ADRemedy

Ce guide s'adresse à **toute personne** qui veut utiliser l'outil : technicien,
administrateur système, étudiant. Il ne suppose aucune installation préalable.
Toutes les commandes se tapent dans **PowerShell** sous Windows.

> **Vous voulez seulement utiliser ADRemedy ?** Installez l'**application Windows** :
> lancez `ADRemedy-<version>-installation.exe` (aucune commande, aucun droit administrateur)
> et suivez le [guide d'utilisation](guide-utilisateur.pdf). Ce guide-ci reste utile pour
> préparer le poste qui exécutera les scripts (section 4), et pour installer l'outil depuis
> ses sources ou construire l'installateur (section 3.5).
>
> **Développeur du projet ?** Les tests, Git et l'éditeur sont décrits dans
> [`developpement.md`](developpement.md).

---

## Sommaire

0. [Vue d'ensemble : qui installe quoi ?](#0-vue-densemble--qui-installe-quoi-)
1. [Récupérer le projet](#1-récupérer-le-projet)
2. [Générer le rapport PingCastle](#2-générer-le-rapport-pingcastle)
3. [Installer l'outil (site, API, ligne de commande)](#3-installer-loutil-site-api-ligne-de-commande)
4. [Préparer le poste qui exécutera les scripts de remédiation](#4-préparer-le-poste-qui-exécutera-les-scripts-de-remédiation)
5. [Liste de contrôle finale](#5-liste-de-contrôle-finale)
6. [Dépannage](#6-dépannage)
7. [Désinstallation](#7-désinstallation)
8. [Sécurité et confidentialité](#8-sécurité-et-confidentialité)

---

## 0. Vue d'ensemble : qui installe quoi ?

L'utilisation complète de l'outil se fait en trois temps. Chaque temps a ses
propres besoins :

```
 ┌──────────────────────┐     ┌─────────────────────────┐     ┌──────────────────────────────┐
 │ 1. AUDIT             │     │ 2. ANALYSE              │     │ 3. REMÉDIATION               │
 │ PingCastle produit   │ ──► │ ADRemedy     │ ──► │ Exécution des scripts        │
 │ ad_hc_domaine.xml    │ XML │ lit le rapport et       │ .ps1│ PowerShell sur l'annuaire    │
 │                      │     │ génère plan + scripts   │     │                              │
 └──────────────────────┘     └─────────────────────────┘     └──────────────────────────────┘
  Poste joint au domaine       N'importe quel poste Windows    Poste d'administration joint
  Compte utilisateur standard  Python 3.10+, aucun droit admin au domaine + outils RSAT
                                                               Compte administrateur AD
```

| Étape | Machine | Logiciels | Droits nécessaires | Section |
|---|---|---|---|---|
| 1. Audit | Poste membre du domaine | PingCastle | Simple utilisateur du domaine | [2](#2-générer-le-rapport-pingcastle) |
| 2. Analyse | Poste Windows 10/11 (domaine non requis) | Application ADRemedy (installateur), ou Python 3.10+ et bibliothèques du projet | Aucun droit administrateur | [3](#3-installer-loutil-site-api-ligne-de-commande) |
| 3. Remédiation | Poste d'administration membre du domaine | Windows PowerShell 5.1, RSAT (AD, GPO, DNS), WinRM | Admins du domaine (parfois Administrateurs de l'entreprise) | [4](#4-préparer-le-poste-qui-exécutera-les-scripts-de-remédiation) |

**Les trois étapes peuvent se faire sur la même machine.** Dans une PME, c'est souvent le
poste d'administration du technicien. Il faut alors suivre les sections 2, 3 et 4.

**Accès Internet nécessaire pendant l'installation** : téléchargement de Python, des
bibliothèques Python (pypi.org) et des outils RSAT (Windows Update). L'outil lui-même
fonctionne ensuite **sans Internet**.

---

## 1. Récupérer le projet

**Avec Git** (recommandé) :
```powershell
cd $env:USERPROFILE\Documents
git clone <adresse-du-dépôt> adremedy
cd adremedy
```

**Avec une archive ZIP** : décompresser l'archive, puis **débloquer les fichiers**.
Windows marque les fichiers téléchargés comme « provenant d'Internet » et refuse
ensuite d'exécuter les scripts PowerShell qu'ils contiennent :
```powershell
cd C:\chemin\vers\adremedy
Get-ChildItem -Recurse | Unblock-File
```

---

## 2. Générer le rapport PingCastle

### 2.1 Télécharger PingCastle

1. Télécharger PingCastle depuis le site officiel : https://www.pingcastle.com/download/
2. Décompresser l'archive dans un dossier, par exemple `C:\Outils\PingCastle`.
3. Débloquer les fichiers : `Get-ChildItem C:\Outils\PingCastle | Unblock-File`

> **Licence** : selon l'éditeur, PingCastle peut être utilisé gratuitement tant qu'on
> n'en tire aucun revenu ; une entreprise peut ainsi auditer **ses propres** systèmes.
> L'intégrer à une offre ou un service commercial (audit facturé à un client, par
> exemple) nécessite une licence payante : vérifier les conditions sur la page de
> téléchargement.

### 2.2 Lancer l'audit

Sur un poste **membre du domaine**, avec un **compte utilisateur standard** (aucun droit
d'administration n'est nécessaire) :

```powershell
cd C:\Outils\PingCastle
.\PingCastle.exe --healthcheck --server mondomaine.local
```

PingCastle produit deux fichiers dans le même dossier :

| Fichier | Usage |
|---|---|
| `ad_hc_mondomaine.local.html` | Rapport lisible dans un navigateur |
| `ad_hc_mondomaine.local.xml` | **Fichier à fournir à ADRemedy** |

> **Important** : ne pas réduire le niveau de détail de l'export (option `--level`).
> Sans détails, l'outil ne connaît pas les comptes et serveurs concernés et les
> scripts générés restent génériques.

---

## 3. Installer l'outil (site, API, ligne de commande)

### 3.1 Installation automatique (recommandée)

Ouvrir un **PowerShell normal** : depuis le menu Démarrer, cliquer simplement sur
« Windows PowerShell », **sans** « Exécuter en tant qu'administrateur ». Lancer ensuite :

```powershell
cd C:\chemin\vers\adremedy
powershell -ExecutionPolicy Bypass -File .\scripts\Installer-ADRemedy.ps1
```

Le script :
1. vérifie la présence de Python 3.10+ et propose de l'installer avec `winget` s'il manque ;
2. crée un environnement virtuel dans `%USERPROFILE%\venvs\adremedy` (hors OneDrive) ;
3. installe les bibliothèques du projet ;
4. lance les tests automatisés pour prouver que tout fonctionne.

> `-ExecutionPolicy Bypass` n'autorise l'exécution de scripts **que pour cette commande**.
> Aucun réglage de sécurité de Windows n'est modifié.

Options utiles :

| Option | Effet |
|---|---|
| `-SansTests` | Installation plus légère, sans les outils de test |
| `-Oui` | Accepte automatiquement l'installation de Python |
| `-CheminVenv D:\venvs\etm` | Autre emplacement pour l'environnement virtuel |

### 3.2 Installation manuelle (si le script ne peut pas être utilisé)

**a) Installer Python 3.12**

```powershell
winget install -e --id Python.Python.3.12
```
Sans `winget`, télécharger l'installateur sur https://www.python.org/downloads/windows/
et **cocher « Add python.exe to PATH »** dans la première fenêtre.

**Fermer puis rouvrir PowerShell**, puis vérifier :
```powershell
py --version        # doit afficher Python 3.10 ou plus
```

**b) Créer et activer l'environnement virtuel**

```powershell
py -m venv "$env:USERPROFILE\venvs\adremedy"
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned      # une seule fois, répondre O
& "$env:USERPROFILE\venvs\adremedy\Scripts\Activate.ps1"
```
L'invite de commande commence alors par `(adremedy)`. Il faudra relancer la ligne
`Activate.ps1` à chaque nouvelle fenêtre PowerShell.

**c) Installer les bibliothèques**

```powershell
cd C:\chemin\vers\adremedy
python -m pip install --upgrade pip
pip install -r requirements.txt
```

| Bibliothèque | Rôle |
|---|---|
| `defusedxml` | Lecture sécurisée des rapports XML (protection contre les attaques XXE) |
| `PyYAML` | Lecture de la base de connaissances des 187 règles |

### 3.3 Utiliser l'outil

```powershell
& "$env:USERPROFILE\venvs\adremedy\Scripts\Activate.ps1"
cd C:\chemin\vers\adremedy

# Lister les failles du rapport
python -m adremedy.parser C:\Audits\ad_hc_mondomaine.local.xml --details

# Générer le plan de remédiation sur 4 semaines (et l'exporter en JSON)
python -m adremedy.scoring C:\Audits\ad_hc_mondomaine.local.xml --json plan.json

# Générer les scripts PowerShell du plan (un dossier, ou une archive ZIP)
python -m adremedy.generator C:\Audits\ad_hc_mondomaine.local.xml --sortie C:\Remediation
python -m adremedy.generator C:\Audits\ad_hc_mondomaine.local.xml --zip C:\Remediation.zip

# Générer la bibliothèque complète : un script générique pour chacune des 187 règles
python -m adremedy.generator --toutes-les-regles --sortie C:\Remediation\bibliotheque
```

Un rapport fictif est fourni pour essayer sans domaine : `samples\ad_hc_lab.adremedy.local.xml`.

L'archive ZIP contient un dossier par semaine (`Semaine1` à `Semaine4`, puis `Projets`
pour les chantiers longs), un fichier `LISEZMOI.txt` qui donne **l'ordre d'exécution**
et `plan.json` (le plan complet). L'utilisation des scripts est décrite en
[section 4.8](#48-utiliser-un-script-de-remédiation).

### 3.4 Démarrer le site web et l'API

```powershell
cd C:\chemin\vers\adremedy
powershell -ExecutionPolicy Bypass -File .\scripts\Demarrer-ADRemedy.ps1
```

Le navigateur s'ouvre sur **http://127.0.0.1:8080**. Arrêt : `Ctrl+C` dans la fenêtre PowerShell.
Commande équivalente, environnement activé : `python -m adremedy.web --ouvrir`.

| Écran | Rôle |
|---|---|
| Analyser un rapport | Glisser-déposer du fichier `ad_hc_<domaine>.xml` (ou bouton « rapport de démonstration ») |
| Synthèse | Score global, scores par catégorie, trajectoire du score sur 4 semaines, répartition des actions |
| Plan sur 4 semaines | Une carte par action avec sa justification, filtres, « Marquer comme fait », ZIP des scripts de la semaine |
| Fiche action | Constat, danger, étapes, précautions, commandes Simulation / Exécution / Retour arrière, script `.ps1` |
| Fiches (187) | Toute la base de connaissances, avec le script générique de chaque règle |
| Comparer | Deux rapports du même domaine (avant / après) : évolution des scores, failles corrigées et nouvelles |
| Aide & API | Mode d'emploi des scripts, mesures de sécurité, documentation de l'API REST |

Exports (menu « Exporter ») : rapport **PDF** (synthèse, plan, fiches des règles déclenchées),
**ZIP** de tous les scripts avec l'ordre d'exécution, plan complet en **JSON**.

**API REST**, utilisable depuis un script :

```powershell
$plan = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/api/analyse `
    -ContentType 'application/xml' -InFile C:\Audits\ad_hc_mondomaine.local.xml
Invoke-WebRequest -Method Post -Uri "http://127.0.0.1:8080/api/analyse?format=zip" `
    -ContentType 'application/xml' -InFile C:\Audits\ad_hc_mondomaine.local.xml -OutFile scripts.zip
```

Les autres points d'accès (`/api/comparer`, `/api/regles`…) sont décrits sur la page **Aide & API** du site.

| Option de `Demarrer-ADRemedy.ps1` | Effet |
|---|---|
| `-Port 5000` | Autre port d'écoute |
| `-SansNavigateur` | N'ouvre pas le navigateur |
| `-Reseau` | Accessible depuis les autres postes (HTTP non chiffré : réseau d'administration ou proxy HTTPS uniquement) |
| `-CleApi <secret>` | L'API exige l'en-tête `X-API-Key: <secret>` (recommandé avec `-Reseau`) |

> **Confidentialité** : depuis la version 0.6.0, chaque rapport analysé est enregistré en
> clair dans l'historique local (`%LOCALAPPDATA%\ADRemedy\historique\<domaine>\`) pour suivre
> l'évolution du domaine ; il s'efface depuis la page Historique du domaine. Réservez donc
> ADRemedy à un poste d'administration personnel. L'analyse affichée reste en mémoire, liée à
> votre navigateur, et s'efface après 60 minutes d'inactivité, au bouton « Effacer
> l'analyse » ou à l'arrêt du serveur. Le suivi « Marquer comme fait » est
> enregistré dans votre navigateur uniquement.

### 3.5 Construire l'application Windows et son installateur

L'application (fenêtre native, sans navigateur ni commande) se construit **une fois**, sur
un poste Windows 10/11 64 bits, à partir des sources :

```powershell
cd C:\chemin\vers\adremedy
powershell -ExecutionPolicy Bypass -File .\packaging\Construire-Application.ps1
```

Le script prépare un environnement Python dédié (`%USERPROFILE%\venvs\adremedy-construction`),
installe pywebview et PyInstaller, lance les tests, construit `dist\ADRemedy\ADRemedy.exe`,
le vérifie (`ADRemedy.exe --autotest`) puis fabrique l'installateur
`dist\ADRemedy-<version>-installation.exe` avec **Inno Setup 6** (gratuit ; le script propose
de l'installer avec winget s'il est absent). Durée : 3 à 5 minutes.

| Option | Effet |
|---|---|
| `-SansTests` | Ne lance pas les tests |
| `-SansInstallateur` | S'arrête à `dist\ADRemedy\` (dossier utilisable tel quel : double-clic sur `ADRemedy.exe`) |
| `-Oui` | Installe Inno Setup sans poser la question |

C'est le fichier `dist\ADRemedy-<version>-installation.exe` qu'on distribue. Il installe
l'application pour l'utilisateur courant, crée les raccourcis (menu Démarrer, Bureau en
option, guide d'utilisation, vérification du poste d'administration) et une désinstallation
propre. L'exécutable n'étant pas signé, Windows SmartScreen demande une confirmation au
premier lancement de l'installateur (« Informations complémentaires » puis « Exécuter quand
même »).

---

## 4. Préparer le poste qui exécutera les scripts de remédiation

Les scripts générés modifient Active Directory, les GPO, le DNS et la configuration des
contrôleurs de domaine. Ils ont donc besoin des **outils d'administration Microsoft
(RSAT)**, de **droits d'administration** et d'un **accès aux contrôleurs de domaine**.

### 4.1 Choisir le bon poste

| Recommandé | Acceptable (petite structure) | À éviter |
|---|---|---|
| Poste d'administration dédié, joint au domaine, Windows 10/11 ou Windows Server 2016+ | Directement un contrôleur de domaine (les outils RSAT y sont déjà) | Le poste bureautique de tous les jours (mails, navigation) : un compte administrateur ne doit pas s'y connecter |

### 4.2 Vérification automatique

Le script `Test-PrerequisAD.ps1` contrôle tout, **sans rien modifier** :

```powershell
cd C:\chemin\vers\adremedy
powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1
```

Exemple de résultat :
```
[OK       ] PowerShell                                   Version 5.1.22621.4391
[OK       ] Module ActiveDirectory                       Comptes, groupes, ACL, délégations…
[MANQUANT ] Module GroupPolicy                           Absent. … Installer : Add-WindowsCapability …
[ATTENTION] Droits « Administrateurs de l'entreprise »   Non : requis seulement pour les familles foret, …
[OK       ] WinRM vers les DC                            2 contrôleur(s) joignable(s) en PowerShell à distance
```

| Statut | Signification |
|---|---|
| `OK` | Prérequis rempli |
| `ATTENTION` | Fonctionne, mais certains scripts ne pourront pas aller au bout |
| `MANQUANT` | Bloquant : à corriger avant d'exécuter les scripts |

Pour **installer automatiquement** les outils RSAT manquants, ouvrir PowerShell **en
administrateur** et lancer :
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1 -Installer
```

### 4.3 Installer les outils RSAT manuellement

**Windows 10 (1809 et plus) et Windows 11**, PowerShell en administrateur :
```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
Add-WindowsCapability -Online -Name Rsat.GroupPolicy.Management.Tools~~~~0.0.1.0
Add-WindowsCapability -Online -Name Rsat.Dns.Tools~~~~0.0.1.0
Add-WindowsCapability -Online -Name Rsat.CertificateServices.Tools~~~~0.0.1.0
```
Autre méthode : *Paramètres → Système → Fonctionnalités facultatives → Ajouter une
fonctionnalité*, puis rechercher « RSAT ».

**Windows Server 2016 / 2019 / 2022 / 2025**, PowerShell en administrateur :
```powershell
Install-WindowsFeature RSAT-AD-PowerShell, RSAT-ADDS-Tools, GPMC, RSAT-DNS-Server, RSAT-ADCS-Mgmt
```

**Rôle de chaque composant** (le nombre de règles qui en ont besoin est indiqué entre parenthèses) :

| Composant | Indispensable ? | Utilisé pour |
|---|---|---|
| Module `ActiveDirectory` + repadmin, dcdiag, netdom | **Oui** (les 187 règles) | Chaque script identifie d'abord le domaine (`Get-ADDomain`) ; comptes, groupes, ACL, délégations, approbations, krbtgt |
| Module `GroupPolicy` (GPMC) | **Oui** (59 règles) | Création des GPO de durcissement (LLMNR, NTLM, signature SMB/LDAP, audit…) |
| Module `DnsServer` | Si le rapport contient des règles `A-DnsZone*` (4 règles) | Sécurisation des zones DNS |
| Outils de l'autorité de certification | Si le rapport contient des règles `A-Cert*` (8 règles) | Modèles de certificats (ESC1 à ESC9) |
| Module `LAPS` (Windows LAPS) | Si le rapport contient `A-LAPS-Not-Installed` | Déploiement de LAPS |

Le **module LAPS** est intégré à Windows 10/11 et Windows Server 2019+ depuis la mise à
jour cumulative d'**avril 2023** : il suffit d'appliquer les mises à jour Windows.

**Après l'installation, fermer et rouvrir PowerShell** pour que les modules soient visibles.

### 4.4 Droits nécessaires

Utiliser un **compte d'administration dédié** (par exemple `adm-prenom.nom`), distinct du
compte de travail quotidien. Pour lancer PowerShell avec ce compte : clic droit sur
PowerShell en maintenant **Maj**, puis « Exécuter en tant qu'autre utilisateur ».

| Niveau | Groupe Active Directory | Règles concernées |
|---|---|---|
| Lecture | Simple utilisateur du domaine | 28 règles traitées par des scripts de **diagnostic** : systèmes obsolètes, inventaires, revue des comptes administrateurs |
| Domaine | **Admins du domaine** (Domain Admins) | 134 règles : la grande majorité |
| Forêt | **Administrateurs de l'entreprise** (Enterprise Admins) | 25 règles : dSHeuristics, corbeille AD, niveaux fonctionnels, PKI (`A-Cert*`), approbations (`T-*`) |

Le détail par famille de script est dans [`data/prerequis.yaml`](../../data/prerequis.yaml).

### 4.5 Accès à distance aux contrôleurs de domaine (WinRM)

20 règles s'appliquent directement **sur les contrôleurs de domaine** : désactivation du
spouleur d'impression, SMBv1, signature LDAP, journaux d'audit, DNS… Les scripts les
exécutent à distance avec PowerShell Remoting (WinRM).

- WinRM est **activé par défaut** sur Windows Server 2012 et plus récent.
- Le pare-feu doit autoriser le port **TCP 5985** du poste d'administration vers les DC.
- Vérification depuis le poste d'administration :
  ```powershell
  Test-WSMan -ComputerName dc01.mondomaine.local
  ```
- Si WinRM a été désactivé, sur le contrôleur de domaine (en administrateur) :
  ```powershell
  Enable-PSRemoting -Force
  ```

### 4.6 Autoriser l'exécution des scripts

Par défaut, Windows bloque les scripts PowerShell. Une seule fois par compte :
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
Les scripts **téléchargés** depuis le site doivent ensuite être débloqués avant leur
exécution (sinon : « … n'est pas signé numériquement ») :
```powershell
Get-ChildItem C:\Remediation\*.ps1 | Unblock-File
```

> Débloquer un script, c'est déclarer qu'on lui fait confiance : **lisez-le d'abord**.
> Les scripts générés sont commentés en français et **ne modifient rien sans le
> paramètre `-Executer`** : lancés seuls, ils simulent.

### 4.7 Dossier des journaux

Les scripts enregistrent chaque action dans `C:\Logs_Remediation_AD\`, ainsi qu'une
sauvegarde de l'état d'origine des objets pour pouvoir revenir en arrière. Le script de
vérification teste que ce dossier est accessible en écriture.

### 4.8 Utiliser un script de remédiation

Chaque script `Remediate-<règle>.ps1` est **autonome** (aucun module ADRemedy à installer)
et fonctionne avec Windows PowerShell 5.1 comme avec PowerShell 7. Son en-tête explique
en français le danger, le constat du rapport, les étapes, les précautions et la
vérification (`Get-Help .\Remediate-<règle>.ps1 -Full`).

```powershell
cd C:\Remediation\Semaine1

# 1. Simulation (par défaut) : le script interroge l'annuaire et affiche ce qu'il ferait
.\Remediate-A-LMHashAuthorized.ps1

# 2. Application : demande de taper OUI pour les corrections « assistées » ou irréversibles
.\Remediate-A-LMHashAuthorized.ps1 -Executer

# 3. Retour arrière à partir de la sauvegarde produite à l'étape 2
.\Remediate-A-LMHashAuthorized.ps1 -Restaurer "C:\Logs_Remediation_AD\A-LMHashAuthorized\20261016_101500_sauvegarde.json" -Executer
```

| Paramètre | Rôle |
|---|---|
| `-Executer` | Applique les modifications (sinon : simulation) |
| `-Restaurer <fichier.json>` | Annule les modifications d'une exécution précédente (simulé sans `-Executer`) |
| `-Force` | Pas de confirmation « OUI » (exécution planifiée, à réserver aux scripts déjà validés) |
| `-Serveur dc01.mondomaine.local` | Contrôleur de domaine à utiliser (par défaut : découverte automatique) |
| `-DossierJournaux D:\Logs` | Autre dossier de journaux (défaut `C:\Logs_Remediation_AD`) |
| `-CheminSysvol` | Chemin du SYSVOL si `\\<domaine>\SYSVOL\<domaine>` n'est pas joignable |
| Paramètres propres à la règle | Ex. `-Exclure svc_backup`, `-OUCibles "OU=Postes,DC=…"`, `-CibleLien` : voir `Get-Help` |

Bonnes pratiques :
- **Toujours simuler d'abord**, lire le résultat, puis exécuter.
- Les scripts **réinterrogent l'annuaire** : ils corrigent l'état réel au moment de
  l'exécution, pas une photo du rapport (qui peut dater de plusieurs jours).
- Les corrections par GPO créent une GPO dédiée nommée `ADRemedy - <règle>` : on peut
  la lier d'abord à une OU de test (`-CibleLien "OU=Test,DC=…"`), puis au domaine.
- Les actions **irréversibles** (mot de passe krbtgt, extension du schéma pour LAPS,
  corbeille AD, suppression d'approbation ou de SIDHistory…) sont signalées dans
  l'en-tête et demandent une confirmation ; elles ne peuvent pas être annulées par
  `-Restaurer`.
- Les règles en « procédure guidée » produisent un **diagnostic** (et souvent un
  inventaire CSV dans le dossier des journaux) puis affichent la procédure manuelle.
- Code de sortie : `0` si tout s'est bien passé, `1` en cas d'erreur (exploitable dans
  une tâche planifiée).

---

## 5. Liste de contrôle finale

| ✔ | Vérification | Commande |
|---|---|---|
| ☐ | Le rapport XML PingCastle est disponible | `Test-Path C:\Audits\ad_hc_*.xml` |
| ☐ | Python 3.10+ est installé | `py --version` |
| ☐ | L'outil est installé et ses tests passent | `.\scripts\Installer-ADRemedy.ps1` |
| ☐ | Le plan se génère | `python -m adremedy.scoring C:\Audits\ad_hc_….xml` |
| ☐ | L'application s'ouvre (installateur) | Raccourci **ADRemedy** du menu Démarrer, puis « rapport de démonstration » |
| ☐ | Le site démarre (installation depuis les sources) | `.\scripts\Demarrer-ADRemedy.ps1` puis bouton « rapport de démonstration » |
| ☐ | Les scripts se génèrent | `python -m adremedy.generator C:\Audits\ad_hc_….xml --zip C:\Remediation.zip` |
| ☐ | Un script s'exécute en simulation | `.\Remediate-<règle>.ps1` (aucune erreur rouge) |
| ☐ | Le poste d'administration a tous ses prérequis | `.\scripts\Test-PrerequisAD.ps1` (aucun `MANQUANT`) |
| ☐ | Un compte d'administration dédié est prêt | `whoami /groups \| findstr /i "admins"` |
| ☐ | Une sauvegarde récente de l'AD existe avant toute remédiation | `repadmin /showbackup` |

---

## 6. Dépannage

| Message ou symptôme | Cause | Solution |
|---|---|---|
| `py` ou `python` n'est pas reconnu | Python absent ou PATH non rechargé | Fermer et rouvrir PowerShell ; sinon réinstaller en cochant « Add python.exe to PATH » |
| `python` ouvre le Microsoft Store | Alias d'exécution Windows | Utiliser `py`, ou désactiver l'alias : *Paramètres → Applications → Paramètres avancés des applications → Alias d'exécution d'application* |
| « l'exécution de scripts est désactivée sur ce système » | Politique d'exécution | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| « … n'est pas signé numériquement » | Fichier marqué comme téléchargé d'Internet | `Unblock-File .\script.ps1` (après l'avoir lu) |
| `Activate.ps1` n'est pas reconnu | Environnement virtuel non créé | `py -m venv "$env:USERPROFILE\venvs\adremedy"` |
| `PermissionError: [WinError 5] Accès refusé` sur `pytest-of-…` ou `.pytest_cache` | Une exécution précédente en **administrateur** a créé ces dossiers | Dans un PowerShell administrateur : `Remove-Item -Recurse -Force "$env:LOCALAPPDATA\Temp\pytest-of-$env:USERNAME", .\.pytest_cache`, puis revenir en PowerShell normal |
| « Requirement already satisfied … Python312\lib » | L'environnement virtuel n'est pas activé : installation dans le Python principal | Activer l'environnement (`Activate.ps1`) puis relancer `pip install` |
| `pip` : erreur de connexion / SSL | Proxy d'entreprise | `$env:HTTPS_PROXY = "http://proxy:port"` puis relancer |
| `Add-WindowsCapability` : erreur **0x800f0954** | Poste géré par WSUS, qui ne distribue pas les fonctionnalités à la demande | GPO *Configuration ordinateur → Modèles d'administration → Système → « Spécifier les paramètres d'installation et de réparation des composants facultatifs »* → Activé + « Télécharger le contenu de réparation et les fonctionnalités optionnelles directement à partir de Windows Update », puis `gpupdate /force` |
| `Import-Module ActiveDirectory` : module introuvable | RSAT absent, ou PowerShell non relancé | Section [4.3](#43-installer-les-outils-rsat-manuellement), puis rouvrir PowerShell |
| « Unable to contact the server… Active Directory Web Services » | Port **TCP 9389** (ADWS) bloqué vers les DC | Ouvrir le port 9389 du poste vers les contrôleurs de domaine |
| `Test-WSMan` : accès refusé ou délai dépassé | WinRM désactivé ou pare-feu | `Enable-PSRemoting -Force` sur le DC ; ouvrir TCP 5985 |
| Site : « Le port 8080 est déjà utilisé » / erreur `[Errno 10048]` | Un autre logiciel occupe le port | `.\scripts\Demarrer-ADRemedy.ps1 -Port 5000` |
| Site : « Aucune analyse en cours » après un moment | Analyse effacée après 60 minutes d'inactivité, ou serveur redémarré | Déposer à nouveau le rapport |
| Site : « Formulaire expiré ou invalide » | Page ouverte avant un redémarrage du serveur | Recharger la page (F5) puis recommencer |
| Accents illisibles dans un script `.ps1` | Fichier réenregistré sans BOM UTF-8 par un éditeur | Réenregistrer en « UTF-8 avec BOM » (VS Code : barre d'état → encodage) |
| Script de remédiation : « Module requis absent : … » | Composant RSAT manquant pour cette famille | Section [4.3](#43-installer-les-outils-rsat-manuellement) ou `Test-PrerequisAD.ps1 -Installer` |
| Script : « Accès refusé » / « Insufficient access rights » | Compte sans le niveau de droits requis (domaine ou forêt) | Section [4.4](#44-droits-nécessaires) ; l'en-tête du script indique le niveau requis |
| Script : chemin SYSVOL introuvable | Nom DNS du domaine non résolu depuis le poste | `-CheminSysvol \\dc01.mondomaine.local\SYSVOL\mondomaine.local` |
| Script : `[Erreur] … Connexion WinRM` | DC ou serveur injoignable en PowerShell à distance | Section [4.5](#45-accès-à-distance-aux-contrôleurs-de-domaine-winrm) |
| `-Restaurer` termine avec « Action irréversible, restauration impossible » | L'action ne peut pas être annulée (krbtgt, schéma, SIDHistory…) | Normal : les autres actions de la sauvegarde sont bien restaurées |

---

## 7. Désinstallation

```powershell
# Environnement virtuel de l'outil
Remove-Item -Recurse -Force "$env:USERPROFILE\venvs\adremedy"

# Dossier du projet
Remove-Item -Recurse -Force C:\chemin\vers\adremedy

# (Optionnel) Outils RSAT — PowerShell administrateur, Windows 10/11
Get-WindowsCapability -Online -Name Rsat.* | Where-Object State -eq Installed | Remove-WindowsCapability -Online
```

Conserver le dossier `C:\Logs_Remediation_AD` : il contient l'historique des modifications
et les sauvegardes permettant un retour arrière.

---

## 8. Sécurité et confidentialité

- **Un rapport PingCastle est une cartographie des faiblesses du domaine.** Le stocker dans
  un dossier protégé, ne jamais l'envoyer par mail non chiffré, le supprimer après usage.
- L'outil fonctionne **entièrement en local** : aucun rapport n'est envoyé sur Internet.
- Les journaux de remédiation contiennent des noms de comptes et de serveurs : appliquer
  les mêmes précautions.
- Exécuter les scripts de remédiation **depuis un compte d'administration dédié**, jamais
  depuis un poste utilisé pour la messagerie ou la navigation.
- **Toujours** disposer d'une sauvegarde récente de l'Active Directory avant de commencer.
