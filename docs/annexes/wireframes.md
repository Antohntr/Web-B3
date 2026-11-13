# ADRemedy — Wireframes de l'interface web

**Date :** 16/10/2026 · **Auteur :** Antoine
**Maquette interactive :** https://claude.ai/artifact/8kjZcdmfWmHGRPXpZLWao1
**Brief associé :** `brief-interface.md`

> Mise à jour du 16/10/2026 (jalon 4) : les scripts simulent par défaut (`-Executer` pour appliquer) ; la bascule du script propose donc Simulation / Exécution / Retour arrière.

Wireframes basse fidélité (noir et blanc, une couleur d'accent pour les actions). Les 4 écrans sont cliquables dans la maquette et utilisent les chiffres du rapport fictif `lab` (jalons 1 et 2). Les textes entre crochets sont à remplacer par le contenu réel des fiches.

## Enchaînement

```
 1. Dépôt du rapport ──► 2. Synthèse ──► 3. Plan sur 4 semaines ──► 4. Fiche action
        │                                        ▲                        │
        └── erreur (HTML, Cloud…) : message      └──── « Action suivante » ┘
            à la place de la zone de dépôt
```

## 1. Dépôt du rapport

```
┌────────────────────────────────────────────────────────────────────┐
│ [AR] ADRemedy        Analyser un rapport · Fiches (187) · Docs     │
├────────────────────────────────────────────────────────────────────┤
│ Vous avez un rapport PingCastle.                                   │
│ Voici quoi corriger, et dans quel ordre.                           │
│                                                                    │
│ ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐ │
│     Glissez-déposez ad_hc_<domaine>.xml                            │
│ │   [Choisir un fichier]  [Essayer avec le rapport de démo]     │ │
│     XML uniquement · 100 Mo max · un domaine                       │
│ └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘ │
│ [ERREUR] Ce fichier est un rapport HTML… (état d'erreur)           │
│                                                                    │
│ [1 Lecture sécurisée] [2 Plan sur 4 semaines] [3 Scripts PS]       │
│ Rapport traité comme non fiable · aucune copie conservée           │
└────────────────────────────────────────────────────────────────────┘
```

## 2. Synthèse

```
┌────────────────────────────────────────────────────────────────────┐
│ lab.adremedy.local          [Exporter PDF·JSON·.zip] [Voir le plan]│
│ [2 AVERTISSEMENTS] règle inconnue · score incohérent               │
│ ┌──────────────┐ ┌───────────────────────────────────────────────┐ │
│ │ Score global │ │ Objets obsolètes        ██████░░░░   61/100   │ │
│ │   100 /100   │ │ Comptes à privilèges    ███████░░░   75/100   │ │
│ │  [Critique]  │ │ Relations d'approbation ░░░░░░░░░░    0/100   │ │
│ └──────────────┘ │ Anomalies               ██████████  100/100   │ │
│                  └───────────────────────────────────────────────┘ │
│ Trajectoire si le plan est suivi (objectif, pas garantie)          │
│   100      45       21       6        0                            │
│   ███      ██       █        ▁        ▁                            │
│  Auj.    S1(13)   S2(7)    S3(3)    S4(2)                          │
└────────────────────────────────────────────────────────────────────┘
```

## 3. Plan sur 4 semaines

```
┌────────────────────────────────────────────────────────────────────┐
│ Plan de remédiation                                                │
│ [Semaine 1 (13)] Semaine 2 (7)  Semaine 3 (3)  Semaine 4 (2)  Projets│
│ Filtrer : [Gravité ▾] [Mode ▾] [Catégorie ▾]       ┌─────────────┐ │
│ ┌──────────────────────────────────────────────┐   │ Score fin S1│ │
│ │ A-Krbtgt  Mot de passe krbtgt jamais…  50 pts│   │  100 → 45   │ │
│ │ [critique] (impact modéré) (assisté)         │   ├─────────────┤ │
│ │ Gravité critique × impact modéré → semaine 1 │   │ 3/13 faites │ │
│ └──────────────────────────────────────────────┘   ├─────────────┤ │
│ ┌──────────────────────────────────────────────┐   │ Comment lire│ │
│ │ A-NoGPOLLMNR  LLMNR non désactivé       0 pt │   ├─────────────┤ │
│ │ 0 point au score, mais faille réelle         │   │[Scripts .zip]│ │
│ └──────────────────────────────────────────────┘   └─────────────┘ │
│ … une carte par action (reports par dépendance indiqués)           │
└────────────────────────────────────────────────────────────────────┘
```

## 4. Fiche action

```
┌────────────────────────────────────────────────────────────────────┐
│ ← Semaine 1 · action 1 sur 13                                      │
│ A-Krbtgt · Anomalies · 50 pts                                      │
│ Mot de passe du compte krbtgt jamais renouvelé                     │
│ [critique] (impact modéré) (effort faible) (assisté)               │
│ ┌──────────────────────────────────────────┐ ┌───────────────────┐ │
│ │ Constat : Last change … 1460 day(s) ago  │ │ Pourquoi en S1    │ │
│ │ Pourquoi c'est dangereux                 │ │ Vérifier          │ │
│ │ Étapes · Précautions                     │ │ Références ANSSI/ │ │
│ │ Remediate-A-Krbtgt.ps1                   │ │ MITRE             │ │
│ │ [Simulation] [Exécution] [Retour arr.]   │ │ ☐ Marquer fait    │ │
│ │ ███ script ███                           │ │ [Action suivante]│ │
│ │ PS> .\Remediate-A-Krbtgt.ps1             │ └───────────────────┘ │
│ │ [Copier] [Télécharger .ps1]              │                       │
│ └──────────────────────────────────────────┘                       │
└────────────────────────────────────────────────────────────────────┘
```
