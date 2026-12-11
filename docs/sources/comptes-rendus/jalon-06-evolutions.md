# Compte rendu — Jalon 6 : validation sur un vrai domaine, historique et mise en ligne

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 11/12/2026
**Statut :** Terminé — versions 0.5.1 et 0.6.0 livrées ; 135 tests automatisés au vert (125 précédents + 10 nouveaux) ; projet publié sur GitHub avec son site de téléchargement

---

## 1. Objectif du jalon

Le rapport du jalon 5 laissait une limite principale : les scripts n'avaient été vérifiés que
contre un faux Active Directory. Ce jalon regroupe ce qui a suivi :

| Version | Contenu | Origine |
|---|---|---|
| 0.5.1 | Corrections issues du premier test sur un vrai domaine | Laboratoire du porteur du projet |
| 0.6.0 | Historique des rapports par domaine ; explication détaillée des 187 failles | Demandes du porteur du projet après le test |
| — | Publication du code, de l'installateur et d'un site de téléchargement | Rendre le projet consultable et installable |

## 2. Validation sur un vrai domaine (version 0.5.1)

Le porteur du projet a monté un laboratoire : un serveur Windows Server (`AD-TEST`) promu
contrôleur du domaine `adremedy.local`, installé **par défaut, sans durcissement**. Il a
lancé PingCastle, déposé le rapport dans ADRemedy, puis appliqué le plan avec les scripts
générés. Exigence posée à cette occasion : toute la remédiation doit passer par ces scripts,
sans commande manuelle à ajouter.

**Résultat :** le score PingCastle est passé d'environ **75/100** à **5/100**. Les 5 points
restants correspondent à l'absence d'un second contrôleur de domaine, ce qu'aucun script ne
peut corriger : c'est un chantier d'infrastructure, classé dans les « Projets structurants ».

Le test a révélé des écarts que le faux Active Directory ne pouvait pas montrer :

| Constat sur le vrai domaine | Cause | Correction (0.5.1) |
|---|---|---|
| Après exécution, PingCastle signalait encore les options de sécurité (`LmCompatibilityLevel`, signature LDAP et SMB, hachage LM…) | Valeurs écrites dans le registre de la GPO, alors que PingCastle lit le modèle de sécurité | Écriture dans `GptTmpl.inf` avec déclaration de l'extension « Sécurité » de la GPO |
| La règle A-AuditDC restait déclenchée | Sous-catégorie « DPAPI Activity » absente ; un `audit.csv` existant était conservé tel quel | Sous-catégorie ajoutée ; fichier existant complété |
| Contrôles d'appartenance aux groupes dépendants de la langue de Windows | Groupes identifiés par leur nom | Vérifications par SID, indépendantes de la langue |
| Échecs peu clairs quand la console n'était pas élevée ou le compte pas assez privilégié | Aucun contrôle préalable | Contrôle des droits avant toute modification, avec un message explicite |
| Une correction déjà en place était rejouée | Pas d'état « rien à faire » | Statut `[Conforme]` ; retour arrière proposé seulement si une modification a eu lieu |

## 3. Historique par domaine (version 0.6.0)

