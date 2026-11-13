"""Historique des scans par domaine : enregistrement, évolution, pages web."""
import io
import re
from pathlib import Path

import pytest

from adremedy.historique import Historique, cle_domaine
from adremedy.parser import parse_bytes
from adremedy.web import create_app

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "ad_hc_lab.adremedy.local.xml"
XML = SAMPLE.read_bytes()


def rapport_corrige(contenu: bytes, risk_id: str, date: str) -> bytes:
    """Variante du rapport : une règle retirée (corrigée) et une autre date de génération."""
    texte = contenu.decode("utf-8")
    blocs = re.findall(r"<HealthcheckRiskRule>.*?</HealthcheckRiskRule>", texte, flags=re.S)
    bloc = next(b for b in blocs if f"<RiskId>{risk_id}</RiskId>" in b)
    texte = texte.replace(bloc, "")
    texte = re.sub(r"<GenerationDate>[^<]*</GenerationDate>", f"<GenerationDate>{date}</GenerationDate>", texte)
    return texte.encode("utf-8")


def premiere_regle() -> str:
    return parse_bytes(XML).rules[0].risk_id


def test_cle_domaine_sure():
    assert cle_domaine("LAB.AdRemedy.local") == "lab.adremedy.local"
    assert cle_domaine("../../windows") == "_._windows"
    assert "/" not in cle_domaine("a/b\\c") and "\\" not in cle_domaine("a/b\\c")
    assert cle_domaine("") == "domaine-inconnu"


def test_enregistrement_sans_doublon(tmp_path):
    h = Historique(tmp_path)
    r = parse_bytes(XML)
    s1 = h.enregistrer(XML, r, "a.xml")
    s2 = h.enregistrer(XML, r, "a.xml")
    assert s1.id == s2.id and len(h.scans(r.domain.fqdn)) == 1
    assert h.rapport(r.domain.fqdn, s1.id).domain.fqdn == r.domain.fqdn
    assert h.domaines()[0]["nb_scans"] == 1


def test_precedent_et_suppression(tmp_path):
    h = Historique(tmp_path)
    rid = premiere_regle()
    s1 = h.enregistrer(XML, parse_bytes(XML), "a.xml")
    apres = rapport_corrige(XML, rid, "2099-01-01T10:00:00")
    s2 = h.enregistrer(apres, parse_bytes(apres), "b.xml")
    dom = s1.domaine
    assert [s.id for s in h.scans(dom)] == [s1.id, s2.id]
    assert h.precedent(dom, s2.id).id == s1.id and h.precedent(dom, s1.id) is None
    assert h.supprimer_domaine(dom) == 2 and h.scans(dom) == []


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def deposer(client, contenu, nom="ad_hc.xml"):
    page = client.get("/").get_data(as_text=True)
    csrf = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    return client.post("/analyser", data={"csrf": csrf, "rapport": (io.BytesIO(contenu), nom)},
                       content_type="multipart/form-data")


def test_parcours_deux_scans(client, historique_temporaire):
    rid = premiere_regle()
    assert deposer(client, XML).status_code == 302
    page = client.get("/synthese").get_data(as_text=True)
    assert "Premier scan enregistré" in page
    assert deposer(client, rapport_corrige(XML, rid, "2099-01-01T10:00:00"), "apres.xml").status_code == 302
    page = client.get("/synthese").get_data(as_text=True)
    assert "Depuis le scan du" in page and rid in page and "corrigée" in page
    domaine = parse_bytes(XML).domain.fqdn
    cle = cle_domaine(domaine)
    assert domaine in client.get("/historique").get_data(as_text=True)
    page = client.get(f"/historique/{cle}").get_data(as_text=True)
    assert "2 scans" in page and "apres.xml" in page
    ids = re.findall(rf"/historique/{re.escape(cle)}/evolution/([0-9a-f]+)", page)
    assert ids and rid in client.get(f"/historique/{cle}/evolution/{ids[0]}").get_data(as_text=True)
    assert len(list((historique_temporaire / cle).glob("*.xml"))) == 2


def test_demo_hors_historique(client):
    page = client.get("/").get_data(as_text=True)
    csrf = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    assert client.post("/analyser", data={"csrf": csrf, "demo": "1"}).status_code == 302
    assert "Aucun scan enregistré" in client.get("/historique").get_data(as_text=True)


def test_historique_protections(client):
    deposer(client, XML)
    cle = cle_domaine(parse_bytes(XML).domain.fqdn)
    assert client.get("/historique/inconnu.local").status_code == 404
    assert client.get("/historique/..%2F..%2Fetc").status_code == 404
    assert client.post(f"/historique/{cle}/effacer").status_code in (400, 403)   # sans jeton CSRF
    page = client.get(f"/historique/{cle}").get_data(as_text=True)
    csrf = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    assert client.post(f"/historique/{cle}/effacer", data={"csrf": csrf}).status_code == 302
    assert client.get(f"/historique/{cle}").status_code == 404
