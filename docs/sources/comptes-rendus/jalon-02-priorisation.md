# Compte rendu — Jalon 2 : base de connaissances et moteur de priorisation

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 14/10/2026
**Mise à jour :** 16/10/2026 (mode simulation des scripts, section 8)
**Statut :** Terminé — 52 tests automatisés au vert (24 du jalon 1 + 28 nouveaux)

---

## 1. Objectif du jalon

Transformer la liste brute des règles PingCastle déclenchées en **plan d'action
chronologique** : quoi corriger, dans quel ordre, pourquoi, et avec quel risque
pour la production. Exigence fixée : **couvrir les 187 règles** de PingCastle.

## 2. La base de connaissances : 187 fiches en français

Chaque règle dispose d'une fiche dans `data/remediation/` (un fichier YAML par
catégorie). Le format YAML a été choisi parce qu'il se lit et se corrige sans
connaître Python : un administrateur peut ajuster une fiche lui-même.

| Champ | Rôle | Exemple (A-PwdGPO) |
|---|---|---|
| `titre` | Intitulé clair en français | Mot de passe présent dans une GPO |
| `danger` | Pourquoi c'est dangereux, vulgarisé | Les mots de passe des préférences GPO sont chiffrés avec une clé publiée par Microsoft… |
| `gravite` | Gain de sécurité : critique / haute / moyenne / faible | critique |
| `impact` | Risque de casse en production : faible / modéré / élevé | faible |
| `effort` | Charge de travail : faible / moyen / élevé | faible |
| `mode` | auto (corrigé par script) / assisté (script + confirmation renforcée) / manuel (diagnostic + procédure) | assiste |
| `famille` | Modèle de script PowerShell utilisé au jalon 3 | gpo_preferences_mdp |
| `actions` | Étapes de remédiation | Supprimer l'élément de préférence… |
| `precautions` | Points de vigilance (optionnel) | — |
| `verification` | Comment prouver que c'est corrigé | Aucun attribut cpassword dans SYSVOL |
| `projet` | Chantier qui dépasse 4 semaines (optionnel) | — |
| `depend_de` | Règles à traiter avant (optionnel) | — |

Les fiches ont été rédigées à partir des solutions officielles de PingCastle
(extraites au jalon 1), reformulées et complétées par l'expérience terrain :
impact production, précautions, commande de vérification.

**Répartition des 187 fiches :**

| Gravité | Fiches | Impact production | Fiches | Mode | Fiches |
|---|---|---|---|---|---|
| Critique | 29 | Faible | 111 | Automatique | 53 |
| Haute | 64 | Modéré | 52 | Assisté | 92 |
| Moyenne | 54 | Élevé | 24 | Procédure guidée | 42 |
| Faible | 40 | | | | |

