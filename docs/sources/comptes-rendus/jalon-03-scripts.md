# Compte rendu — Jalon 3 : génération des scripts PowerShell de remédiation

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 16/10/2026
**Statut :** Terminé — 82 tests automatisés au vert (60 des jalons 1 et 2 + 22 nouveaux),
187 scripts générés, 0 avertissement PSScriptAnalyzer, 187 scripts exécutés sans erreur
contre un faux Active Directory

---

## 1. Objectif du jalon

Produire, pour **chacune des 187 règles PingCastle**, un script PowerShell qui corrige
(ou, quand ce n'est pas automatisable sans risque, diagnostique) la faiblesse signalée.
Exigences retenues :

- utilisable **en production** : rien n'est modifié sans demande explicite, tout est
  journalisé, et chaque modification peut être annulée quand c'est techniquement possible ;
- **sûr face au rapport** : un rapport PingCastle est un fichier fourni par l'utilisateur,
  il ne doit pas pouvoir injecter de commande dans les scripts ;
- compatible **Windows PowerShell 5.1** (présent sur tous les serveurs) et PowerShell 7 ;
- **autonome** : un script se copie sur un serveur et s'exécute sans installer ADRemedy.

## 2. Architecture du générateur

![Place du générateur dans ADRemedy : il assemble la fiche de la règle, ses paramètres (data/scripts.yaml) et le modèle de sa famille.](../figures/architecture.png)

Plutôt que 187 scripts écrits à la main (impossibles à maintenir), les règles sont
regroupées en **42 familles** de correction. Chaque famille a un modèle Jinja2 ;
chaque règle n'apporte que ses paramètres (filtre LDAP, drapeau à retirer, valeur de
registre, groupe à vider…) dans `data/scripts.yaml`.

| Type de famille | Exemples | Règles |
|---|---|---|
| Comptes, groupes, délégations, politique de mot de passe | `compte_uac`, `compte_attribut`, `groupe_membres`, `comptes_inactifs`, `delegation`, `krbtgt` | 44 |
| Permissions (ACL) et protection des OU | `acl`, `acl_proprietaire`, `acl_fichier`, `acl_gpo`, `ou_protection` | 16 |
| Stratégies de groupe | `gpo_parametre`, `gpo_droits`, `gpo_audit`, `gpo_preferences_mdp`, `pki_certificat_gpo`… | 46 |
| Contrôleurs de domaine et serveurs | `dc_registre`, `service_dc`, `dc_maintenance`, `serveur_registre` | 17 |
| PKI, DNS, forêt, approbations, RODC, SIDHistory, LAPS | `pki`, `dns_zone`, `dsheuristics`, `foret`, `trust`, `rodc`, `sidhistory`, `laps` | 38 |
| Diagnostics et inventaires | `info`, `os_obsolete` | 26 |

Choix techniques notables :

- **Délimiteurs Jinja2 propres** (`[% %]`, `[= =]`) : `{{ }}` et `[[ ]]` existent en PowerShell.
- **Bloc commun** (`_commun.ps1`, ~700 lignes) copié dans chaque script : journal, sauvegarde,
  restauration, lecture/écriture des ACL en SDDL, GPO (registre, GptTmpl.inf, liens),
  exécution distante WinRM.
- **Recherche systématique par `-LDAPFilter`** : syntaxe stable entre versions du module
  ActiveDirectory, contrairement à `-Filter`.

## 3. Ce que fait un script généré

| Étape | Comportement |
|---|---|
| En-tête | Aide en français (`Get-Help -Full`) : danger, gravité, impact, constat du rapport, objets signalés, étapes, précautions, vérification, prérequis |
| Contrôles | Version de PowerShell, modules RSAT requis, identification du domaine |
| Détection | Le script **réinterroge l'annuaire** : il corrige l'état réel, pas une photo du rapport |
| Simulation (défaut) | Affiche chaque action « [Simulé] » sans rien modifier |
| `-Executer` | Confirmation « OUI » pour les corrections assistées ou irréversibles (sauf `-Force`) |
| Chaque modification | Passe par `Invoke-ADRemedyAction` : sauvegarde de l'état d'origine, application, journal CSV |
| `-Restaurer <json>` | Rejoue la sauvegarde à l'envers : attributs, membres de groupes, ACL, GPO créées ou modifiées, fichiers SYSVOL, registre et services distants, zones DNS… |
| Fin | Synthèse (constats, simulées, appliquées, erreurs), code de sortie 0/1 |

