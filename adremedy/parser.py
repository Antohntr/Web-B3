"""
Jalon 1 — Module d'ingestion : lecture d'un rapport XML PingCastle.

Ce module accepte n'importe quel rapport « Health Check » PingCastle
(fichier ad_hc_<domaine>.xml) et le transforme en objet AuditReport.

Sécurité (le fichier vient de l'utilisateur, il est donc non fiable) :
  - parsing avec defusedxml : DTD et entités interdites (protection contre
    les attaques XXE et « billion laughs ») ;
  - taille maximale du fichier vérifiée avant lecture ;
  - aucune donnée n'est écrite sur le disque par le parser.

Robustesse (rapports de versions différentes de PingCastle) :
  - champs manquants tolérés, valeurs par défaut ;
  - catégories et règles inconnues conservées et signalées dans `warnings`.

Utilisation en ligne de commande :
    python -m adremedy.parser chemin/vers/ad_hc_domaine.xml
    python -m adremedy.parser rapport.xml --json sortie.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
from xml.etree.ElementTree import Element

from defusedxml import DefusedXmlException
from defusedxml.ElementTree import ParseError, fromstring

from .catalog import get_rule_info
from .models import CATEGORIES, AuditReport, DomainInfo, RiskRule, Scores

# Un très gros domaine produit un rapport de quelques dizaines de Mo.
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 Mo
EXPECTED_ROOT = "HealthcheckData"


class ReportFormatError(ValueError):
    """Le fichier fourni n'est pas un rapport PingCastle exploitable."""


# --------------------------------------------------------------------------
# Petites fonctions utilitaires de lecture
# --------------------------------------------------------------------------

def _local(tag: str) -> str:
    """Retire un éventuel namespace : '{urn:x}Points' -> 'Points'."""
    return tag.rsplit("}", 1)[-1]


def _child(parent: Element, name: str) -> Optional[Element]:
    for child in parent:
        if _local(child.tag) == name:
            return child
    return None


def _text(parent: Element, name: str, default: str = "") -> str:
    node = _child(parent, name)
    if node is None or node.text is None:
        return default
    return node.text.strip()


def _int(parent: Element, name: str, warnings: list[str], default: Optional[int] = None) -> Optional[int]:
    raw = _text(parent, name)
    if raw == "":
        return default
    try:
        return int(raw)
    except ValueError:
        warnings.append(f"Valeur non numérique pour <{name}> : « {raw[:30]} » (ignorée).")
        return default


_NET_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(\.\d+)?(Z|[+-]\d{2}:\d{2})?$")


def parse_dotnet_date(raw: str) -> Optional[datetime]:
    """Convertit une date .NET (ex : 2026-10-14T09:12:45.1234567+02:00).
    .NET écrit jusqu'à 7 décimales, Python n'en accepte que 6."""
    match = _NET_DATE.match(raw.strip()) if raw else None
    if not match:
        return None
    base, fraction, tz = match.groups()
    value = base
    if fraction:
        value += "." + fraction[1:7].ljust(6, "0")  # 6 décimales max
    if tz:
        value += "+00:00" if tz == "Z" else tz
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


# --------------------------------------------------------------------------
# Lecture des sections du rapport
# --------------------------------------------------------------------------

def _parse_rule(node: Element, warnings: list[str]) -> Optional[RiskRule]:
    risk_id = _text(node, "RiskId")
    if not risk_id:
        warnings.append("Une règle sans identifiant (RiskId) a été ignorée.")
        return None

    category = _text(node, "Category", "Unknown")
    if category not in CATEGORIES:
        warnings.append(f"{risk_id} : catégorie inconnue « {category} », classée en « Unknown ».")
        category = "Unknown"

    points = _int(node, "Points", warnings, default=0) or 0
    if points < 0:
        warnings.append(f"{risk_id} : points négatifs ({points}) ramenés à 0.")
        points = 0

    details: list[str] = []
    details_node = _child(node, "Details")
    if details_node is not None:
        details = [d.text.strip() for d in details_node if d.text and d.text.strip()]

    info = get_rule_info(risk_id)
    if info is None:
        warnings.append(
            f"{risk_id} : règle absente du catalogue (version de PingCastle plus récente ?). "
            "Elle est conservée mais n'aura pas de remédiation dédiée."
        )

    return RiskRule(
        risk_id=risk_id,
        category=category,
        model=_text(node, "Model", "Unknown"),
        points=points,
        rationale=_text(node, "Rationale"),
        details=details,
        title=(info or {}).get("title", ""),
        known=info is not None,
    )


