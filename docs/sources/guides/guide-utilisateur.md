# Guide d'utilisation — ADRemedy

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Sous-titre :** Installer l'application, analyser un rapport PingCastle et appliquer les corrections
**Auteur :** Antoine
**Date :** 16/10/2026
**Version :** ADRemedy 0.5.0

---

## 1. À quoi sert ADRemedy

ADRemedy lit le rapport d'audit **PingCastle** de votre domaine Active Directory et vous
indique **quoi corriger, dans quel ordre et pourquoi**. Pour chaque faille, il fournit une
fiche en français et un **script PowerShell** prudent : il simule d'abord, demande
confirmation, journalise chaque action et sait revenir en arrière.

Le rapport ne quitte jamais votre poste : l'application fonctionne entièrement en local,
sans connexion Internet.

## 2. Installer l'application

### 2.1 Configuration requise

| Élément | Exigence |
|---|---|
| Système | Windows 10 ou 11, 64 bits |
| Droits | Aucun droit administrateur pour installer l'application |
| Composant | Microsoft Edge WebView2 (déjà présent sur Windows 11 et sur Windows 10 à jour) |
| Espace disque | Environ 100 Mo |

### 2.2 Installation

1. Lancez **ADRemedy-0.5.0-installation.exe**.
2. Si Windows affiche « Windows a protégé votre ordinateur » : cliquez sur **Informations
   complémentaires**, puis **Exécuter quand même**. Ce message apparaît pour tout logiciel
   qui n'est pas signé par un certificat commercial.
3. Suivez l'assistant : choisissez si vous voulez un raccourci sur le Bureau, puis
   **Installer**.
4. Cochez **Lancer ADRemedy** et cliquez sur **Terminer**.

L'application s'installe dans `%LOCALAPPDATA%\Programs\ADRemedy`. Le menu Démarrer contient
un dossier **ADRemedy** avec :

| Raccourci | Rôle |
|---|---|
| ADRemedy | Ouvre l'application |
| Guide d'utilisation | Ce document |
| Vérifier le poste d'administration | Contrôle les outils et les droits nécessaires aux scripts (section 5.1) |
| Désinstaller ADRemedy | Supprime l'application et ses données locales |

> Si le composant WebView2 est absent, l'installateur vous prévient : ADRemedy s'ouvre
> alors dans votre navigateur au lieu de sa propre fenêtre. Pour retrouver la fenêtre,
> installez le composant gratuit « Evergreen Runtime » depuis le site de Microsoft.

## 3. Obtenir le rapport PingCastle

1. Téléchargez PingCastle sur **pingcastle.com** et décompressez-le sur un poste joint au
   domaine.
2. Lancez `PingCastle.exe --healthcheck` avec un simple compte utilisateur du domaine.
3. Récupérez le fichier **`ad_hc_<domaine>.xml`** créé dans le même dossier. C'est ce
   fichier qu'ADRemedy analyse, pas le rapport HTML.

Le rapport décrit les faiblesses de votre domaine : conservez-le dans un dossier protégé et
ne l'envoyez pas par messagerie.

## 4. Analyser le rapport

### 4.1 Déposer le rapport

Ouvrez ADRemedy, puis glissez le fichier XML dans la zone de dépôt (ou cliquez sur
**Choisir un fichier**) et sur **Analyser le rapport**. Pour découvrir l'outil sans rapport,
cliquez sur **Essayer avec le rapport de démonstration**.

