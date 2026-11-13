# Compte rendu — Jalon 1 : module d'ingestion (parser)

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 14/10/2026
**Statut :** Terminé — 24 tests automatisés au vert
**Mise à jour :** 16/10/2026 (suites données aux constats, voir sections 6 et 8)

---

## 1. Objectif du jalon

Lire **n'importe quel** rapport d'audit PingCastle fourni par l'utilisateur, le
valider et le transformer en données Python exploitables par la suite du projet,
avec une commande pour afficher les failles et leurs points.

## 2. Démarche : partir de la source officielle

Plutôt que de deviner le format à partir d'un seul rapport, le format a été
étudié directement dans le **code source de PingCastle**
(github.com/netwrix/pingcastle) :

| Élément étudié | Fichier source | Ce qu'on en tire |
|---|---|---|
| Structure du rapport | `PingCastleCommon/Data/HealthcheckData.cs` | Noms exacts des balises XML |
| Catégories | `PingCastleCommon/Rules/RiskRuleCategory.cs` | 4 catégories : StaleObjects, PrivilegedAccounts, Trusts, Anomalies |
| Calcul du score | `PingCastleCommon/Rules/RuleSet.cs` | Somme des points par catégorie, plafonnée à 100 ; **score global = maximum** des 4 |
| Règles | `PingCastleCommon/Healthcheck/Rules/*.cs` + `RuleDescription.resx` | **187 règles** avec identifiant, points possibles, références ANSSI et MITRE ATT&CK |

Un outil (`tools/extract_pingcastle_catalog.py`) extrait automatiquement ces
187 règles dans `data/pingcastle_catalog.json`. Il suffit de le relancer quand
PingCastle publie une nouvelle version.

### Structure d'un rapport (extrait réel du format)

```xml
<HealthcheckData>
  <DomainFQDN>mondomaine.local</DomainFQDN>
  <GlobalScore>100</GlobalScore>
  <StaleObjectsScore>61</StaleObjectsScore>
  <PrivilegiedGroupScore>75</PrivilegiedGroupScore>   <!-- faute de frappe d'origine -->
  <RiskRules>
    <HealthcheckRiskRule>
      <Points>5</Points>
      <Category>PrivilegedAccounts</Category>
      <Model>AccountTakeOver</Model>
      <RiskId>P-Kerberoasting</RiskId>
      <Rationale>At least one member of an admin group is vulnerable...</Rationale>
      <Details>
        <string>User: svc_sql Groups: Domain Admins SPNs: MSSQLSvc/SQL01...</string>
      </Details>
    </HealthcheckRiskRule>
  </RiskRules>
</HealthcheckData>
```

## 3. Ce qui a été réalisé

```
 Fichier XML ──► Contrôles ──► defusedxml ──► Extraction ──► Enrichissement ──► AuditReport
 (utilisateur)   taille, vide,  (DTD/entités   domaine,       titre officiel     (modèle Python
                 HTML ?         interdites)    scores, règles depuis catalogue   normalisé)
                                                                │
                                                                └──► Contrôle de cohérence
                                                                     des scores → avertissements
```

| Fichier | Rôle |
|---|---|
| `adremedy/models.py` | Modèle de données : `AuditReport`, `DomainInfo`, `Scores`, `RiskRule`. Recalcul des scores selon la formule PingCastle (servira au score résiduel). |
| `adremedy/catalog.py` | Chargement du catalogue des 187 règles. |
| `adremedy/parser.py` | Lecture sécurisée + ligne de commande (`--details`, `--min-points`, `--json`). |
| `samples\ad_hc_lab.adremedy.local.xml` | Rapport **fictif** réaliste (25 règles typiques de PME) pour tests et démo. |
| `tools/generate_sample_report.py` | Génère ce rapport fictif à partir du catalogue officiel. |
| `tests/test_parser.py` | 24 tests automatisés. |

### Exemple d'exécution

```
PS> python -m adremedy.parser samples\ad_hc_lab.adremedy.local.xml
 Score global : 100/100   (0 = parfait, 100 = critique)
   - Objets obsolètes            61/100
   - Comptes à privilèges        75/100
   - Relations d'approbation      0/100
   - Anomalies                  100/100
--- Anomalies (11 règle(s)) ---
  [ 50 pts] A-Krbtgt        Mitigate golden ticket attack via a regular change of the kr...
            Constat : Last change of the Kerberos password: 1460 day(s) ago
  ...
```

## 4. Sécurité de l'outil (approche DevSecOps)

Le fichier déposé vient de l'utilisateur : il est traité comme **non fiable**.

