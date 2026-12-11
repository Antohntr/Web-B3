# ADRemedy — Générateur de plan de remédiation Active Directory

> Tu as un rapport PingCastle ? **ADRemedy** te dit quoi corriger, et dans quel ordre.
> Cet outil transforme n'importe quel rapport d'audit PingCastle en plan de
> remédiation priorisé sur 4 semaines, avec des scripts PowerShell sécurisés
> (simulation par défaut, journalisation, retour arrière).

## Par où commencer ?

| Je veux… | J'ouvre… |
|---|---|
| **Lire le bilan complet du projet** | [`docs/rapport-final.pdf`](docs/rapport-final.pdf) |
| Lire le compte rendu d'un jalon | [`docs/comptes-rendus/`](docs/comptes-rendus/) — un PDF par jalon (01 à 06) |
| Savoir utiliser l'application | [`docs/guides/guide-utilisateur.pdf`](docs/guides/guide-utilisateur.pdf) |
| **Télécharger l'application** | Le site [antohntr.github.io/Web-B3](https://antohntr.github.io/Web-B3/) (installateur de la [dernière version](https://github.com/Antohntr/Web-B3/releases/latest)) |
| **Lancer l'application** | `scripts\Creer-Raccourcis.ps1` une fois, puis l'icône **ADRemedy** du Bureau |
| Installer l'outil pas à pas (PingCastle, poste d'administration…) | [`docs/guides/installation.md`](docs/guides/installation.md) |
| Modifier le code | Dossier [`adremedy/`](adremedy/) — conventions dans [`docs/guides/developpement.md`](docs/guides/developpement.md) |
| Voir les 187 fiches de remédiation | [`docs/annexes/fiches-remediation.md`](docs/annexes/fiches-remediation.md) |
| Savoir ce qui a changé d'une version à l'autre | [`CHANGELOG.md`](CHANGELOG.md) |

Chaque document existe en **PDF** (à lire) et en **Word** (à modifier). Les fichiers
Markdown d'origine sont rangés à part, dans `docs/sources/`.

## État d'avancement

| Jalon | Contenu | État |
|---|---|---|
| 1 | Lecture sécurisée de n'importe quel rapport XML PingCastle (`parser.py`) | ✅ Terminé |
| 2 | 187 fiches de remédiation en français + matrice de priorisation (`scoring.py`) | ✅ Terminé |
| 3 | 187 scripts PowerShell de remédiation, testés contre un faux AD (`generator.py`) | ✅ Terminé |
| 4 | Site web (glisser-déposer, plan, fiches, exports PDF/ZIP/JSON, comparaison) + API REST (Flask) | ✅ Terminé |
| 5 | Application Windows installable : fenêtre native, installateur, aucune commande | ✅ Terminé |
| 6 | Validation sur un vrai domaine et corrections (0.5.1), historique par domaine et explications des 187 failles (0.6.0), publication sur GitHub | ✅ Terminé |

Le détail de chaque étape est dans [`docs/comptes-rendus/`](docs/comptes-rendus/) (Word et PDF),
et le bilan complet du projet dans le **[rapport final](docs/rapport-final.pdf)** ([version Word](docs/rapport-final.docx)).

## Démarrage rapide

**Utilisateur** : double-cliquez sur `scripts\Reinstaller-ADRemedy.bat` (construction puis
installation, à refaire après chaque mise à jour du code). Équivalent manuel : construisez
l'application (`packaging\Construire-Application.ps1`), puis créez les raccourcis avec `scripts\Creer-Raccourcis.ps1` et ouvrez **ADRemedy** depuis
le Bureau ou le menu Démarrer. Sur un poste où le Contrôle intelligent des applications est
actif, l'installateur `ADRemedy-<version>-installation.exe` (non signé) est bloqué : les
raccourcis, eux, fonctionnent. Mode d'emploi :
[`docs/guides/guide-utilisateur.pdf`](docs/guides/guide-utilisateur.pdf).