def _check_coherence(report: AuditReport) -> None:
    """Compare les scores annoncés par PingCastle avec ceux recalculés.
    Un écart signale un rapport modifié à la main, tronqué, ou des règles
    personnalisées : on prévient sans bloquer."""
    computed = report.recomputed_scores()
    if computed.by_category() != report.scores.by_category():
        report.warnings.append(
            "Les scores du rapport ne correspondent pas à la somme des points des règles "
            f"(annoncé : {report.scores.by_category()}, recalculé : {computed.by_category()}). "
            "Le rapport a peut-être été modifié ou utilise des règles personnalisées."
        )


# --------------------------------------------------------------------------
# Points d'entrée publics
# --------------------------------------------------------------------------

def parse_bytes(content: bytes, source_name: str = "<mémoire>") -> AuditReport:
    """Analyse le contenu d'un rapport (utilisé par l'interface web)."""
    if len(content) > MAX_FILE_SIZE:
        raise ReportFormatError(f"Fichier trop volumineux (> {MAX_FILE_SIZE // (1024 * 1024)} Mo).")
    if not content.strip():
        raise ReportFormatError("Le fichier est vide.")

    # Erreur fréquente : déposer le rapport HTML au lieu du XML.
    head = content.lstrip(b"\xef\xbb\xbf \t\r\n")[:15].lower()
    if head.startswith((b"<!doctype html", b"<html")):
        raise ReportFormatError(
            "Il s'agit du rapport HTML de PingCastle : fournissez le fichier "
            "ad_hc_<domaine>.xml généré dans le même dossier."
        )

    try:
        root = fromstring(content, forbid_dtd=True, forbid_entities=True, forbid_external=True)
    except DefusedXmlException:
        raise ReportFormatError(
            "Le fichier contient des constructions XML interdites (DTD ou entités). "
            "Un vrai rapport PingCastle n'en contient pas : fichier refusé par sécurité."
        ) from None
    except ParseError as exc:
        raise ReportFormatError(f"XML invalide ({exc}).") from None

    if _local(root.tag) != EXPECTED_ROOT:
        raise ReportFormatError(
            f"Ce n'est pas un rapport Health Check PingCastle (élément racine <{_local(root.tag)}>, "
            f"attendu <{EXPECTED_ROOT}>). Utilisez le fichier ad_hc_<domaine>.xml."
        )

    warnings: list[str] = []

    domain = DomainInfo(
        fqdn=_text(root, "DomainFQDN"),
        netbios_name=_text(root, "NetBIOSName"),
        forest_fqdn=_text(root, "ForestFQDN"),
        domain_sid=_text(root, "DomainSid"),
        domain_functional_level=_int(root, "DomainFunctionalLevel", warnings),
        forest_functional_level=_int(root, "ForestFunctionalLevel", warnings),
        number_of_dc=_int(root, "NumberOfDC", warnings),
    )
    scores = Scores(
        global_score=_int(root, "GlobalScore", warnings, 0) or 0,
        stale_objects=_int(root, "StaleObjectsScore", warnings, 0) or 0,
        # Faute de frappe historique de PingCastle conservée dans le XML.
        privileged_accounts=_int(root, "PrivilegiedGroupScore", warnings, 0) or 0,
        trusts=_int(root, "TrustScore", warnings, 0) or 0,
        anomalies=_int(root, "AnomalyScore", warnings, 0) or 0,
    )

    rules: list[RiskRule] = []
    rules_node = _child(root, "RiskRules")
    if rules_node is None:
        warnings.append("Aucune section <RiskRules> : le rapport ne contient aucune règle.")
    else:
        for node in rules_node:
            if _local(node.tag) == "HealthcheckRiskRule":
                rule = _parse_rule(node, warnings)
                if rule:
                    rules.append(rule)

    rules.sort(key=lambda r: (-r.points, r.risk_id))

    if not domain.fqdn:
        warnings.append("Nom de domaine (DomainFQDN) absent du rapport.")

    report = AuditReport(
        domain=domain,
        scores=scores,
        rules=rules,
        engine_version=_text(root, "EngineVersion"),
        generation_date=parse_dotnet_date(_text(root, "GenerationDate")),
        maturity_level=_int(root, "MaturityLevel", warnings),
        source_file=source_name,
        warnings=warnings,
    )

    if rules and not report.has_details():
        warnings.append(
            "Aucune règle ne liste d'objets concernés : le rapport a sans doute été exporté "
            "avec un niveau de détail réduit (option --level). Les scripts seront génériques."
        )
    _check_coherence(report)
    return report


