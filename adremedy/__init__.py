"""
ADRemedy — Générateur de plan de remédiation Active Directory
à partir d'un rapport d'audit PingCastle.

Modules :
    models   : structures de données normalisées (rapport, domaine, scores, règles)
    catalog  : catalogue de référence des règles PingCastle
    parser   : lecture sécurisée d'un rapport XML PingCastle (Jalon 1)
    knowledge: fiches de remédiation des 187 règles (Jalon 2)
    scoring  : matrice de priorisation et plan sur 4 semaines (Jalon 2)
"""

__version__ = "0.5.0"