| Menace | Contre-mesure | Test |
|---|---|---|
| XXE : lecture de fichiers du serveur via entité externe | `defusedxml`, DTD et entités interdites | `test_xxe_external_entity_is_refused` |
| « Billion laughs » : saturation mémoire par entités imbriquées | idem | `test_billion_laughs_is_refused` |
| Fichier énorme (déni de service) | Limite de 100 Mo vérifiée avant lecture | `test_oversized_file_is_refused` |
| Fuite de données sensibles | Aucune écriture disque par le parser ; `.gitignore` exclut les vrais rapports | — |

## 5. Robustesse : « n'importe quel rapport »

| Situation | Comportement | Test |
|---|---|---|
| Règle inconnue (PingCastle plus récent) | Conservée, signalée | `test_unknown_rule_is_kept_and_flagged` |
| Catégorie inconnue | Classée « Unknown », signalée | `test_unknown_category_becomes_unknown` |
| Valeur non numérique | Remplacée par 0, signalée | `test_non_numeric_points_do_not_crash` |
| Rapport exporté sans détails (`--level`) | Avertissement : scripts génériques | `test_report_without_details_is_flagged` |
| Scores incohérents (rapport modifié) | Avertissement | `test_score_mismatch_is_flagged` |
| Rapport HTML au lieu du XML | Message d'aide explicite | `test_invalid_files_give_clear_french_errors` |
| Dates .NET à 7 décimales | Converties correctement | `test_dotnet_dates_with_seven_decimals` |

## 6. Écarts constatés avec le dossier d'architecture initial

| Dossier initial | Réalité / correction |
|---|---|
| Entrée XML **ou JSON** | PingCastle n'exporte nativement que le XML (et le HTML). Seul le XML est pris en charge ; un export JSON *normalisé* est proposé en sortie (`--json`). |
| Identifiants d'exemple `A-InactiveAccount`, `P-NTLMv1` | Les vrais identifiants sont `S-Inactive` et `S-OldNtlm`. Préfixes : S = objets obsolètes, P = privilèges, T = approbations, A = anomalies. |
| Exemple de script : `-WhatIf:$PSCmdlet.ShouldProcess(...)` | **Logique inversée** : le script s'exécuterait en simulation et simulerait en exécution. **Corrigé au jalon 3** : les scripts simulent par défaut et n'appliquent qu'avec `-Executer`, chaque modification passant par `$PSCmdlet.ShouldProcess`. |
| Même script : log écrit avant l'action | Le log indiquait « désactivé » même en simulation. **Corrigé au jalon 3** : le journal distingue « Simulé », « Appliqué », « Ignoré » et « Erreur », écrit après l'action. |
| Même script : `LastLogonDate -lt` | Ignore les comptes jamais connectés et ne protège pas `krbtgt`/comptes de service. **Corrigé au jalon 3** : la famille `comptes_inactifs` traite aussi les comptes jamais connectés (en épargnant ceux créés récemment), ne touche pas aux comptes intégrés (Administrateur, Invité, krbtgt) et accepte `-Exclure`. |
| « Score résiduel visé » | Le score global étant le **maximum** des catégories, corriger une catégorie ne fait pas baisser le score si une autre reste haute. Le calcul résiduel devra en tenir compte (base posée : `recomputed_scores()`). **Pris en compte au jalon 2** (trajectoire du score). |

## 7. Constats utiles pour le jalon 2

- **187 règles** au total : 73 Anomalies, 56 Objets obsolètes, 46 Comptes à privilèges, 12 Approbations.
- **36 règles valent 0 point** (informatives) mais restent importantes en sécurité
  (ex. LLMNR non désactivé, signature SMB non exigée). Le plan ne doit pas les
  ignorer sous prétexte qu'elles ne pèsent pas dans le score.
- Les points d'une règle varient selon la gravité (ex. `A-Krbtgt` : 20 à 50 points
  selon l'ancienneté du mot de passe).

## 8. Limites connues

- Les rapports « Cloud » (Entra ID) et « Scanner » de PingCastle ne sont pas pris
  en charge (ils sont explicitement refusés avec un message clair).
- Les rapports de consolidation multi-domaines non plus (un rapport = un domaine).
- Pas encore de test sur un rapport réel : prévu sur le laboratoire AD monté après le
  projet (voir le rapport final).

## 9. Étape suivante — Jalon 2 (réalisé)

Construire la base de connaissances de remédiation (pour chaque règle : explication
vulgarisée en français, impact production, prérequis, vérifications, semaine) et la
matrice de priorisation qui répartit les règles déclenchées sur les 4 semaines.
