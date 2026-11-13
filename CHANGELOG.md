# Journal des versions

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) ;
numérotation [SemVer](https://semver.org/lang/fr/) (MAJEUR.MINEUR.CORRECTIF).

## [0.6.0] — 2026-11-13

### Ajouté
- **Historique par domaine** : chaque rapport analysé est conservé sur le poste
  (`%LOCALAPPDATA%\ADRemedy\historique\<domaine>\`). Nouvel onglet « Historique » :
  courbe du score, scans successifs, failles corrigées et nouvelles, réouverture d'un ancien plan.
- **Évolution automatique** : au dépôt d'un nouveau rapport du même domaine, la synthèse
  affiche l'écart de score et les failles corrigées, nouvelles et persistantes.
- **« Comprendre la faille »** : pour les 187 règles, trois rubriques (ce que c'est, comment
  un attaquant l'exploite, ce qu'il obtient) dans l'application, l'export PDF et l'aide des
  scripts (`data/explications.yaml`).
- `scripts/Reinstaller-ADRemedy.bat` : reconstruction et réinstallation en un double-clic.

### Modifié
- Le rapport analysé n'est plus seulement gardé en mémoire : il est enregistré en clair dans
  l'historique local (choix assumé : outil hors ligne, poste personnel de l'administrateur).
- `Construire-Application.ps1` : l'autotest bloqué par le Contrôle intelligent des
  applications n'interrompt plus la construction.

## [0.5.1] — 2026-11-13

Corrections issues du premier test sur un vrai domaine (lab `adremedy.local`).

### Corrigé
- Les options de sécurité (`LmCompatibilityLevel`, signature LDAP/SMB, LM hash…) sont écrites
  dans `GptTmpl.inf`, là où PingCastle les lit, avec déclaration de l'extension Sécurité.
- A-AuditDC : ajout de la sous-catégorie « DPAPI Activity » ; un `audit.csv` existant est
  complété au lieu d'être conservé tel quel.
- Vérifications de groupes par SID (indépendantes de la langue de Windows).

### Ajouté
- Contrôle des droits avant toute modification (Admins du domaine / Administrateurs de
  l'entreprise, console élevée, session à rouvrir), avec un message explicite.
- Statut `[Conforme]` quand une correction est déjà en place ; retour arrière proposé
  uniquement si une modification a été appliquée.

## [0.5.0] — 2026-10-16

- Jalons 1 à 5 : lecture sécurisée des rapports, 187 fiches et priorisation, 187 scripts
  PowerShell testés sur un faux AD, site web et API REST, application Windows installable.
