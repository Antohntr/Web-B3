# Rapport final — ADRemedy

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Sous-titre :** Du rapport d'audit PingCastle au plan d'action et aux scripts PowerShell
**Auteur :** Antoine
**Formation :** Expert en cybersécurité — Oteria Cyber School (alternance)
**Date :** 11/12/2026
**Version :** ADRemedy 0.6.0

---

## Résumé

PingCastle est l'outil de référence pour auditer la sécurité d'un domaine Active
Directory, mais son rapport laisse l'administrateur seul face à des dizaines de failles
au vocabulaire spécialisé, sans ordre de traitement et avec la crainte de casser la
production. **ADRemedy** transforme n'importe quel rapport PingCastle en un plan de
remédiation priorisé sur quatre semaines et fournit, pour chaque faille, une fiche
vulgarisée et un script PowerShell sécurisé : simulation par défaut, journal, sauvegarde
de l'état d'origine et retour arrière.

Le projet couvre les **187 règles** de PingCastle. Il comprend un module de lecture
sécurisée du rapport, une base de connaissances de 187 fiches en français, un moteur de
priorisation qui arbitre entre gain de sécurité et risque de casse, un générateur de 187
scripts PowerShell validés contre un faux Active Directory, un site web Flask avec une API
REST, et une **application Windows installable** qui s'ouvre par un double-clic dans sa
propre fenêtre. Chaque rapport est conservé dans un **historique par domaine** qui montre
l'évolution du score, et chaque faille est expliquée (ce que c'est, comment un attaquant
l'exploite, ce qu'il obtient).

L'outil a été **validé sur un vrai domaine** : sur un Active Directory installé par défaut,
les scripts générés ont ramené le score PingCastle d'environ 75/100 à **5/100**. L'ensemble
est vérifié par **135 tests automatisés**, documenté de l'installation jusqu'au
développement, et publié sur GitHub avec un site de téléchargement.

## 1. Introduction

### 1.1 Contexte

Active Directory centralise l'authentification et les droits de la quasi-totalité des
systèmes d'information d'entreprise. Sa compromission donne à un attaquant le contrôle de
tout le domaine : c'est la cible privilégiée des rançongiciels. L'outil gratuit
**PingCastle** (Netwrix) audite un domaine en quelques minutes et produit un score de
risque de 0 (parfait) à 100 (critique), réparti en quatre catégories : objets obsolètes,
comptes à privilèges, relations d'approbation et anomalies.

### 1.2 Problématique

Sur le terrain, et en particulier dans les PME, trois difficultés empêchent de passer du
rapport à l'action :

| Difficulté | Conséquence |
|---|---|
| **Volume et jargon** : des dizaines de règles (Kerberoasting, délégation non contrainte, NTLMv1, krbtgt…) | Le technicien ne sait pas ce que chaque faille représente réellement |
| **Peur de la casse** : désactiver un protocole ou modifier l'authentification peut bloquer des applications métier | Les corrections sont repoussées, la faille reste ouverte |
| **Absence d'ordre** : le rapport donne un score, pas un plan | Personne ne sait par quoi commencer le lundi matin |

### 1.3 Objectif

Construire un outil qui réponde à la question « **et maintenant ?** » : à partir de
n'importe quel rapport PingCastle, dire quoi corriger, dans quel ordre, pourquoi, avec quel
risque pour la production, et fournir les commandes pour le faire en sécurité.

## 2. Cahier des charges

### 2.1 Exigences

| Exigence | Origine | Réponse apportée |
|---|---|---|
| Accepter **n'importe quel** rapport PingCastle, pas un seul | Porteur du projet | Parser fondé sur le code source officiel, tolérant aux règles inconnues et aux rapports incomplets |
| Couvrir le **maximum de règles**, utilisable en production | Porteur du projet | Les 187 règles ont une fiche et un script |
| Plan étape par étape sur **4 semaines** | Dossier initial | Matrice gravité × impact, dépendances, trajectoire du score |
| Scripts PowerShell sûrs : simulation, journal, retour arrière | Dossier initial | 187 scripts, simulation par défaut, sauvegarde JSON, `-Restaurer` |
| Site web avec dépôt facile du rapport, et une API | Porteur du projet | Site Flask (glisser-déposer) et API REST |
| Fonctionnement sous **Windows** | Porteur du projet | Scripts d'installation et de démarrage PowerShell, serveur Waitress |
| Solution professionnelle : **vraie application**, sans commande | Porteur du projet (après le jalon 4) | Application Windows installable : installateur, fenêtre native, raccourcis |
| Avancer **jalon par jalon** avec un compte rendu à chaque étape | Porteur du projet | Six jalons, six comptes rendus |
| Toute la remédiation passe par les scripts générés, sans commande manuelle | Porteur du projet (après le test sur un vrai domaine) | Corrections de la version 0.5.1 |
| Suivre l'évolution d'un domaine d'un rapport à l'autre | Porteur du projet (jalon 6) | Historique local par domaine (0.6.0) |
| Expliquer chaque faille clairement et brièvement | Porteur du projet (jalon 6) | « Comprendre la faille » pour les 187 règles (0.6.0) |
| Projet évalué : propre, documenté | Porteur du projet | Guides d'installation et de développement, tests, rapport final |