Chaque rapport analysé est enregistré sur le poste, classé par domaine, dans
`%LOCALAPPDATA%\ADRemedy\historique\<domaine>\`. Le même rapport déposé deux fois n'est
gardé qu'une fois ; le rapport de démonstration n'y entre pas. Le nouvel onglet
**Historique** affiche, pour chaque domaine :

- la courbe du score global, scan après scan ;
- pour chaque scan, l'écart avec le précédent, les failles corrigées et les nouvelles ;
- la réouverture du plan d'un ancien scan, et la comparaison avec le scan précédent ;
- l'effacement de tout l'historique du domaine.

![Évolution d'un domaine : score global scan après scan (scans fictifs créés à partir du rapport de démonstration).](../figures/ecran_historique.png)

Au dépôt d'un nouveau rapport d'un domaine déjà connu, la synthèse indique aussitôt l'écart
de score et les failles corrigées, nouvelles et persistantes.

**Choix de sécurité assumé.** Jusqu'au jalon 5, le rapport n'était jamais écrit sur le
disque. L'historique l'impose : le porteur du projet a choisi un **stockage local en
clair**, parce qu'ADRemedy fonctionne hors ligne sur son poste d'administration personnel,
protégé par sa session Windows. Les protections ajoutées :

| Risque | Mesure | Test |
|---|---|---|
| Nom de domaine piégé (`../../windows`) servant de nom de dossier | Clé de domaine nettoyée (`..`, `/` et `\` neutralisés) | `test_cle_domaine_sure` |
| Accès à un dossier quelconque par l'adresse `/historique/<clé>` | Clé inconnue refusée (404) | `test_historique_protections` |
| Effacement de l'historique déclenché par un site tiers | Jeton CSRF obligatoire | `test_historique_protections` |
| Doublons, rapport de démonstration mélangé aux vrais | Empreinte du fichier ; démonstration exclue | `test_enregistrement_sans_doublon`, `test_demo_hors_historique` |

La désinstallation supprime l'historique, et la documentation (guide d'utilisation, guide
d'installation, README) signale ce stockage.

## 4. « Comprendre la faille » (version 0.6.0)

Les fiches expliquaient le danger en une phrase. À la demande du porteur du projet, chacune
des 187 règles a maintenant une explication courte en trois rubriques, avec le nom des
attaques et des outils réels :

| Rubrique | Exemple (A-Krbtgt) |
|---|---|
| Ce que c'est | Le mot de passe du compte krbtgt, qui signe tous les tickets Kerberos, n'a pas changé depuis longtemps |
| Comment un attaquant l'exploite | Après avoir volé ce secret une fois (DCSync), il fabrique des « Golden Tickets » avec Mimikatz |
| Ce qu'il obtient | Il reste administrateur du domaine tant que le mot de passe n'est pas changé deux fois |

Les explications sont rangées dans `data/explications.yaml`. Elles apparaissent dans la fiche
de l'application, dans l'export PDF, dans l'aide des scripts générés (`Get-Help`) et dans
l'annexe des 187 fiches. Un test refuse toute fiche sans explication complète.

## 5. Application bloquée par Windows

Sur le poste du porteur du projet, le **Contrôle intelligent des applications** de
Windows 11 bloque `ADRemedy.exe` installé : l'exécutable n'est pas signé et n'a pas de
réputation. Cette protection ne propose aucune option pour passer outre, et la désactiver
n'est réversible qu'en réinstallant Windows.

| Solution | Statut |
|---|---|
| Raccourcis qui lancent l'application avec l'interpréteur Python signé (`scripts\Creer-Raccourcis.ps1`) | Livrée : double-clic, même fenêtre, modifications du code prises en compte sans reconstruire |
| `scripts\Reinstaller-ADRemedy.bat` : reconstruction et réinstallation en un double-clic | Livrée |
| Construction : l'autotest bloqué par cette protection n'interrompt plus `Construire-Application.ps1` | Livrée |
| Signature de l'exécutable et de l'installateur par un certificat de signature de code | Non réalisée (certificat payant) ; seule solution pour un poste tiers |

## 6. Publication

| Élément | Emplacement |
|---|---|
| Code source, documentation, tests | Dépôt public GitHub `Antohntr/Web-B3` |
| Installateur `ADRemedy-0.6.0-installation.exe` | Release GitHub `v0.6.0` |
| Site de téléchargement | https://antohntr.github.io/Web-B3/ (GitHub Pages) |

Avant la publication, le contenu a été vérifié : aucun vrai rapport (seul le rapport fictif
de démonstration est inclus), aucun mot de passe, aucune clé ; les dossiers générés (`dist`,
caches) sont exclus par le `.gitignore`.

Le site de téléchargement est un site statique, autonome (logo, capture d'écran et guide
d'utilisation dans `site-telechargement/assets/`). Il est republié automatiquement par
GitHub Actions (`.github/workflows/site.yml`) à chaque modification. Le script
`Publier-ADRemedy.bat` enchaîne l'envoi du code, la Release et la publication du site.

Deux problèmes rencontrés et corrigés lors de la mise en ligne :

| Problème | Correction |
|---|---|
| Échec de la publication : « No artifacts named github-pages » | Deux publications simultanées s'annulaient ; outils GitHub Pages mis à jour (`upload-pages-artifact@v4`) et publications successives sans annulation |
| Un favori du site s'ouvrait au milieu de la page | Les liens du menu ajoutaient `#section` à l'adresse ; ils font désormais défiler la page sans changer l'adresse |

## 7. Documentation mise à jour

- **Guide d'utilisation** : version 0.6.0, historique, « Comprendre la faille »,
  confidentialité, dépannage du Contrôle intelligent des applications, captures d'écran
  refaites sur la version 0.6.0 (10 pages, Word et PDF).
- **Rapport final**, **README**, **guide d'installation**, **guide du développeur** et
  **annexe des 187 fiches** (avec les explications) mis à jour ; `CHANGELOG.md` créé.
- **Dossier `docs/`** réorganisé : documents à lire (PDF et Word) d'un côté, sources
  Markdown et figures dans `docs/sources/`, annexes dans `docs/annexes/`.

## 8. Vérifications réalisées

| Vérification | Résultat |
|---|---|
| Tests automatisés | 135 tests : 132 réussis, 3 ignorés sans PowerShell 7 (10 nouveaux : historique 6, explications 2, prérequis 2) |
| Test sur un vrai domaine (`adremedy.local`) | Score PingCastle d'environ 75 à 5/100 avec les scripts générés |
| Téléchargement de l'installateur depuis la Release | Fichier complet (20 Mo) |
| Publication du site | Réussie (GitHub Actions) ; favori ouvert en haut de page |

## 9. Limites et suite

- Le domaine de test était **installé par défaut** : il ne contient ni approbations, ni
  autorité de certification, ni contrôleur en lecture seule. Les scripts de ces familles
  restent validés seulement contre le faux Active Directory.
- **Second contrôleur de domaine** : à ajouter au laboratoire pour atteindre 0/100 et tester
  les règles de réplication.
- **Signature de code** : nécessaire pour que l'application s'installe sans blocage sur un
  poste où le Contrôle intelligent des applications est actif.
- **Rapport initial non conservé** : le score de départ (environ 75) est une valeur relevée
  et non un rapport archivé. L'historique de la version 0.6.0 garde désormais chaque scan.