19 fiches sont marquées « projet structurant » (migration de systèmes obsolètes,
montée de niveau fonctionnel, migration NTFRS, ajout d'un second DC…).

**Contrôle qualité automatique :** au chargement, chaque fiche est validée (champs
obligatoires, valeurs autorisées, dépendances existantes). Un test vérifie que les
187 règles du catalogue officiel ont une fiche, ni plus ni moins. Une erreur de
frappe dans un fichier YAML fait donc échouer les tests immédiatement.

Le document `docs/reference/fiches-remediation.md` (généré automatiquement) présente les
187 fiches sous forme lisible, en annexe du rapport.

## 3. La matrice de priorisation

Le cœur du moteur arbitre entre le **gain de sécurité** (gravité) et le **risque
de casse** (impact production) :

| Gravité \ Impact | Faible | Modéré | Élevé |
|---|---|---|---|
| **Critique** | Semaine 1 | Semaine 1 | Semaine 2 |
| **Haute** | Semaine 1 | Semaine 2 | Semaine 3 |
| **Moyenne** | Semaine 2 | Semaine 2 | Semaine 3 |
| **Faible** | Semaine 4 | Semaine 4 | Semaine 4 |

\+ une voie **« Projets structurants »** pour ce qui ne tient pas en 4 semaines.

**Justification des choix :**
- Une faille **critique** à impact modéré passe en semaine 1 : le risque de rester
  vulnérable (ex. MS17-010, filtrage SID désactivé) dépasse celui d'une correction
  testée d'abord en simulation.
- Une faille **critique** à impact élevé passe en semaine 2 et non en semaine 3 :
  urgente, elle exige quand même une semaine d'audit préalable.
- Les failles de gravité **faible** vont en semaine 4 quel que soit leur impact :
  elles ne justifient pas de prendre un risque avant le reste.

### Règles complémentaires

| Règle | Pourquoi | Exemple |
|---|---|---|
| **Les points relèvent la gravité** (≥ 50 pts → critique, ≥ 25 → haute, ≥ 10 → moyenne), jamais ne l'abaissent | PingCastle module ses points selon l'ampleur : 30 % de comptes inactifs n'est pas 2 % | `S-C-Inactive` passe de la semaine 2 à la semaine 1 au-delà de 25 points |
| **Les dépendances sont respectées** | Certaines corrections n'ont de sens qu'après d'autres | Exiger la signature SMB après l'avoir activée ; `A-NullSession` reportée tant que ses causes ne sont pas traitées |
| **Les règles à 0 point sont planifiées** | Informatives pour le score, elles restent des failles réelles | `A-NoGPOLLMNR` (attaque Responder) en semaine 1 |
| **Règle inconnue → fiche générique prudente** | Rapport issu d'une version plus récente de PingCastle | Impact « modéré » par défaut et procédure guidée : on vérifie avant d'agir |

Chaque action du plan porte une **justification** lisible, par exemple :
« Gravité haute × impact production faible → semaine 1. Reportée en semaine 2 car
elle dépend de A-AnonymousAuthorizedGPO. »

## 4. Trajectoire du score

Le moteur calcule le score PingCastle attendu après chaque semaine, avec la même
formule que PingCastle (somme des points par catégorie, plafonnée à 100 ; score
global = maximum des catégories).

Résultat sur le rapport fictif (`python -m adremedy.scoring samples\...`) :

| Étape | Score global | Obsolètes | Privilèges | Approbations | Anomalies |
|---|---|---|---|---|---|
| Situation initiale | **100** | 61 | 75 | 0 | 100 |
| Après la semaine 1 (13 actions) | **45** | 41 | 45 | 0 | 15 |
| Après la semaine 2 (7 actions) | **21** | 21 | 10 | 0 | 5 |
| Après la semaine 3 (3 actions) | **6** | 6 | 0 | 0 | 0 |
| Après la semaine 4 (2 actions) | **0** | 0 | 0 | 0 | 0 |

Ce tableau montre bien l'intérêt de la priorisation : 13 actions à faible risque
divisent déjà le score par deux.

Les projets structurants ne sont pas comptés comme corrigés : le score final
indique honnêtement ce qui restera tant qu'ils ne sont pas menés. Si le rapport
est incohérent, le score projeté ne dépasse jamais le score de départ.

**Cas extrême testé** — les 187 règles déclenchées simultanément : 60 actions en
semaine 1, 62 en semaine 2, 7 en semaine 3, 39 en semaine 4 et 19 projets.

## 5. Tests

| Fichier | Tests | Ce qui est vérifié |
|---|---|---|
| `test_knowledge.py` | 8 | 187 fiches ↔ 187 règles, valeurs autorisées, dépendances valides, titres en français, rejet des fiches invalides |
| `test_scoring.py` | 20 | Matrice complète, semaine attendue pour 6 cas types, relèvement par les points, dépendances (report et ordre), voie projet, règle inconnue, 187 règles en même temps, trajectoire décroissante et bornée, export JSON |

## 6. Recherche d'un rapport réel

Aucun rapport PingCastle réel n'est publié en ligne, ce qui est logique : c'est
une cartographie des faiblesses d'une entreprise. La structure lue par le parser
a été recoupée avec un second outil open source qui exploite ces XML
(PingCastle-Notify, LuccaSA) : mêmes balises (`HealthcheckRiskRule`, `RiskId`,
`Points`, `Category`, `Rationale`). La validation sur un vrai rapport se fera sur
le lab AD prévu en fin de projet.

## 7. Limites et points d'attention

- **Contenu des fiches :** rédigé avec soin à partir des sources officielles, mais
  il gagnera à être relu par un administrateur AD expérimenté. Les gravités et
  impacts sont des choix argumentés, pas des vérités absolues.
- **Seuils de points** (50 / 25 / 10) : choisis pour correspondre aux paliers de
  PingCastle ; ils sont paramétrables dans `scoring.py` (`SEUILS_POINTS`).
- **Charge par semaine :** pour un domaine très dégradé, la semaine 1 peut contenir
  beaucoup d'actions. L'outil fixe un ordre de priorité, pas une durée.
- **Trajectoire :** elle suppose que toutes les actions de la semaine sont menées
  à bien ; c'est un objectif, pas une garantie.

## 8. Étape suivante — Jalon 3 (réalisé)

Génération d'un **script PowerShell pour chacune des 187 règles**, à partir des
42 familles de correctifs utilisées par les fiches (`gpo_parametre`, `compte_uac`,
`acl`, `pki`…), chaque famille devenant un modèle Jinja2 sécurisé :

- simulation par défaut, application seulement avec `-Executer` ;
- journal CSV horodaté ;
- sauvegarde de l'état d'origine et retour arrière avec `-Restaurer` ;
- objets AD cités dans le rapport injectés automatiquement (et échappés).

Le détail figure dans le compte rendu du jalon 3.
