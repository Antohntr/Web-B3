# ADRemedy — Brief de conception de l'interface web

**Date :** 16/10/2026 · **Auteur :** Antoine
**Version modifiable :** https://claude.ai/code/artifact/a89efb95-b19d-45b0-83a4-a9727f47ceb4
**Wireframe associé :** `wireframes.md`

---

## Contexte et objectif

L'interface doit permettre de passer d'un rapport PingCastle XML à un plan de remédiation actionnable en moins de 2 minutes, sans ligne de commande. Le moteur existe déjà (jalons 1 et 2 : parser sécurisé, 187 fiches, priorisation sur 4 semaines, trajectoire du score) ; il manque la couche web Flask qui l'expose.

Critère de réussite : un administrateur dépose son rapport, comprend sa situation en un écran, puis sait quoi faire lundi matin.

## Utilisateurs cibles

| Profil | Ce qu'il cherche | Conséquence pour l'interface |
| --- | --- | --- |
| Administrateur système de PME | Savoir par où commencer, sans casser la production | Langage vulgarisé, impact production visible sur chaque action |
| Responsable sécurité / RSSI | Justifier les priorités et suivre la baisse du score | Synthèse chiffrée, trajectoire, export PDF |
| Évaluateur du projet | Vérifier la rigueur et la sécurité de l'outil | Justification de chaque semaine, mentions de sécurité visibles |

## Parcours et écrans

Le parcours tient en 4 écrans linéaires, tous visibles dans le wireframe.

1. **Dépôt du rapport** — zone de glisser-déposer, bouton « rapport de démo », rappel des limites (XML, 100 Mo, un domaine). Les erreurs du parser (HTML au lieu de XML, rapport Cloud refusé) s'affichent à la place de la zone.
2. **Synthèse** — domaine, score global, 4 catégories en barres, avertissements du parser, trajectoire du score calculée par le moteur pour le rapport déposé (rapport de démonstration : 100 → 45 → 21 → 6 → 0). Appel à l'action : « Voir le plan ».
3. **Plan sur 4 semaines** — onglets Semaine 1 à 4 + Projets structurants, filtres (gravité, mode, catégorie), une carte par action avec sa justification. Colonne latérale : score attendu en fin de semaine, avancement, téléchargement des scripts de la semaine.
4. **Fiche action** — constat tiré du rapport, danger vulgarisé, étapes, précautions, script PowerShell avec bascule Simulation / Exécution, commande de vérification, « Marquer comme fait ».

## Contenus et règles d'affichage

- **Score** : toujours rappeler que 0 = parfait et 100 = critique, et que le global est la pire catégorie.
- **Gravité** : seul badge en fond plein (critique). Impact production en contour, mode d'exécution en pointillé : on distingue les trois sans dépendre de la couleur.
- **Justification** : chaque carte affiche la phrase du moteur (« Gravité critique × impact modéré → semaine 1 »), y compris les reports par dépendance.
- **Règles à 0 point** : affichées comme les autres, avec la mention « 0 point au score, mais faille réelle ».
- **Script** : simulation sélectionnée par défaut (les scripts du jalon 3 simulent sans paramètre ; `-Executer` applique, `-Restaurer` annule) ; le mode assisté et les actions irréversibles affichent un avertissement avant l'exécution.
- **Trajectoire** : libellée « objectif, pas garantie ». Les projets structurants ne font jamais baisser le score projeté.
- **Ton** : français, phrases courtes, identifiants PingCastle en police à chasse fixe.

## Exigences

| Domaine | Exigence |
| --- | --- |
| Sécurité | Fichier traité comme non fiable : defusedxml, 100 Mo max vérifiés côté serveur, aucun stockage du rapport, nom de fichier jamais réutilisé tel quel |
| Sécurité web | Protection CSRF sur l'envoi, en-têtes CSP et X-Content-Type-Options, échappement Jinja2 actif (les champs du rapport sont des données utilisateur) |
| Accessibilité | Vrais boutons et liens, cibles de 44 px minimum, contraste 4,5:1, information jamais portée par la couleur seule |
| Responsive | Utilisable sur ordinateur portable ; colonnes empilées sous 768 px |
| Technique | Flask + gabarits Jinja2, réutilise `parser.py` et `scoring.py` sans les modifier, exports PDF / JSON / .zip de scripts |

## Hors périmètre et décisions

Hors périmètre pour cette version : comptes utilisateurs, historique des rapports, rapports Cloud / Scanner / multi-domaines, exécution des scripts depuis le navigateur.

> *Mise à jour du 11/12/2026 :* l'historique des rapports par domaine a été ajouté en version 0.6.0 (onglet « Historique », stockage local sur le poste).

- [x] « Marquer comme fait » : suivi gardé dans le navigateur seulement (aucun stockage côté serveur). *Décidé le 16/10/2026.*
- [x] Comparaison de deux rapports (avant / après) : réalisée (page « Comparer » et `POST /api/comparer`). *Décidé le 16/10/2026.*
- [x] Export PDF : seulement les règles déclenchées ; les 187 fiches restent consultables sur le site (« Fiches ») et dans la documentation. *Décidé le 16/10/2026.*
