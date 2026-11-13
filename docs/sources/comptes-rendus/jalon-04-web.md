# Compte rendu — Jalon 4 : site web et API REST

**Projet :** ADRemedy — Générateur de plan de remédiation Active Directory
**Date :** 16/10/2026
**Mise à jour :** 16/10/2026 (correctif du script de démarrage, section 6)
**Statut :** Terminé — 116 tests automatisés au vert (84 des jalons précédents + 32 nouveaux)

---

## 1. Objectif du jalon

Rendre l'outil utilisable **sans ligne de commande** : déposer un rapport PingCastle dans
un navigateur, comprendre sa situation en un écran, savoir quoi faire lundi matin, et
récupérer les scripts. Exposer les mêmes fonctions par une **API REST** pour
l'automatisation. Contraintes : Flask, Windows, aucun stockage du rapport.

Le site suit le brief et les wireframes validés (`docs/conception/`). Il appelle le moteur
des jalons 1 à 3 (`parse_bytes`, `build_plan`, générateur) sans le modifier.

## 2. Les écrans

| Écran | Contenu |
|---|---|
| 1. Dépôt | Glisser-déposer ou sélection du fichier, bouton « rapport de démonstration ». Les erreurs du parser (HTML, XXE, mauvais XML, fichier vide…) s'affichent à la place de la zone, avec la marche à suivre |
| 2. Synthèse | Domaine, score global et niveau, 4 catégories en barres, avertissements du parser, trajectoire du score (« objectif, pas garantie »), répartition des actions par semaine et gravité, informations du rapport |
| 3. Plan | Onglets Semaine 1 à 4 + Projets, filtres gravité / mode / catégorie, une carte par action avec sa **justification** (« Gravité critique × impact modéré → semaine 1 », reports par dépendance), mention « 0 point au score, mais faille réelle ». Colonne : score en fin de semaine, actions réalisées, ZIP des scripts de la semaine |
| 4. Fiche action | Constat du rapport, objets signalés, danger, étapes, précautions, bascule **Simulation / Exécution / Retour arrière** avec la commande à copier, avertissement pour les corrections assistées et irréversibles, téléchargement et lecture du script, vérification, références ANSSI / MITRE / documentation, action suivante |
| Fiches (187) | Base de connaissances complète, recherche et filtres, script générique de chaque règle |
| Comparer | Deux rapports du même domaine : évolution des scores, failles corrigées, nouvelles, persistantes |
| Aide & API | Obtenir le rapport, utiliser les scripts, mesures de sécurité, documentation de l'API avec exemples PowerShell et curl |

**Exports :** rapport PDF (synthèse, trajectoire, plan, fiche de chaque règle déclenchée),
ZIP des scripts (tous ou par semaine, avec `LISEZMOI.txt` et `plan.json`), plan complet JSON.

**Décisions sur les questions ouvertes du brief :** suivi « Marquer comme fait » enregistré
dans le navigateur seulement ; comparaison avant / après réalisée ; PDF limité aux règles
déclenchées.

## 3. L'API REST

| Point d'accès | Rôle |
|---|---|
| `GET /api/sante` | État du service |
| `POST /api/analyse` | Rapport → plan JSON ; `?format=zip` (scripts) ou `?format=pdf` |
| `POST /api/comparer` | Deux rapports (`avant`, `apres`) → évolution |
| `GET /api/regles`, `/api/regles/<id>`, `/api/regles/<id>/script` | Base de connaissances et scripts génériques |

Envoi en multipart (champ `rapport`) ou brut (`Content-Type: application/xml`), donc
utilisable directement avec `Invoke-RestMethod -InFile`. Erreurs en JSON avec un code HTTP
précis (400, 401, 404, 413, 415, 422). L'API est **sans état** (aucun cookie, rien de
conservé) et peut être protégée par une clé (`X-API-Key`, variable `ADREMEDY_CLE_API`).

## 4. Sécurité

Le rapport PingCastle décrit les faiblesses d'un domaine : c'est une donnée sensible ET
un fichier non fiable.