![Écran d'accueil : zone de dépôt du rapport.](../figures/ecran_depot.png)

Si le fichier est refusé, le message explique pourquoi : rapport HTML au lieu du XML,
fichier d'un autre type, fichier de plus de 100 Mo.

### 4.2 Lire la synthèse

La synthèse affiche le **score global** (0 = parfait, 100 = critique), les quatre catégories
de PingCastle et la **trajectoire** : le score attendu à la fin de chaque semaine si le plan
est suivi. C'est un objectif, pas une garantie : seul un nouvel audit PingCastle mesure le
résultat réel.

![Synthèse de l'analyse.](../figures/ecran_synthese.png)

### 4.3 Suivre le plan sur 4 semaines

| Étape | Contenu |
|---|---|
| Semaine 1 — Quick wins | Gain de sécurité important, risque de casse faible |
| Semaine 2 — Consolidation | Impact modéré : vérifier les usages avant d'appliquer |
| Semaine 3 — Durcissement majeur | Fort risque de casse : audit préalable, fenêtre de maintenance |
| Semaine 4 — Maintenance et nettoyage | Hygiène et bonnes pratiques |
| Projets structurants | Chantiers longs (migrations, remplacements) |

Chaque carte indique la gravité, l'impact sur la production, le mode de correction et la
**raison** de sa place dans le plan. Cochez **Marquer comme fait** au fur et à mesure : le
suivi est enregistré sur ce poste.

![Plan de la semaine 1.](../figures/ecran_plan.png)

### 4.4 Ouvrir la fiche d'une action

La fiche détaille le constat du rapport, les objets concernés, le danger, les étapes, les
précautions et la commande de vérification. La partie **Script PowerShell** donne les
commandes à copier pour la simulation, l'exécution et le retour arrière.

![Fiche d'une action.](../figures/ecran_action.png)

### 4.5 Exporter

Le menu **Exporter** propose :

- le **rapport PDF** (synthèse, plan, fiches des failles détectées), à joindre à un compte
  rendu ou à présenter à la direction ;
- **tous les scripts PowerShell** dans une archive ZIP, rangés par semaine, avec un fichier
  `LISEZMOI.txt` qui donne l'ordre d'exécution ;
- le **plan complet** au format JSON.

Les fichiers sont enregistrés dans votre dossier **Téléchargements**. Le plan de la semaine
affichée peut aussi être téléchargé seul depuis la colonne de droite.

### 4.6 Autres fonctions

| Menu | Rôle |
|---|---|
| Fiches (187) | Consulter toutes les règles PingCastle et télécharger le script générique de chacune |
| Comparer | Déposer le rapport d'avant et celui d'après la remédiation pour mesurer l'évolution |
| Aide | Rappel des commandes, mesures de sécurité |

L'analyse reste disponible tant que l'application est ouverte (60 minutes d'inactivité au
plus). Le bouton **Effacer l'analyse** la supprime immédiatement ; fermer l'application
l'efface aussi.

## 5. Appliquer les corrections

### 5.1 Préparer le poste d'administration

Les scripts s'exécutent sur un **poste d'administration** joint au domaine (ou sur un
contrôleur de domaine), avec un **compte d'administration dédié**. Lancez le raccourci
**Vérifier le poste d'administration** : il contrôle, sans rien modifier, les outils
d'administration Microsoft (RSAT), les droits et l'accès aux contrôleurs de domaine, et
indique comment installer ce qui manque.

Une seule fois par compte, autorisez les scripts : `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
Après les avoir lus, débloquez les scripts téléchargés : `Get-ChildItem *.ps1 | Unblock-File`.

### 5.2 Exécuter un script

| Commande | Effet |
|---|---|
| `.\Remediate-<règle>.ps1` | **Simulation** : affiche ce qui serait corrigé, ne modifie rien |
| `.\Remediate-<règle>.ps1 -Executer` | Applique les corrections ; demande de taper **OUI** pour les corrections sensibles |
| `.\Remediate-<règle>.ps1 -Restaurer <fichier.json> -Executer` | Retour arrière à partir de la sauvegarde |
| `Get-Help .\Remediate-<règle>.ps1 -Full` | Aide complète et paramètres propres à la règle |

Chaque exécution écrit un journal et une sauvegarde de l'état d'origine dans
`C:\Logs_Remediation_AD\<règle>\`.

Bonnes pratiques :

1. Disposez d'une **sauvegarde récente** de l'Active Directory avant de commencer.
2. **Simulez toujours d'abord**, lisez le résultat, puis exécutez.
3. Respectez l'ordre du plan : certaines corrections dépendent d'autres.
4. Pour les corrections par stratégie de groupe, testez d'abord sur une OU pilote (paramètre `-CibleLien`).
5. Les actions marquées **irréversibles** (mot de passe krbtgt, corbeille AD…) ne peuvent pas
   être annulées par le retour arrière : lisez leurs précautions.
6. Relancez PingCastle à la fin de chaque semaine et comparez les rapports (menu **Comparer**).

## 6. Confidentialité

- Le rapport n'est jamais écrit sur le disque par ADRemedy et n'est envoyé nulle part.
- Le serveur interne de l'application n'est joignable que depuis ce poste, et uniquement par
  la fenêtre ADRemedy (jeton d'accès tiré à chaque ouverture).
- Les seuls fichiers conservés sont ceux que vous exportez, le suivi « fait » et un journal
  technique sans contenu du rapport (`%LOCALAPPDATA%\ADRemedy\adremedy.log`).

## 7. Dépannage

| Symptôme | Solution |
|---|---|
| « Windows a protégé votre ordinateur » | Informations complémentaires, puis Exécuter quand même |
| L'antivirus bloque ADRemedy | Faux positif fréquent pour les applications non signées : demandez une exception à votre service informatique |
| ADRemedy s'ouvre dans le navigateur avec un message | Composant WebView2 absent : installez « Evergreen Runtime » de Microsoft, ou utilisez ADRemedy ainsi en gardant le message ouvert |
| « ADRemedy est déjà ouvert » | L'application est déjà lancée : cherchez sa fenêtre dans la barre des tâches |
| « Aucune analyse en cours » | L'analyse a expiré après inactivité : déposez à nouveau le rapport |
| Un script affiche « Module requis absent » | Lancez « Vérifier le poste d'administration » et installez les outils RSAT indiqués |
| Un script affiche « Accès refusé » | Utilisez un compte membre des Admins du domaine (ou des Administrateurs de l'entreprise pour les règles de forêt) |

## 8. Désinstaller

Menu Démarrer > **ADRemedy** > **Désinstaller ADRemedy**, ou Paramètres > Applications.
La désinstallation supprime aussi les données locales de l'application. Les journaux des
scripts (`C:\Logs_Remediation_AD`) et vos exports sont conservés.
