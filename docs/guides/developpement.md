# Guide du développeur

Ce document s'adresse à ceux qui **modifient** le projet. Pour simplement l'installer
et l'utiliser, voir [`installation.md`](installation.md).

## 1. Environnement de développement

Suivre d'abord la section 3 de [`installation.md`](installation.md) **sans** l'option
`-SansTests` : les outils de test (pytest) sont alors installés.

Toujours travailler dans un **PowerShell normal** (pas administrateur). Sinon, les dossiers
créés par les tests deviennent inaccessibles depuis une session normale.

```powershell
& "$env:USERPROFILE\venvs\adremedy\Scripts\Activate.ps1"
cd "$env:USERPROFILE\OneDrive\Documents\DEV WEB\adremedy"
python -m pytest
```

## 2. Git

```powershell
winget install -e --id Git.Git                       # si git n'est pas installé
git config --global user.name "Prénom Nom"
git config --global user.email "vous@exemple.fr"
git init
git add .
git commit -m "Description du changement"
```

Le `.gitignore` exclut les environnements virtuels, les caches et **les vrais rapports
PingCastle** (`ad_hc_*.xml`) : ces fichiers sensibles ne doivent jamais être versionnés.
Le `.gitattributes` impose les fins de ligne CRLF aux scripts PowerShell.

## 3. Éditeur conseillé : Visual Studio Code

```powershell
winget install -e --id Microsoft.VisualStudioCode
```

Extensions : **Python** (Microsoft) et **PowerShell** (Microsoft).
Pour utiliser le bon interpréteur : `Ctrl+Maj+P` → *Python: Select Interpreter* →
`...\venvs\adremedy\Scripts\python.exe`.

## 4. Conventions du projet

| Sujet | Règle | Pourquoi |
|---|---|---|
| Encodage des `.py`, `.md`, `.yaml` | UTF-8 | Accents français |
| Encodage des `.ps1` | **UTF-8 avec BOM**, fins de ligne CRLF | Windows PowerShell 5.1 lit un fichier sans BOM en ANSI et corrompt les accents (vérifié par les tests) |
| Lecture de fichiers en Python | Toujours `encoding="utf-8"` | Sous Windows, l'encodage par défaut est cp1252 |
| Lecture du XML | `defusedxml` uniquement | Le rapport vient de l'utilisateur : protection XXE |
| Lecture du YAML | `yaml.safe_load` uniquement | N'exécute aucun code contenu dans le fichier |
| Compatibilité Python | 3.10 minimum | Version disponible sur la plupart des postes |
| Compatibilité PowerShell | Windows PowerShell 5.1 **et** PowerShell 7 | 5.1 est installé par défaut sur tous les serveurs Windows |

## 5. Outils de maintenance (`tools\`) et scripts d'installation (`scripts\`)

| Outil | Rôle |
|---|---|
| `tools\extract_pingcastle_catalog.py` | Régénère `data\pingcastle_catalog.json` depuis le code source de PingCastle (nouvelle version de PingCastle) |
| `tools\generate_sample_report.py` | Régénère le rapport fictif `samples\ad_hc_lab.adremedy.local.xml` |
| `tools\export_fiches_markdown.py` | Régénère `docs\reference\fiches-remediation.md` après modification des fiches YAML |
| `tools\documents\generer_documents.py` | Régénère les comptes rendus et le rapport final en Word et PDF (charte ADRemedy) à partir de leur source Markdown ; nécessite Node.js (`docx`, `marked`) et LibreOffice |
| `scripts\Installer-ADRemedy.ps1` | Installation de l'outil pour un utilisateur |
| `scripts\Test-PrerequisAD.ps1` | Vérification du poste d'administration |

