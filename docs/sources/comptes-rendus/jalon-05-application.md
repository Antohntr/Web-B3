# Compte rendu — Jalon 5 : application Windows installable

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 16/10/2026
**Statut :** Terminé — 125 tests automatisés au vert (116 précédents + 9 nouveaux) ; exécutable et installateur construits sur le poste Windows

---

## 1. Objectif du jalon

Au jalon 4, le site se lançait par une commande PowerShell et s'utilisait dans le
navigateur. Le porteur du projet a demandé une solution plus professionnelle : **une vraie
application** qui s'installe et s'ouvre par un double-clic, sans commande ni navigateur.

Trois solutions ont été proposées ; l'application Windows installable a été retenue :

| Solution | Avantages | Inconvénients | Décision |
|---|---|---|---|
| **Application Windows installable** | Double-clic, fenêtre propre, rapport jamais sur le réseau | Exécutable à construire sous Windows, non signé | **Retenue** |
| Site interne (service Windows sur un serveur) | Un seul serveur pour toute l'équipe | Serveur à maintenir, comptes utilisateurs à ajouter | Écartée |
| Site public sur Internet | Accessible de partout | Rapports AD envoyés sur Internet, hébergement payant | Écartée (risque de confidentialité) |

## 2. Choix techniques

| Besoin | Choix | Alternatives écartées |
|---|---|---|
| Fenêtre native | **pywebview 6.2** avec le moteur Microsoft Edge WebView2 (présent sur Windows 10/11) | Electron (plus de 150 Mo, ajoute Node.js) ; réécriture en Tkinter ou Qt (des semaines de travail pour une interface moins aboutie) |
| Exécutable autonome | **PyInstaller 6.22** en mode dossier, fenêtré, sans compression UPX | Mode fichier unique : démarrage plus lent et davantage de faux positifs antivirus |
| Installateur | **Inno Setup 6** : installation par utilisateur, sans droits administrateur | MSI (WiX) : plus complexe pour un gain nul ici |

L'interface du jalon 4 est **réutilisée telle quelle** : l'application affiche le même site
dans sa fenêtre. Le moteur (lecture, priorisation, scripts) n'est pas modifié.

## 3. Fonctionnement

![Architecture de l'application : l'exécutable démarre un serveur local caché et l'affiche dans une fenêtre native ; seule cette fenêtre peut l'utiliser.](../figures/application.png)

Au double-clic sur `ADRemedy.exe` (`adremedy/bureau.py`) :

1. le site démarre en arrière-plan sur `127.0.0.1`, sur un **port libre tiré par le
   système** : il n'est jamais joignable depuis le réseau ;
2. un **jeton aléatoire** est tiré : la fenêtre l'utilise une fois (`/demarrage`), il est
   placé dans un cookie `HttpOnly`, et toute requête sans ce cookie est refusée (403) ;
3. une fenêtre native affiche le site (titre, icône, barre des tâches, aucune barre
   d'adresse) ;
4. à la fermeture, le serveur s'arrête et les analyses en mémoire disparaissent.

| Comportement | Réalisation |
|---|---|
| Une seule instance | Mutex Windows nommé ; message si l'application est déjà ouverte |
| Exports PDF, ZIP, scripts | Téléchargements autorisés dans la fenêtre (dossier Téléchargements) |
| Liens de documentation | Ouverts dans le navigateur par défaut (`target="_blank"`) |
| Suivi « Marquer comme fait » | Profil WebView2 persistant dans `%LOCALAPPDATA%\ADRemedy` |
| WebView2 absent | Repli automatique dans le navigateur, avec un message d'explication |
| Journal technique | `%LOCALAPPDATA%\ADRemedy\adremedy.log`, sans aucun contenu de rapport |
| Contrôle de l'exécutable | `ADRemedy.exe --autotest` : analyse du rapport de démonstration, PDF, ZIP, 187 fiches |
| Aide adaptée | En mode application, la page Aide masque la documentation de l'API |

## 4. Installateur

`packaging/ADRemedy.iss` produit `ADRemedy-0.5.0-installation.exe` :

- installation **par utilisateur** dans `%LOCALAPPDATA%\Programs\ADRemedy`, sans droits
  administrateur (installation pour tous les utilisateurs possible sur demande) ;
- assistant en français, icône dédiée, informations de version dans les propriétés du fichier ;
- raccourcis du menu Démarrer : **ADRemedy**, **Guide d'utilisation** (PDF),
  **Vérifier le poste d'administration** (`Test-PrerequisAD.ps1`), **Désinstaller** ;
  raccourci sur le Bureau en option ;
- détection du composant WebView2 avec message explicatif s'il manque ;
- désinstallation propre, y compris des données locales de l'application.

Un **guide d'utilisation** (Word et PDF, 9 pages) accompagne l'application : installation,
analyse d'un rapport, exports, exécution des scripts, confidentialité, dépannage.

## 5. Construction

`packaging/Construire-Application.ps1` enchaîne, sur un poste Windows 10/11 64 bits :
environnement Python dédié, bibliothèques (dont pywebview et PyInstaller), tests,
PyInstaller, vérification de l'exécutable (`--autotest`), puis Inno Setup (proposé à
l'installation avec winget s'il est absent). Résultat dans `dist\`.

Un exécutable Windows ne peut être construit que sous Windows : cette étape finale est donc
lancée sur le poste du porteur du projet.

## 6. Vérifications réalisées

| Vérification | Résultat |
|---|---|
| Tests automatisés (`test_bureau.py`, 9 tests) | Jeton d'accès (refus sans jeton, cookie protégé), parcours complet en mode application, aide adaptée, liens externes, serveur local et autotest, repli navigateur, fichiers d'empaquetage |
| Fenêtre pywebview réelle (moteur Qt, poste Linux de développement) | Ouverture de `/demarrage`, redirection vers l'accueil, pages servies via le jeton |
| Construction PyInstaller complète (poste Linux de développement) | Exécutable autonome de 50 Mo ; `--autotest` réussi : données, fiches, modèles et exports bien embarqués |
| Analyse statique du script de construction | PSScriptAnalyzer : 0 avertissement |
| Suite complète | 125 tests réussis avec PowerShell 7 |
| **Construction sur le poste Windows 11** (`Construire-Application.ps1`) | Tests réussis, `ADRemedy.exe` construit, autotest réussi (accès sans jeton refusé, analyse, synthèse, script, PDF, ZIP, 187 fiches), Inno Setup installé par winget, installateur `ADRemedy-0.5.0-installation.exe` produit |

Un correctif a été nécessaire lors de la première construction : sous Windows, l'horloge
avance par pas d'environ 15 ms, et une analyse dont la durée de vie était nulle n'expirait
pas si elle était relue dans le même pas. L'expiration est désormais calculée avec « ≥ ».

## 7. Limites

- **Exécutable non signé** : Windows SmartScreen demande une confirmation au premier
  lancement de l'installateur, et certains antivirus se méfient des applications
  PyInstaller. Le seul remède est un certificat de signature de code (payant).
- **Moteur WebView2** : présent sur Windows 11 et Windows 10 à jour ; à défaut, l'application
  s'ouvre dans le navigateur.
- **Construction sous Windows uniquement** : un exécutable Windows ne peut être produit que
  sur un poste Windows ; `Construire-Application.ps1` automatise entièrement cette étape.

## 8. Suite

Installer l'application avec l'installateur produit et vérifier le parcours complet dans la
fenêtre (dépôt, plan, exports, liens externes). Puis, comme
prévu, valider les scripts de remédiation sur un laboratoire Active Directory.