Les corrections par GPO créent une **GPO dédiée** `ADRemedy - <règle>`, liée en mode
« appliqué » pour primer sur une GPO mal configurée ; elle peut d'abord être liée à une
OU de test (`-CibleLien`).

**Actions irréversibles** (12 règles, déclarées `irreversible: true`) : mot de passe krbtgt,
extension du schéma LAPS, corbeille AD, suppression d'une approbation, d'un compte
krbtgt de RODC orphelin ou d'une valeur SIDHistory, changement de mot de passe forcé.
Elles sont signalées dans l'en-tête, exigent une confirmation et sont tracées dans la
sauvegarde comme « irréversibles » (la restauration le signale au lieu d'échouer en silence).

**Procédures guidées** (42 règles en mode manuel) : le script établit le diagnostic
(constats + inventaire CSV), puis affiche la procédure. Exemples : systèmes obsolètes,
niveaux fonctionnels, sauvegarde AD, migration NTFRS, mises à jour des DC.

## 4. Sécurité du générateur : anti-injection

Les valeurs issues du rapport (noms de comptes, DN, lignes de détail, nom de domaine)
ne sont **jamais** insérées telles quelles dans le code :

| Filtre | Protection |
|---|---|
| `ps_str` | Chaîne entre apostrophes (aucune interprétation de `$`, `` ` ``, `$( )`) ; apostrophes droites **et typographiques** doublées (PowerShell traite `’` comme `'`) ; caractères de contrôle et retours à la ligne supprimés |
| `ps` | Conversion d'une valeur Python en littéral PowerShell (`$true`, `@()`, `@{}`) |
| `ps_comment` | Texte d'aide qui ne peut pas fermer le bloc `<# … #>` |

Test dédié : un rapport piégé (`'; Invoke-Evil; '`, apostrophes typographiques, `$( )`,
`#>`, retours à la ligne) génère des scripts dans lesquels la charge est présente
**uniquement à l'intérieur de chaînes ou de commentaires**.

## 5. Validation sans Active Directory : le faux AD

Aucun domaine de test n'étant disponible à ce stade, un **faux Active Directory**
complet a été écrit en PowerShell (`tests/powershell/MockAD.psm1`) : il remplace les
cmdlets des modules ActiveDirectory, GroupPolicy, DnsServer, LAPS, WebAdministration et
NetSecurity, et simule le domaine `lab.adremedy.local` avec ses faiblesses : comptes sans
pré-authentification, délégations dangereuses, ACL trop larges, GPO avec mot de passe
cpassword, certificat racine SHA-1/1024 bits réel, modèles de certificats ESC1/ESC2/ESC3,
zones DNS non sécurisées, approbations sans filtrage SID, RODC mal configuré, SIDHistory…
Il contient un interpréteur de filtres LDAP (y compris les règles de correspondance
binaires `1.2.840.113556.1.4.803`).

Le banc d'essai (`Invoke-TestScripts.ps1`) exécute chaque script trois fois :

| Phase | Vérification | Résultat sur les 187 scripts |
|---|---|---|
| Simulation | L'état du faux AD est strictement inchangé | 187 / 187 |
| Exécution (`-Executer`) | Aucune erreur ; l'état est modifié | 123 scripts appliquent 275 corrections, 0 erreur |
| Restauration (`-Restaurer`) | L'état redevient **identique** à l'origine | 112 / 112 réversibles ; les 11 autres sont les actions irréversibles déclarées |

Les 64 scripts sans correction appliquée sont les 42 procédures guidées (diagnostic) et
22 règles dont la situation n'est pas reproduite dans le faux AD (par exemple certificats
MD2/MD5 ou délégations par fichier déployé) : leur logique est couverte par l'analyse
statique et la simulation.

**Analyse statique :** PSScriptAnalyzer 1.23 (règles par défaut + compatibilité de syntaxe
Windows PowerShell 5.1) : **0 avertissement** sur les 187 scripts.

## 6. Tests automatisés (22 nouveaux)

| Groupe | Ce qui est vérifié |
|---|---|
| Couverture | 187 scripts, un par règle du catalogue ; chaque règle a ses paramètres et sa famille |
| Structure | BOM UTF-8 + CRLF ; aide, paramètres, initialisation et synthèse présents ; aucun reste de Jinja2 |
| Conventions | Modifications uniquement via `Invoke-ADRemedyAction` ; pas de `-Filter` hors `*` ; pas de conversion `[bool]$x` non parenthésée en argument (piège PowerShell) ; marquage irréversible cohérent |
| Sécurité | Échappement `ps_str` / `ps` / `ps_comment` ; rapport piégé sans injection |
| Utilitaires | Analyse des lignes de détail du rapport ; conversion SDDL → descripteur binaire |
| Assemblage | Archive ZIP (dossiers par semaine, LISEZMOI, plan.json) ; ligne de commande |
| PowerShell (si `pwsh` présent) | Syntaxe des 187 scripts ; PSScriptAnalyzer ; banc d'essai du faux AD (16 scripts, ou les 187 avec `ADREMEDY_TEST_COMPLET=1`) |

## 7. Difficultés rencontrées et solutions

| Problème | Solution |
|---|---|
| `[[ ]]` (délimiteur Jinja2 envisagé) existe en PowerShell (`$x[[int]0]`) | Délimiteurs `[= =]` / `[% %]` |
| Un tableau d'un élément renvoyé par une fonction est « déroulé » : une chaîne restaurée devenait sa première lettre | `return ,@(...)` et normalisation à la restauration |
| `[bool]$x` passé en argument de commande est lu comme une **chaîne** | Parenthèses `([bool]$x)` + test automatique |
| `GetNewClosure()` perd la portée `$script:` | Suppression ; portée dynamique |
| Les classes .NET de SID/ACL ne fonctionnent pas hors Windows (tests sous Linux) | Manipulation des descripteurs en SDDL texte ; conversion binaire écrite à la main |
| Impossible de créer un certificat SHA-1 avec OpenSSL récent | Certificat DER construit et signé (PKCS#1 v1.5) octet par octet |
| Masque réseau `0xFFFFFFFF` = `-1` en PowerShell (entier signé) | Littéral `[uint64]4294967295` |
| Ordre des clés d'une table de hachage variable : faux écarts au banc d'essai | Photographie d'état normalisée (clés triées) |

## 8. Limites et points d'attention

- **Le faux AD valide la logique, pas les cmdlets Microsoft.** Une campagne de tests sur
  un vrai domaine de laboratoire reste nécessaire avant la production (prévue après le
  projet : lab AD + rapport PingCastle réel).
- Le banc d'essai a été exécuté avec PowerShell 7 ; la compatibilité 5.1 des scripts est
  vérifiée par l'analyse de syntaxe, pas par une exécution réelle sous 5.1.
- Certaines corrections dépendent du contexte (OU cibles de LAPS, comptes à exclure,
  groupes à conserver) : les scripts proposent des valeurs par défaut prudentes et des
  paramètres (`-OUCibles`, `-Exclure`, `-Conserver`) à ajuster.
- Les règles de la famille `pki` sur l'inscription web agissent sur IIS du serveur de
  l'autorité de certification par WinRM : ce serveur doit être joignable.

## 9. Étape suivante — Jalon 4 (réalisé)

Site web et API REST en **Flask** : dépôt du rapport par glisser-déposer, affichage du
plan sur 4 semaines (selon `docs/conception/wireframes.md`), téléchargement de l'archive
ZIP des scripts, et `POST /api/analyse` (JSON du plan ou ZIP). Serveur Waitress sous
Windows, aucun rapport conservé sur le disque.