**Depuis les sources** (développement, site web, API, construction de l'installateur) :

Guide complet pas à pas (PingCastle, outil, poste d'administration, dépannage) :
**[`docs/guides/installation.md`](docs/guides/installation.md)**.

```powershell
# 1. Installer l'outil (Python, environnement virtuel, bibliothèques, tests)
powershell -ExecutionPolicy Bypass -File .\scripts\Installer-ADRemedy.ps1

# 2. Vérifier le poste qui exécutera les scripts de remédiation (RSAT, droits, WinRM)
powershell -ExecutionPolicy Bypass -File .\scripts\Test-PrerequisAD.ps1

# 3. Démarrer le site web et l'API (http://127.0.0.1:8080)
powershell -ExecutionPolicy Bypass -File .\scripts\Demarrer-ADRemedy.ps1

# ... ou utiliser la ligne de commande
& "$env:USERPROFILE\venvs\adremedy\Scripts\Activate.ps1"
python -m adremedy.parser  samples\ad_hc_lab.adremedy.local.xml --details
python -m adremedy.scoring samples\ad_hc_lab.adremedy.local.xml
python -m adremedy.generator samples\ad_hc_lab.adremedy.local.xml --zip scripts.zip

# 4. Exécuter un script généré, sur le poste d'administration (simulation, puis application, puis retour arrière éventuel)
.\Remediate-A-LMHashAuthorized.ps1
.\Remediate-A-LMHashAuthorized.ps1 -Executer
.\Remediate-A-LMHashAuthorized.ps1 -Restaurer C:\Logs_Remediation_AD\A-LMHashAuthorized\<date>_sauvegarde.json -Executer
```

Développement (tests, Git, conventions) : [`docs/guides/developpement.md`](docs/guides/developpement.md).

## Arborescence

```
adremedy/              Code de l'application
  models.py            Modèle de données normalisé (rapport, scores, règles)
  catalog.py           Accès au catalogue des règles PingCastle
  parser.py            Jalon 1 : lecture sécurisée du XML + ligne de commande
  knowledge.py         Jalon 2 : chargement et validation des fiches et de leurs explications
  scoring.py           Jalon 2 : matrice de priorisation et plan sur 4 semaines
  generator.py         Jalon 3 : génération des scripts PowerShell (dossier ou ZIP)
  historique.py        Historique des rapports par domaine (stockage local, évolution)
  templates/powershell/
    script.ps1.j2      Squelette commun (aide, paramètres, simulation, restauration)
    _commun.ps1        Fonctions partagées : journal, sauvegarde, ACL, GPO, accès distant
    familles/*.ps1.j2  42 modèles de correction (comptes, groupes, ACL, GPO, PKI, DNS…)
  bureau.py            Jalon 5 : application Windows (fenêtre native + serveur local protégé)
  web/                 Jalon 4 : site Flask et API REST
    vues.py            Écrans : dépôt, synthèse, plan, fiche action, fiches, historique, comparaison, aide
    api.py             API REST /api/… (JSON, ZIP, PDF)
    stockage.py        Analyse en cours gardée en mémoire (par navigateur), avec expiration
    comparaison.py     Comparaison de deux rapports (failles corrigées, nouvelles, persistantes)
    securite.py        CSRF, en-têtes de sécurité, envoi de fichiers sans disque
    exports.py         Exports PDF, JSON et ZIP
    templates/, static/  Pages HTML (Jinja2), feuille de style et JavaScript (sans dépendance externe)
data/
  pingcastle_catalog.json   187 règles officielles extraites du code source PingCastle
  prerequis.yaml            Modules RSAT, droits et lieu d'exécution requis par chaque famille de script
  scripts.yaml              Paramètres de script de chacune des 187 règles
  remediation/*.yaml        187 fiches de remédiation en français (une par règle)
  explications.yaml         Explication détaillée de chaque faille (quoi, exploitation, conséquence)
samples/
  ad_hc_lab.adremedy.local.xml   Rapport FICTIF pour les tests et la démo
tests/                 Tests automatisés (pytest)
  powershell/          Faux Active Directory (MockAD.psm1) et banc d'essai des scripts
packaging/             Jalon 5 : construction de ADRemedy.exe (PyInstaller) et de l'installateur (Inno Setup)
scripts/               Scripts pour l'utilisateur (Reinstaller, Installer, Demarrer, Creer-Raccourcis, Test-PrerequisAD)
site-telechargement/   Page web de téléchargement de l'installateur
tools/                 Outils de maintenance (catalogue, rapport fictif, export des fiches, documents Word/PDF)
docs/
  rapport-final.pdf    Rapport final du projet (+ version Word)
  comptes-rendus/      Un compte rendu par jalon (PDF + Word)
  guides/              Guide d'utilisation (PDF + Word), guide d'installation, guide du développeur
  annexes/             Brief et wireframes de l'interface, les 187 fiches de remédiation
  sources/             Sources Markdown et figures des documents (pour les régénérer)
```

## Sécurité et confidentialité

Un rapport PingCastle est une **cartographie des faiblesses d'un domaine**.
L'outil tourne en local, hors ligne, et lit le XML avec `defusedxml` (protection contre
les attaques XXE). Depuis la version 0.6.0, chaque rapport analysé est conservé **en clair**
dans l'historique local de l'utilisateur (`%LOCALAPPDATA%\ADRemedy\historique`) pour suivre
l'évolution du domaine : l'outil est prévu pour le poste personnel de l'administrateur, protégé
par sa session Windows. L'historique d'un domaine s'efface depuis sa page. Ne versionnez
jamais de vrai rapport : le `.gitignore` les exclut par défaut.

## Licence et crédits

Les identifiants et textes de référence des règles proviennent du projet
[PingCastle](https://github.com/netwrix/pingcastle) (licence Non-Profit OSL).
Projet étudiant réalisé dans le cadre du cursus « Expert en cybersécurité ».