Exemple, après avoir modifié une fiche dans `data\remediation\` :
```powershell
python -m pytest                          # la fiche est validée automatiquement
python tools\export_fiches_markdown.py    # met à jour la documentation
```

## 6. Ajouter une règle PingCastle (nouvelle version)

1. Régénérer le catalogue avec `extract_pingcastle_catalog.py`.
2. Lancer `python -m pytest` : le test `test_every_pingcastle_rule_has_a_remediation_sheet`
   liste les règles sans fiche.
3. Ajouter la fiche dans le fichier YAML de la bonne catégorie, et son explication (`quoi`,
   `exploitation`, `consequence`) dans `data\explications.yaml` : le test
   `test_explications_completes` refuse une fiche sans explication.
4. Si elle utilise une nouvelle famille de script, la décrire dans `data\prerequis.yaml`.
   Le test `test_every_family_has_prerequisites` le vérifie.

## 7. Générateur de scripts PowerShell (jalon 3)

### 7.1 Organisation

| Élément | Rôle |
|---|---|
| `adremedy\generator.py` | Assemble un script par règle : fiche + paramètres + objets signalés par le rapport |
| `adremedy\templates\powershell\script.ps1.j2` | Squelette commun : aide, paramètres (`-Executer`, `-Restaurer`…), initialisation, confirmation |
| `adremedy\templates\powershell\_commun.ps1` | Fonctions partagées, copiées dans chaque script (scripts autonomes) |
| `adremedy\templates\powershell\familles\<famille>.ps1.j2` | Logique de correction d'une famille ; hérite du squelette (`[% extends %]`) |
| `data\scripts.yaml` | Description de chaque famille + paramètres de chaque règle (filtre LDAP, drapeau, valeur de registre…) |

Les modèles Jinja2 utilisent des délimiteurs propres au projet, car `{{ }}` et `[[ ]]`
existent en PowerShell : `[% … %]` (instructions), `[= … =]` (valeurs), `[# … #]` (commentaires).

### 7.2 Règles de sécurité du générateur

Toute donnée du rapport (noms, DN, lignes de détail) est **non fiable** : elle passe
obligatoirement par un filtre d'échappement.

| Filtre | Produit | Exemple |
|---|---|---|
| `ps_str` | Chaîne PowerShell entre apostrophes (apostrophes, y compris typographiques, doublées) | `[= nom \| ps_str =]` |
| `ps` | Littéral PowerShell (`$true`, nombre, `@()`, `@{}`) | `[= cfg.valeurs \| ps =]` |
| `ps_comment` / `ps_comment_bloc` | Texte d'aide qui ne peut pas fermer le bloc `<# … #>` | `[= constat \| ps_comment_bloc(4) =]` |

Le test `test_rapport_piege_n_injecte_aucune_commande` génère des scripts à partir d'un
rapport piégé (apostrophes, `$( )`, `#>`…) et vérifie qu'aucune charge n'apparaît dans le
code exécutable.

Conventions des scripts générés : toute modification passe par `Invoke-ADRemedyAction`
(simulation, confirmation, sauvegarde, journal) ; recherches AD par `-LDAPFilter` ;
manipulation des ACL en SDDL ; pas de `GetNewClosure()` (perte de la portée `$script:`).

### 7.3 Ajouter ou modifier une règle

1. Choisir la famille dans la fiche (`data\remediation\*.yaml`, champ `famille`).
2. Ajouter les paramètres de la règle dans `data\scripts.yaml` (section `regles:`).
   `irreversible: true` si une action ne peut pas être annulée.
3. Si besoin, un nouveau modèle `familles\<famille>.ps1.j2` + sa description dans
   `scripts.yaml` (section `familles:`) et ses prérequis dans `data\prerequis.yaml`.
4. `python -m pytest` vérifie que les 187 règles se génèrent et respectent les conventions.

### 7.4 Tester les scripts sans Active Directory

`tests\powershell\MockAD.psm1` simule un domaine complet (`lab.adremedy.local`) : comptes,
groupes, ACL, GPO et fichiers SYSVOL, DNS, approbations, PKI, RODC, registre et services
des DC, IIS. `tests\powershell\Invoke-TestScripts.ps1` exécute chaque script trois fois :

1. **simulation** : l'état du faux AD ne doit pas changer ;
2. **exécution** (`-Executer`) : les corrections sont appliquées ;
3. **restauration** (`-Restaurer`) : l'état doit redevenir identique à l'origine
   (sauf actions déclarées irréversibles).

En cas d'écart, les deux états sont écrits dans le dossier de travail
(`*_etat_avant.json`, `*_etat_apres.json`) pour comparaison.

Ces tests demandent PowerShell 7 (`winget install -e --id Microsoft.PowerShell`) ;
ils sont ignorés automatiquement s'il est absent.

```powershell
python -m pytest tests\test_generator.py                     # 16 scripts représentatifs
$env:ADREMEDY_TEST_COMPLET = "1"; python -m pytest tests\test_generator.py -k faux   # les 187 (≈ 2 min)
Install-Module PSScriptAnalyzer -Scope CurrentUser             # active aussi l'analyse statique
```

Pour essayer Windows PowerShell 5.1 à la place : `$env:ADREMEDY_PWSH = "powershell.exe"`.

Lancer le banc d'essai à la main :
```powershell
python -m adremedy.generator --toutes-les-regles --sortie $env:TEMP\bib
pwsh -File tests\powershell\Invoke-TestScripts.ps1 -DossierScripts $env:TEMP\bib `
     -DossierTravail $env:TEMP\banc -Resultat $env:TEMP\banc\resultat.json -VerifierRestauration -Regles A-Krbtgt
```

> Le faux AD vérifie la **logique** des scripts (ce qu'ils lisent, modifient et
> restaurent), pas le comportement exact des cmdlets Microsoft : une validation finale
> sur un vrai domaine de test reste indispensable avant la production.

## 8. Site web et API (jalon 4)

### 8.1 Organisation

| Fichier | Rôle |
|---|---|
| `adremedy\web\__init__.py` | `create_app()` : configuration, en-têtes de sécurité, pages d'erreur |
| `adremedy\web\vues.py` | Écrans du site (blueprint `site`) |
| `adremedy\web\api.py` | API REST (blueprint `api`, préfixe `/api`) |
| `adremedy\web\stockage.py` | Analyses en mémoire : identifiant aléatoire en session, expiration, nombre limité |
| `adremedy\historique.py` | Historique des rapports par domaine (0.6.0) : un dossier par domaine, rapports XML et `index.json`, sans doublon |
| `adremedy\web\securite.py` | Jeton CSRF, en-têtes, réception des fichiers en mémoire, noms de fichiers sûrs |
| `adremedy\web\exports.py` | Rapport PDF (ReportLab), plan JSON, archives ZIP |
| `adremedy\web\comparaison.py` | Comparaison de deux rapports |
| `adremedy\web\templates\*.html` | Gabarits Jinja2 (échappement automatique) |
| `adremedy\web\static\` | `app.css`, `app.js` (JavaScript facultatif : le site fonctionne sans) |

Le site ne modifie pas le moteur : il appelle `parse_bytes()`, `build_plan()` et le générateur.

### 8.2 Lancer en développement

```powershell
$env:FLASK_APP = "adremedy.web"
flask run --debug            # rechargement automatique, http://127.0.0.1:5000
```
Ne jamais utiliser `--debug` sur un poste accessible du réseau (console de débogage interactive).

### 8.3 Règles de sécurité à respecter

- **Aucun style ni script en ligne** dans les gabarits (`style="…"`, `<script>…</script>`, `onclick=`) :
  la politique CSP les bloque. Graphiques en SVG avec attributs (`width`, `height`), interactions dans `app.js`.
  Le test `test_gabarits_compatibles_csp` le vérifie, ainsi que l'absence du filtre `|safe`.
- Tout formulaire `POST` du site contient `<input type="hidden" name="csrf" value="{{ csrf_token() }}">`
  et sa vue appelle `verifier_csrf()`. L'API, sans cookie, n'en a pas besoin.
- L'envoi ne doit jamais passer par un fichier temporaire : la classe `RequeteSansDisque` garde les
  envois en mémoire (test `test_rapport_jamais_ecrit_sur_disque`). Le seul endroit où un rapport est
  écrit est l'historique (`adremedy\historique.py`, 0.6.0), dans le profil de l'utilisateur.
- Les noms de domaine servent de noms de dossier : ils passent toujours par `cle_domaine()`, qui
  neutralise `..`, `/` et `\` (test `test_cle_domaine_sure`). Les routes `/historique/<cle>`
  refusent toute clé inconnue (404) et l'effacement exige le jeton CSRF (`test_historique_protections`).
- Le nom du fichier envoyé ne sert qu'à l'affichage, après `nom_affichable()`.

### 8.4 Tests

`tests\test_web.py` (32 tests) couvre le parcours complet, les exports, l'API, et les attaques :
CSRF, XXE, fichier HTML ou trop gros, injection HTML dans le rapport, accès à l'analyse d'un autre
navigateur, expiration et éviction des analyses, en-têtes de sécurité.

## 9. Application Windows (jalon 5)

### 9.1 Principe

`adremedy\bureau.py` démarre le site (`create_app`) avec Waitress sur `127.0.0.1` et un port
libre tiré par le système, puis l'affiche dans une fenêtre native **pywebview** (moteur
Microsoft Edge WebView2). Un jeton aléatoire est tiré à chaque lancement : la fenêtre ouvre
`/demarrage?jeton=…`, qui le place dans un cookie `HttpOnly` ; toute requête sans ce cookie
reçoit une erreur 403 (configuration `JETON_APPLICATION`). Ainsi, ni un autre programme du
poste ni une page web ouverte dans le navigateur ne peut utiliser le serveur de l'application.

| Comportement | Réalisation |
|---|---|
| Une seule instance | Mutex Windows nommé `Local\ADRemedy-application` |
| Téléchargements (PDF, ZIP, .ps1) | `ALLOW_DOWNLOADS` de pywebview : dossier Téléchargements |
| Liens externes | `target="_blank"` dans les gabarits : ouverts dans le navigateur par défaut |
| Suivi « fait » conservé | Profil WebView2 persistant dans `%LOCALAPPDATA%\ADRemedy\WebView2` |
| WebView2 absent | Repli : ouverture dans le navigateur + message d'explication |
| Journal technique | `%LOCALAPPDATA%\ADRemedy\adremedy.log` (jamais le contenu d'un rapport) |
| Vérification de l'exe | `ADRemedy.exe --autotest` : code 0 et rapport `%LOCALAPPDATA%\ADRemedy\autotest.txt` |

### 9.2 Lancer sans empaquetage

```powershell
pip install -r packaging\requirements-application.txt
python -m adremedy.bureau              # fenêtre
python -m adremedy.bureau --autotest   # contrôle sans fenêtre
```

### 9.3 Empaquetage

| Fichier | Rôle |
|---|---|
| `packaging\adremedy.spec` | Recette PyInstaller : mode dossier, fenêtré, sans UPX, données (fiches, modèles, gabarits), icône, informations de version |
| `packaging\lanceur.py` | Point d'entrée de l'exécutable |
| `packaging\adremedy.ico` | Icône (16 à 256 px) |
| `packaging\ADRemedy.iss` | Installateur Inno Setup : par utilisateur, raccourcis, détection de WebView2, désinstallation |
| `packaging\Construire-Application.ps1` | Enchaîne tout : environnement, tests, PyInstaller, autotest, Inno Setup |

Le mode « dossier » de PyInstaller est préféré au fichier unique : démarrage plus rapide et
moins de faux positifs des antivirus. Pour supprimer l'avertissement SmartScreen, il faudrait
signer `ADRemedy.exe` et l'installateur avec un certificat de signature de code
(`signtool sign`), ce qui n'est pas fait dans ce projet étudiant.

`tests\test_bureau.py` vérifie le jeton d'accès, le mode application, le repli navigateur,
l'autotest et la cohérence des fichiers d'empaquetage.

## 10. Versions et publication

Chaque version est décrite dans `CHANGELOG.md` (numérotation MAJEUR.MINEUR.CORRECTIF) et le
numéro se change dans `adremedy\__init__.py`. Pour publier une version :

1. Construire l'installateur : `packaging\Construire-Application.ps1`.
2. Mettre à jour le numéro de version dans `site-telechargement\index.html` (liens, version, taille).
3. Lancer `Publier-ADRemedy.bat` (dossier parent du projet, après y avoir changé `$Version`) :
   envoi du code sur GitHub, Release `vX.Y.Z` avec l'installateur, publication du site.

Le site de téléchargement (`site-telechargement\`) est publié sur GitHub Pages par
`.github\workflows\site.yml` à chaque envoi qui le modifie :
https://antohntr.github.io/Web-B3/