| Menace | Mesure | Test |
|---|---|---|
| Fuite du rapport sur disque | Envoi gardé en mémoire (Werkzeug écrit sinon les envois > 500 Ko dans un fichier temporaire) ; seul le plan calculé est conservé, en mémoire | `test_rapport_jamais_ecrit_sur_disque` |
| Accès à l'analyse d'un autre utilisateur | Identifiant aléatoire de 256 bits dans le cookie de session signé (jamais dans l'URL) ; cookie `HttpOnly`, `SameSite=Strict` | `test_analyse_rattachee_au_navigateur` |
| Rétention excessive | Effacement après 60 min d'inactivité, bouton « Effacer l'analyse », 20 analyses maximum, tout disparaît à l'arrêt | `test_expiration_et_limite_memoire`, `test_effacer` |
| XXE, fichier piégé | Parser du jalon 1 (defusedxml, DTD et entités refusées) | `test_rapports_refuses` |
| Déni de service par la taille | 100 Mo maximum vérifiés avant lecture (413) | `test_taille_maximale` |
| Injection HTML / XSS par le contenu du rapport | Échappement automatique de Jinja2, aucun filtre `|safe` ; politique CSP stricte sans script ni style en ligne | `test_echappement_des_donnees_du_rapport`, `test_gabarits_compatibles_csp` |
| CSRF | Jeton synchronisé sur chaque formulaire | `test_csrf_obligatoire` |
| Clickjacking, sniffing, cache | `frame-ancestors 'none'`, `X-Frame-Options`, `nosniff`, `Cache-Control: no-store`, `Referrer-Policy` | `test_entetes_de_securite` |
| Nom de fichier malveillant | Nom réduit à des caractères sûrs, affichage seulement | `test_echappement_des_donnees_du_rapport` |
| Exposition réseau | Écoute sur 127.0.0.1 par défaut ; `-Reseau` explicite avec avertissement, clé d'API, cookie `Secure` derrière HTTPS (`ADREMEDY_HTTPS=1`) | — |

Le site n'utilise **aucune ressource externe** (pas de CDN ni de police en ligne) : il
fonctionne hors connexion sur un réseau d'administration isolé.

## 5. Accessibilité et ergonomie

- Vrais liens et boutons, cibles de 44 px minimum, focus visible, lien d'évitement.
- L'information ne dépend jamais de la couleur seule : la gravité a un fond plein (critique)
  ou un contour, l'impact un contour simple, le mode un contour pointillé, toujours avec un
  libellé. Les graphiques SVG ont une description textuelle et leurs valeurs sont écrites en clair.
- Contraste du texte d'au moins 4,5:1.
- Colonnes empilées sous 900 px, tableaux défilants : utilisable sur téléphone (vérifié à 390 px).
- Le JavaScript (glisser-déposer, bascule, copie, suivi) est une amélioration : sans lui,
  toutes les fonctions restent disponibles.

## 6. Installation sous Windows

- Nouvelles dépendances : Flask 3.1, Waitress 3.0 (serveur de production compatible
  Windows, sans IIS) et ReportLab 5.0 (PDF). Toutes s'installent sans compilateur.
- `scripts\Demarrer-ADRemedy.ps1` : démarre le serveur avec l'environnement virtuel et ouvre
  le navigateur (options `-Port`, `-Reseau`, `-CleApi`, `-SansNavigateur`).
- Guide d'installation (section 3.4 et dépannage) et guide du développeur (section 8) mis à jour.

### Correctif après livraison

Au premier lancement sur le poste Windows, `Demarrer-ADRemedy.ps1` s'est arrêté :
sous Windows PowerShell 5.1, avec `$ErrorActionPreference = 'Stop'`, le message
« module flask introuvable » écrit par Python sur la sortie d'erreur interrompait le
script avant l'installation automatique des bibliothèques. Le script contrôle
désormais le code de retour de Python (`$LASTEXITCODE`) au lieu de s'arrêter sur la
sortie d'erreur.

## 7. Vérifications réalisées

- 32 tests automatisés du site et de l'API (parcours, exports, API, sécurité).
- Parcours complet dans un navigateur réel (Chromium) en largeur bureau et téléphone :
  aucune erreur JavaScript ni violation de la politique CSP, rendu vérifié sur captures.
- Rapport PDF ouvert et contrôlé (accents, tableaux, pagination).

## 8. Limites

- Serveur conçu pour un usage local ou sur un réseau d'administration, sans comptes
  utilisateurs (hors périmètre du brief). Une exposition plus large demanderait un proxy
  HTTPS et une authentification.
- Les analyses en mémoire sont propres à un processus : plusieurs instances du serveur ne les
  partageraient pas (inutile pour l'usage prévu).
- Le suivi « fait » ne suit pas l'utilisateur d'un navigateur à l'autre.

## 9. Suite du projet

Le cahier des charges est couvert. Reste la validation sur un vrai domaine de
laboratoire avec un rapport PingCastle réel (scripts de remédiation en conditions
réelles), décrite dans le rapport final.