def parse_file(path: str | Path) -> AuditReport:
    """Analyse un rapport depuis un fichier."""
    path = Path(path)
    if not path.is_file():
        raise ReportFormatError(f"Fichier introuvable : {path}")
    if path.stat().st_size > MAX_FILE_SIZE:
        raise ReportFormatError(f"Fichier trop volumineux (> {MAX_FILE_SIZE // (1024 * 1024)} Mo).")
    return parse_bytes(path.read_bytes(), source_name=path.name)


# --------------------------------------------------------------------------
# Interface en ligne de commande
# --------------------------------------------------------------------------

def _print_report(report: AuditReport, min_points: int, show_details: bool) -> None:
    d, s = report.domain, report.scores
    date = report.generation_date.strftime("%d/%m/%Y %H:%M") if report.generation_date else "inconnue"
    print("=" * 78)
    print(f" Rapport PingCastle : {d.fqdn or '?'} ({d.netbios_name or '?'})")
    print(f" Généré le {date} par PingCastle {report.engine_version or '?'}"
          f" — {d.number_of_dc if d.number_of_dc is not None else '?'} contrôleur(s) de domaine")
    print("=" * 78)
    print(f" Score global : {s.global_score}/100   (0 = parfait, 100 = critique)")
    for cat, value in s.by_category().items():
        print(f"   - {CATEGORIES[cat]:<26} {value:>3}/100")
    print(f" Niveau de maturité : {report.maturity_level if report.maturity_level is not None else '?'}/5")
    print()

    shown = 0
    for cat, rules in report.rules_by_category().items():
        rules = [r for r in rules if r.points >= min_points]
        if not rules:
            continue
        print(f"--- {CATEGORIES.get(cat, cat)} ({len(rules)} règle(s)) " + "-" * 30)
        for r in rules:
            flag = "" if r.known else "  [règle inconnue]"
            print(f"  [{r.points:>3} pts] {r.risk_id:<32} {r.title[:60]}{flag}")
            if r.rationale:
                print(f"            Constat : {r.rationale[:100]}")
            if show_details and r.details:
                for line in r.details[:10]:
                    print(f"              • {line[:100]}")
                if len(r.details) > 10:
                    print(f"              … et {len(r.details) - 10} autre(s)")
            shown += 1
        print()
    print(f"Total : {shown} règle(s) affichée(s) sur {len(report.rules)}.")

    if report.warnings:
        print("\nAvertissements :")
        for w in report.warnings:
            print(f"  ! {w}")


def _force_utf8_console() -> None:
    """Sous Windows, une sortie redirigée (> fichier, | more) utilise l'encodage
    cp1252 qui ne connaît pas certains caractères (•, …) : on force l'UTF-8."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: Optional[list[str]] = None) -> int:
    _force_utf8_console()
    ap = argparse.ArgumentParser(
        prog="python -m adremedy.parser",
        description="Lit un rapport XML PingCastle et affiche les règles déclenchées.",
    )
    ap.add_argument("rapport", help="fichier ad_hc_<domaine>.xml produit par PingCastle")
    ap.add_argument("--min-points", type=int, default=0, help="n'afficher que les règles >= N points")
    ap.add_argument("--details", action="store_true", help="afficher les objets AD concernés")
    ap.add_argument("--json", metavar="FICHIER", help="exporter le rapport normalisé en JSON")
    args = ap.parse_args(argv)

    try:
        report = parse_file(args.rapport)
    except ReportFormatError as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 2

    _print_report(report, args.min_points, args.details)

    if args.json:
        Path(args.json).write_text(
            json.dumps(report.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"\nExport JSON écrit dans {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