### 2.2 Hors périmètre

Rapports PingCastle « Cloud » (Entra ID), « Scanner » et consolidations multi-domaines ;
comptes utilisateurs ; exécution des scripts depuis le navigateur
(volontairement exclue : un site web ne doit pas détenir de droits d'administration sur
l'Active Directory).

## 3. Démarche et organisation

### 3.1 Découpage en jalons

Le projet a suivi la feuille de route du dossier d'architecture initial en quatre jalons,
complétée d'un cinquième puis d'un sixième à la demande du porteur du projet ; chacun a été
livré avec ses tests et son compte rendu :

| Jalon | Contenu | Livrables principaux | Compte rendu |
|---|---|---|---|
| 1 | Lecture sécurisée de n'importe quel rapport | `parser.py`, catalogue des 187 règles, rapport fictif de démonstration | 14/10/2026 |
| 2 | Base de connaissances et priorisation | 187 fiches en français, `scoring.py`, trajectoire du score | 14/10/2026 |
| 3 | Scripts PowerShell de remédiation | `generator.py`, 42 modèles, 187 scripts, faux Active Directory | 16/10/2026 |
| 4 | Site web et API REST | Application Flask, exports PDF / ZIP / JSON, comparaison de rapports | 16/10/2026 |
| 5 | Application Windows installable | `bureau.py`, exécutable PyInstaller, installateur Inno Setup, guide d'utilisation | 16/10/2026 |
| 6 | Validation sur un vrai domaine, historique, explications, publication | Versions 0.5.1 et 0.6.0, `historique.py`, `explications.yaml`, dépôt GitHub et site de téléchargement | 11/12/2026 |

### 3.2 Principes de travail

- **Partir des sources officielles** plutôt que d'un exemple : le format du rapport, les
  187 règles, leurs points et leurs références ANSSI et MITRE ATT&CK ont été extraits du
  code source de PingCastle (dépôt GitHub `netwrix/pingcastle`).
- **Sécurité dès la conception (DevSecOps)** : le rapport est une donnée sensible et un
  fichier non fiable ; chaque menace identifiée a une contre-mesure et un test.
- **Tester à chaque étape** : aucun jalon n'est livré sans tests automatisés au vert.
- **Documenter pour un tiers** : chaque livraison met à jour les guides, de façon qu'une
  autre personne puisse installer et utiliser l'outil sans aide.
- **Windows d'abord** : l'outil est installé, testé et livré sur le poste Windows du
  porteur du projet, avec vérification par empreintes MD5 à chaque livraison.

### 3.3 Environnement technique

| Domaine | Choix | Justification |
|---|---|---|
| Langage principal | Python 3.10+ | Lecture XML sécurisée (defusedxml), écosystème de tests, multiplateforme |
| Scripts de remédiation | PowerShell (Windows PowerShell 5.1 et 7) | Langage natif d'administration d'Active Directory, présent sur tous les serveurs |
| Modèles de scripts et de pages | Jinja2 | Un seul moteur, avec échappement contrôlé |
| Données | YAML (fiches, paramètres), JSON (catalogue) | Lisibles et modifiables sans programmer |
| Web | Flask 3.1 + Waitress 3.0 | Choix du porteur du projet ; Waitress fonctionne sous Windows sans IIS |
| PDF | ReportLab | Pur Python, s'installe sans compilateur |
| Application Windows | pywebview (moteur Edge WebView2), PyInstaller, Inno Setup | Réutilise le site tel quel dans une fenêtre native ; installateur sans droits administrateur |
| Qualité | pytest, PSScriptAnalyzer, Chromium (Playwright) | Tests unitaires, analyse statique PowerShell, rendu réel des pages |

## 4. Architecture

![Architecture d'ADRemedy : le site web s'appuie sur trois modules indépendants, alimentés par la base de connaissances et les modèles de scripts.](figures/architecture.png)

L'architecture reprend les quatre couches du dossier initial. Chaque module ne dépend que
du précédent à travers un modèle de données normalisé : si PingCastle change de format,
seul le parser est à adapter.

| Couche | Module | Rôle |
|---|---|---|
| 1. Ingestion | `parser.py`, `models.py`, `catalog.py` | Lit le XML de façon sûre et produit un `AuditReport` (domaine, scores, règles, objets concernés) |
| 2. Priorisation | `knowledge.py`, `scoring.py` | Associe une fiche à chaque règle, place chaque action dans une semaine, calcule la trajectoire du score |
| 3. Génération | `generator.py`, `templates/powershell/` | Produit un script autonome par action, avec les objets signalés par le rapport |
| 4. Interface | `web/`, `bureau.py`, `historique.py` | Site, API REST, exports, comparaison de rapports, historique par domaine ; application Windows qui affiche le site dans sa propre fenêtre |

Les trois premiers modules sont aussi utilisables en ligne de commande
(`python -m adremedy.parser`, `.scoring`, `.generator`), ce qui permet d'automatiser l'outil
sans passer par le site.

## 5. Réalisation

### 5.1 Lecture sécurisée du rapport (jalon 1)

Le parser lit le fichier `ad_hc_<domaine>.xml` avec **defusedxml** : DTD et entités sont
refusées, ce qui bloque les attaques XXE et « billion laughs ». La taille est limitée à
100 Mo avant lecture. Il reconnaît les erreurs fréquentes (rapport HTML déposé à la place
du XML, rapport d'un autre type) et les explique en français.

Il est conçu pour **n'importe quel rapport** : une règle inconnue (version de PingCastle plus
récente) est conservée et signalée, une valeur non numérique ne fait pas planter
l'analyse, et un contrôle de cohérence recalcule les scores avec la formule de PingCastle
(somme des points par catégorie plafonnée à 100, score global égal au maximum des
catégories) pour détecter un rapport incohérent.

Un rapport **fictif** mais réaliste (domaine `lab.adremedy.local`, 25 règles typiques
d'une PME) sert aux tests et à la démonstration, puisqu'aucun rapport réel n'est publié en
ligne.

### 5.2 Base de connaissances et priorisation (jalon 2)

Chaque règle dispose d'une **fiche en français** : titre, danger expliqué simplement,
gravité, impact sur la production, effort, mode de correction, étapes, précautions,
vérification et dépendances. Les fiches sont validées automatiquement au chargement.

| Gravité | Règles | Impact production | Règles | Mode de correction | Règles |
|---|---|---|---|---|---|
| Critique | 29 | Faible | 111 | Automatique | 53 |
| Haute | 64 | Modéré | 52 | Assisté (confirmation) | 92 |
| Moyenne | 54 | Élevé | 24 | Procédure guidée | 42 |
| Faible | 40 | | | | |

Le moteur place chaque faille dans le plan selon une **matrice gravité × impact** :

| Gravité \ Impact | Faible | Modéré | Élevé |
|---|---|---|---|
| Critique | Semaine 1 | Semaine 1 | Semaine 2 |
| Haute | Semaine 1 | Semaine 2 | Semaine 3 |
| Moyenne | Semaine 2 | Semaine 2 | Semaine 3 |
| Faible | Semaine 4 | Semaine 4 | Semaine 4 |

Des règles complémentaires affinent le résultat : les points attribués par PingCastle
relèvent la gravité (jamais ne l'abaissent), une correction n'est jamais planifiée avant
celles dont elle dépend, les règles à 0 point restent planifiées car ce sont de vraies
failles, et 19 chantiers de fond (migration de systèmes obsolètes, montée de niveau
fonctionnel…) vont dans une voie « Projets structurants ». Chaque action affiche sa
**justification** (par exemple : « Gravité relevée à critique (50 points PingCastle).
Gravité critique × impact production modéré → semaine 1. »).

Le moteur calcule enfin la **trajectoire du score** si le plan est suivi :

![Trajectoire du score global sur le rapport de démonstration : 13 actions à faible risque divisent le score par plus de deux dès la première semaine.](figures/trajectoire.png)

### 5.3 Scripts PowerShell de remédiation (jalon 3)

Plutôt que 187 scripts écrits à la main, les règles sont regroupées en **42 familles de
correction** (comptes, groupes, ACL, stratégies de groupe, contrôleurs de domaine, PKI,
DNS, approbations, RODC, LAPS, diagnostics…). Chaque famille est un modèle Jinja2 ; chaque
règle n'apporte que ses paramètres dans `data/scripts.yaml`. Le générateur produit un
script **autonome** par action, encodé en UTF-8 avec BOM pour Windows PowerShell 5.1.

![Cycle de vie d'un script : rien n'est modifié sans -Executer, et chaque modification est sauvegardée avant d'être appliquée.](figures/cycle.png)

| Garantie | Mise en œuvre |
|---|---|
| Rien n'est modifié par défaut | Sans `-Executer`, le script simule et affiche chaque action « Simulé » |
| L'état réel est corrigé, pas une photo | Le script réinterroge l'annuaire (filtres LDAP) au moment de l'exécution |
| Confirmation des actions sensibles | Les corrections assistées et irréversibles demandent de taper « OUI » |
| Traçabilité | Journal CSV de chaque action (Constat, Simulé, Appliqué, Ignoré, Erreur) |
| Réversibilité | Sauvegarde JSON de l'état d'origine avant chaque modification ; `-Restaurer` rejoue la sauvegarde à l'envers |
| Honnêteté sur l'irréversible | 12 règles signalées (krbtgt, schéma LAPS, corbeille AD, SIDHistory…) : la restauration l'indique au lieu d'échouer en silence |
| Aide intégrée | `Get-Help -Full` : danger, constat du rapport, objets signalés, étapes, précautions, prérequis |

**Sécurité du générateur.** Les données du rapport (noms de comptes, DN, lignes de détail)
ne sont jamais insérées telles quelles dans le code : elles passent par des filtres
d'échappement (chaînes entre apostrophes avec doublement des apostrophes, y compris
typographiques ; neutralisation des fins de commentaire). Un test génère des scripts à
partir d'un rapport piégé et vérifie qu'aucune charge n'apparaît dans le code exécutable.

**Validation sans Active Directory.** Faute de domaine de test, un **faux Active
Directory** a été écrit en PowerShell : il remplace les commandes des modules
ActiveDirectory, GroupPolicy, DnsServer, LAPS, WebAdministration et NetSecurity, simule un
domaine avec ses faiblesses et interprète les filtres LDAP. Chaque script y est exécuté
trois fois :

| Phase | Vérification | Résultat sur les 187 scripts |
|---|---|---|
| Simulation | L'état du faux AD est strictement inchangé | 187 / 187 |
| Exécution | Aucune erreur, l'état est modifié | 123 scripts appliquent 275 corrections, 0 erreur |
| Restauration | L'état redevient identique à l'origine | 112 / 112 scripts réversibles ; les 11 autres sont les actions irréversibles déclarées |

Les 64 scripts restants sont les 42 procédures guidées (diagnostic et inventaire CSV) et
22 règles dont la situation n'est pas reproduite dans le faux AD. L'analyse statique
PSScriptAnalyzer, avec contrôle de compatibilité Windows PowerShell 5.1, ne relève aucun
avertissement sur les 187 scripts.

### 5.4 Site web et API REST (jalon 4)

Le site suit le brief et les wireframes réalisés en amont. Il réutilise les trois modules
sans les modifier et se démarre sous Windows par `scripts\Demarrer-ADRemedy.ps1`.

![Écran de dépôt du rapport : glisser-déposer ou rapport de démonstration.](figures/ecran_depot.png)

![Synthèse : score global, scores par catégorie et trajectoire du score.](figures/ecran_synthese.png)

![Plan sur 4 semaines : une carte par action avec sa justification, filtres et suivi des actions réalisées.](figures/ecran_plan.png)

![Fiche action : constat du rapport, explication de la faille, étapes, précautions, références et commandes du script (captures de la version 0.6.0).](figures/ecran_action.png)

| Fonction | Détail |
|---|---|
| Exports | Rapport PDF (synthèse, plan, fiches des règles déclenchées), ZIP des scripts (tous ou par semaine, avec ordre d'exécution), plan JSON |
| Fiches (187) | Consultation de toute la base, recherche, script générique de chaque règle |
| Comparaison | Deux rapports du même domaine : évolution des scores, failles corrigées, nouvelles, persistantes |
| API REST | `POST /api/analyse` (JSON, ZIP ou PDF), `POST /api/comparer`, `GET /api/regles…` ; sans état, clé d'API optionnelle |
| Accessibilité | Cibles de 44 px, contraste 4,5:1, information jamais portée par la couleur seule, utilisable sur téléphone et sans JavaScript |

### 5.5 Application Windows (jalon 5)

À la demande du porteur du projet, l'outil est aussi livré comme une **application
Windows** : un installateur (`ADRemedy-<version>-installation.exe`) l'installe sans droits
administrateur, avec ses raccourcis, et l'application s'ouvre par un double-clic dans sa
propre fenêtre, sans navigateur ni commande.

![Architecture de l'application : l'exécutable démarre un serveur local caché et l'affiche dans une fenêtre native ; seule cette fenêtre peut l'utiliser.](figures/application.png)

L'application réutilise le site du jalon 4 : elle le démarre sur `127.0.0.1` et un port
aléatoire, et l'affiche dans une fenêtre native (pywebview et le moteur Microsoft Edge
WebView2). Un jeton tiré à chaque lancement garantit que seule cette fenêtre peut utiliser
le serveur. L'exécutable, construit avec PyInstaller, embarque Python, le moteur et les 187
fiches ; il se vérifie lui-même (`--autotest`). Un guide d'utilisation accompagne
l'installation.

### 5.6 Validation sur un vrai domaine et évolutions (jalon 6)

**Test sur un vrai domaine.** Le porteur du projet a monté un laboratoire : un serveur
Windows Server promu contrôleur du domaine `adremedy.local`, installé par défaut, sans
durcissement. Le plan produit par ADRemedy, appliqué avec les scripts générés, a fait passer
le score PingCastle d'environ **75/100 à 5/100**. Les 5 points restants correspondent à
l'absence d'un second contrôleur de domaine, chantier d'infrastructure qu'aucun script ne
peut réaliser.

Ce test a révélé ce que le faux Active Directory ne pouvait pas montrer, corrigé dans la
version 0.5.1 :

| Constat | Correction |
|---|---|
| Options de sécurité (LmCompatibilityLevel, signature LDAP et SMB…) toujours signalées après exécution | Écriture dans `GptTmpl.inf`, là où PingCastle les lit, avec l'extension « Sécurité » de la GPO |
| A-AuditDC toujours déclenchée | Sous-catégorie « DPAPI Activity » ajoutée ; `audit.csv` existant complété |
| Contrôles de groupes dépendants de la langue de Windows | Vérifications par SID |
| Échecs peu clairs sans droits suffisants | Contrôle des droits avant toute modification ; statut `[Conforme]` si rien n'est à faire |

**Historique par domaine (0.6.0).** Chaque rapport analysé est conservé sur le poste, classé
par domaine. L'onglet « Historique » affiche la courbe du score, les failles corrigées et
nouvelles d'un scan à l'autre, permet de rouvrir un ancien plan et d'effacer l'historique.

![Évolution d'un domaine scan après scan (scans fictifs créés à partir du rapport de démonstration).](figures/ecran_historique.png)

**« Comprendre la faille » (0.6.0).** Les 187 règles ont une explication en trois rubriques
(ce que c'est, comment un attaquant l'exploite, ce qu'il obtient), avec le nom des attaques
et des outils réels, affichée dans l'application, le PDF, l'aide des scripts et l'annexe.

**Publication.** Le code est publié sur GitHub (`Antohntr/Web-B3`), l'installateur dans une
Release, et un site de téléchargement statique (https://antohntr.github.io/Web-B3/) est
republié automatiquement par GitHub Actions.

## 6. Sécurité de l'outil

Un rapport PingCastle est à la fois une **cartographie des faiblesses** d'une entreprise et
un **fichier fourni par l'utilisateur**. Les mesures suivantes ont été prises sur
l'ensemble du projet, chacune vérifiée par un test automatisé :

| Menace | Mesure |
|---|---|
| Lecture de fichiers du serveur par XXE, saturation mémoire par entités | defusedxml, DTD et entités refusées |
| Déni de service par un fichier énorme | 100 Mo maximum, vérifiés avant lecture (HTTP 413) |
| Fuite du rapport | Envoi jamais écrit dans un fichier temporaire (que Flask crée par défaut au-delà de 500 Ko) ; plan gardé en mémoire 60 minutes au plus. Depuis la version 0.6.0, rapport conservé **en clair** dans l'historique du profil Windows de l'utilisateur : choix assumé pour un outil hors ligne sur un poste d'administration personnel ; effaçable par domaine et supprimé à la désinstallation |
| Nom de domaine piégé utilisé comme nom de dossier de l'historique | Clé de domaine nettoyée (`..`, `/`, `\`), clé inconnue refusée (404), effacement protégé par CSRF |
| Accès à l'analyse d'autrui | Identifiant aléatoire de 256 bits dans un cookie de session signé, `HttpOnly`, `SameSite=Strict`, jamais dans l'URL |
| Injection de code dans les scripts | Échappement systématique des données du rapport ; test avec rapport piégé |
| Injection HTML (XSS) | Échappement automatique de Jinja2, politique CSP stricte sans script ni style en ligne |
| Falsification de requête (CSRF) | Jeton synchronisé sur chaque formulaire |
| Clickjacking, mise en cache | `frame-ancestors 'none'`, `X-Frame-Options`, `Cache-Control: no-store` |
| Exposition réseau | Écoute sur 127.0.0.1 par défaut ; ouverture explicite avec avertissement et clé d'API |
| Utilisation du serveur de l'application par un autre programme du poste | Port aléatoire et jeton d'accès tiré à chaque lancement (cookie `HttpOnly`), refus 403 sinon |
| Modification accidentelle de l'AD | Simulation par défaut, confirmation, sauvegarde et retour arrière |

Le site n'utilise aucune ressource externe (pas de CDN ni de police en ligne) : il
fonctionne sur un réseau d'administration isolé.

## 7. Qualité et tests

| Fichier de tests | Tests | Périmètre |
|---|---|---|
| `test_parser.py` | 24 | Lecture, robustesse, XXE, taille, erreurs explicites |
| `test_knowledge.py` | 10 | 187 fiches, valeurs autorisées, dépendances, explications complètes et affichées |
| `test_scoring.py` | 20 | Matrice, relèvement par les points, dépendances, trajectoire |
| `test_prerequis.py` | 12 | Cohérence des prérequis, des scripts d'installation et de la documentation |
| `test_generator.py` | 22 | 187 scripts, encodage, conventions, anti-injection, ZIP ; PowerShell : syntaxe, PSScriptAnalyzer, faux AD |
| `test_web.py` | 32 | Parcours, exports, API, CSRF, XSS, XXE, taille, isolement et expiration des analyses, en-têtes |
| `test_bureau.py` | 9 | Jeton d'accès de l'application, mode application, repli navigateur, autotest, fichiers d'empaquetage |
| `test_historique.py` | 6 | Clé de domaine sûre, doublons, scan précédent, parcours sur deux scans, démonstration exclue, protections des pages |
| **Total** | **135** | 135 réussis avec PowerShell 7 ; 132 réussis et 3 ignorés sans PowerShell 7 |

Au-delà des tests automatisés : rendu des pages vérifié dans un navigateur réel en largeur
ordinateur et téléphone (aucune erreur JavaScript ni violation de la politique CSP),
contrôle visuel du PDF, ouverture réelle de la fenêtre de l'application, construction
complète de l'exécutable avec autotest réussi, **application du plan sur un vrai domaine**
(score ramené de 75 environ à 5/100), et à chaque livraison, exécution des tests
sur la copie installée sur le poste Windows.

En volume, le projet compte environ 2 400 lignes de Python applicatif, 3 200 lignes de
modèles PowerShell, 1 100 lignes de pages web, 1 900 lignes de tests (Python et
PowerShell) et 2 600 lignes de fiches de remédiation.

## 8. Écarts avec le dossier d'architecture initial

| Dossier initial | Réalisation | Raison |
|---|---|---|
| Entrée XML **ou JSON** | XML seulement (JSON en sortie) | PingCastle n'exporte nativement que XML et HTML |
| Identifiants d'exemple `A-InactiveAccount`, `P-NTLMv1` | `S-Inactive`, `S-OldNtlm` | Identifiants réels relevés dans le code source |
| Simulation avec `-WhatIf:$PSCmdlet.ShouldProcess(...)` | Simulation par défaut, `-Executer` pour appliquer | La syntaxe initiale inversait simulation et exécution |
| Journal écrit avant l'action | Journal après l'action, avec son résultat réel | Le journal initial indiquait « désactivé » même en simulation |
| `Get-ADUser -Filter { LastLogonDate -lt … }` | Filtres LDAP, comptes jamais connectés traités, comptes intégrés épargnés | Fiabilité et stabilité entre versions du module |
| Score résiduel visé unique | Trajectoire semaine par semaine | Le score global étant le maximum des catégories, une correction partielle peut ne pas le faire baisser |
| Flask **ou** FastAPI | Flask + Waitress | Choix du porteur du projet ; serveur de production compatible Windows |
| Plan sur 3 à 4 semaines | 4 semaines + voie « Projets structurants » | Certains chantiers (migration de systèmes) ne tiennent pas en 4 semaines |

## 9. Difficultés rencontrées

| Difficulté | Solution |
|---|---|
| Aucun rapport PingCastle réel disponible | Format reconstitué depuis le code source, recoupé avec un second outil open source ; rapport fictif réaliste |
| Aucun Active Directory de test | Faux Active Directory en PowerShell avec vérification simulation / exécution / restauration |
| Délimiteurs Jinja2 en conflit avec la syntaxe PowerShell | Délimiteurs propres au projet (`[% %]`, `[= =]`) |
| Pièges de PowerShell : tableaux d'un élément « déroulés », conversion `[bool]` lue comme une chaîne, portée perdue par `GetNewClosure()` | Corrections ciblées, chacune couverte par un test ou une règle de conception |
| Windows PowerShell 5.1 : le moindre message d'erreur de Python arrêtait le script de démarrage | Contrôle du code de retour au lieu de la sortie d'erreur |
| Fichiers verrouillés après une exécution en administrateur | Consigne d'utiliser un PowerShell normal, documentée dans le dépannage |
| Envois de plus de 500 Ko écrits sur disque par Flask | Classe de requête qui garde les fichiers en mémoire, avec test dédié |
| Démarrage par commande PowerShell jugé peu professionnel | Application Windows installable (jalon 5) |
| Un exécutable Windows ne se construit que sous Windows | Recette validée sur le poste de développement ; script de construction automatique pour le poste Windows |
| Scripts corrects sur le faux AD mais sans effet pour PingCastle sur le vrai domaine | Version 0.5.1 : écriture là où PingCastle lit (`GptTmpl.inf`), vérifications par SID |
| Application installée bloquée par le Contrôle intelligent des applications de Windows 11 (exécutable non signé) | Raccourcis lançant l'application avec l'interpréteur Python signé ; signature de code laissée en perspective |
| Publication du site en échec (« No artifacts named github-pages ») | Publications simultanées supprimées, outils GitHub Pages mis à jour |

## 10. Limites

- **Validation réelle partielle.** Le test sur un vrai domaine a porté sur un Active
  Directory installé par défaut, avec un seul contrôleur : les familles de scripts liées aux
  approbations, à la PKI ou aux contrôleurs en lecture seule ne sont vérifiées que contre le
  faux Active Directory. Le score de départ (environ 75) a été relevé, pas archivé.
- **Fiches rédigées à partir des sources officielles** : gravités et impacts sont des
  choix argumentés, qui gagneraient à être relus par un administrateur AD expérimenté.
- **Contexte de chaque entreprise** : certaines corrections dépendent de choix locaux (OU
  cibles de LAPS, comptes à exclure, groupes à conserver). Les scripts proposent des valeurs
  prudentes et des paramètres, mais ne remplacent pas la relecture.
- **Site prévu pour un usage local** ou sur un réseau d'administration, sans comptes
  utilisateurs ; une exposition plus large demanderait un proxy HTTPS et une authentification.
- **Application non signée** : Windows SmartScreen demande une confirmation au premier
  lancement de l'installateur, le Contrôle intelligent des applications de Windows 11 le
  bloque, et certains antivirus se méfient des exécutables PyInstaller.
- **Historique en clair** : les rapports conservés ne sont protégés que par la session
  Windows ; l'outil doit rester sur un poste d'administration personnel.

## 11. Perspectives

### 11.1 Compléter la validation sur laboratoire

Le premier test sur un vrai domaine est réalisé (section 5.6). Pour couvrir les règles qu'il
n'a pas pu déclencher :

1. Ajouter un second contrôleur de domaine (dernier point du score), une autorité de
   certification, une approbation avec un second domaine et un contrôleur en lecture seule.
2. Y introduire volontairement les faiblesses correspondantes, puis générer un rapport
   PingCastle.
3. Pour chaque script : simulation, exécution, vérification, retour arrière ; puis nouveau
   rapport, comparé dans l'historique à la trajectoire annoncée.
4. Reporter les écarts dans le faux Active Directory pour que les tests automatisés les
   couvrent.

### 11.2 Évolutions possibles

- Signature numérique des scripts générés (stratégie d'exécution `AllSigned`) et de
  l'application (certificat de signature de code), pour supprimer les avertissements et le
  blocage de Windows.
- Chiffrement optionnel de l'historique (par exemple avec DPAPI, lié au compte Windows).
- Prise en charge des rapports PingCastle Cloud (Entra ID).
- Mise à jour automatique du catalogue à chaque nouvelle version de PingCastle.
- Suivi de l'avancement partagé entre plusieurs administrateurs, avec authentification.

## 12. Conclusion

ADRemedy répond au besoin de départ : à partir de n'importe quel rapport PingCastle, il
indique quoi corriger, dans quel ordre et pourquoi, et fournit pour chacune des 187 règles
un script prudent par construction : il simule d'abord, demande confirmation, journalise,
sauvegarde et sait revenir en arrière. Les quatre jalons de la feuille de route, et les deux
ajoutés en cours de projet, sont réalisés, testés et documentés : l'outil s'installe comme
une application Windows, s'ouvre par un double-clic, garde l'historique de chaque domaine
et a fait passer un vrai domaine de 75 environ à 5/100.

Le projet a mobilisé des compétences complémentaires du métier d'expert en cybersécurité :
connaissance des attaques et du durcissement d'Active Directory, développement sécurisé
(DevSecOps), automatisation PowerShell, conception d'interface et conduite d'un projet par
jalons. La prochaine étape consiste à étendre le laboratoire (second contrôleur, PKI,
approbations) pour éprouver en conditions réelles les familles de scripts que le premier
test n'a pas pu couvrir.

## Annexe A — Documentation livrée

| Document | Contenu |
|---|---|
| `README.md` | Point d'entrée : quel fichier ouvrir, démarrage rapide, arborescence |
| `docs/rapport-final.pdf` | Ce rapport (Word et PDF) |
| `docs/comptes-rendus/` | Comptes rendus des jalons 1 à 6 (Word et PDF) |
| `CHANGELOG.md` | Journal des versions (0.5.0, 0.5.1, 0.6.0) |
| Site https://antohntr.github.io/Web-B3/ | Site de téléchargement de l'installateur (dossier `site-telechargement/`) |
| `docs/guides/guide-utilisateur.pdf` | Guide d'utilisation de l'application (Word et PDF) |
| `docs/guides/installation.md` | Installation complète sous Windows : PingCastle, outil, site, poste d'administration (RSAT, droits, WinRM), utilisation des scripts, dépannage |
| `docs/guides/developpement.md` | Conventions, tests, ajout d'une règle, générateur, faux AD, site web |
| `docs/annexes/` | Brief de l'interface, wireframes et les 187 fiches de remédiation |
| `docs/sources/` | Sources Markdown et figures à partir desquelles les documents Word et PDF sont générés |
| `packaging/` | Construction de l'application : PyInstaller, Inno Setup, `Construire-Application.ps1` |
| `scripts/` | `Installer-ADRemedy.ps1`, `Demarrer-ADRemedy.ps1`, `Creer-Raccourcis.ps1`, `Reinstaller-ADRemedy.bat`, `Test-PrerequisAD.ps1` |

## Annexe B — Glossaire

| Terme | Définition |
|---|---|
| Active Directory (AD) | Annuaire Microsoft qui gère les comptes, groupes, ordinateurs et droits d'un domaine |
| ACL / ACE | Liste de contrôle d'accès d'un objet / une entrée de cette liste (qui a quel droit) |
| AD DS | Services de domaine Active Directory : le rôle Windows Server qui fait d'un serveur un contrôleur de domaine |
| ANSSI | Agence nationale de la sécurité des systèmes d'information ; publie des points de contrôle Active Directory |
| CSP | Content Security Policy : en-tête qui limite ce qu'une page web a le droit de charger et d'exécuter |
| CSRF | Falsification de requête : un site tiers déclenche une action à l'insu de l'utilisateur |
| GPO | Stratégie de groupe : ensemble de paramètres appliqués aux ordinateurs et utilisateurs |
| Golden Ticket | Ticket Kerberos forgé avec le secret du compte krbtgt, donnant un accès total au domaine |
| Kerberoasting | Attaque qui récupère hors ligne le mot de passe d'un compte de service à partir de son ticket |
| krbtgt | Compte qui signe tous les tickets Kerberos du domaine |
| LAPS | Solution Microsoft qui rend unique et renouvelle le mot de passe administrateur local des postes |
| MITRE ATT&CK | Base de connaissances des techniques d'attaque |
| PingCastle | Outil d'audit de la sécurité d'Active Directory (Netwrix) |
| RSAT | Outils d'administration de serveur à distance (modules PowerShell Microsoft) |
| SDDL | Format texte d'un descripteur de sécurité (propriétaire et ACL) |
| WinRM | Service d'administration à distance de Windows, utilisé par PowerShell Remoting |
| XXE | Attaque par entité externe XML : un fichier XML piégé lit des fichiers du serveur |

## Annexe C — Références

| Source | Utilisation |
|---|---|
| PingCastle — github.com/netwrix/pingcastle | Format du rapport, 187 règles, calcul du score |
| ANSSI — points de contrôle Active Directory (cyber.gouv.fr) | Références de chaque règle |
| MITRE ATT&CK — attack.mitre.org | Techniques d'attaque associées aux règles |
| Documentation Microsoft (learn.microsoft.com) | Modules ActiveDirectory, GroupPolicy, DnsServer, Windows LAPS, durcissement |
| OWASP — owasp.org | Bonnes pratiques de sécurité web (CSRF, XSS, XXE, en-têtes) |
