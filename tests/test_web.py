"""Tests du site web et de l'API (Jalon 4) : parcours, exports, API, et sécurité."""
import html
import io
import json
import re
import zipfile
from pathlib import Path

import pytest

from adremedy import __version__
from adremedy.web import create_app

RACINE = Path(__file__).resolve().parent.parent
SAMPLE = RACINE / "samples" / "ad_hc_lab.adremedy.local.xml"
GABARITS = RACINE / "adremedy" / "web" / "templates"
XML = SAMPLE.read_bytes()


@pytest.fixture
def app():
    return create_app({"TESTING": True})


@pytest.fixture
def client(app):
    return app.test_client()


def jeton(client) -> str:
    page = client.get("/").get_data(as_text=True)
    return re.search(r'name="csrf" value="([^"]+)"', page).group(1)


def deposer(client, contenu: bytes = XML, nom: str = "ad_hc_lab.adremedy.local.xml", **extra):
    data = {"csrf": jeton(client), "rapport": (io.BytesIO(contenu), nom), **extra}
    return client.post("/analyser", data=data, content_type="multipart/form-data")


@pytest.fixture
def analyse(client):
    r = deposer(client)
    assert r.status_code == 302 and r.headers["Location"].endswith("/synthese")
    return client


# --- Parcours ---------------------------------------------------------------------------

def test_accueil(client):
    r = client.get("/")
    assert r.status_code == 200
    page = r.get_data(as_text=True)
    assert "Glissez-déposez" in page and 'enctype="multipart/form-data"' in page


def test_parcours_complet(analyse):
    synthese = analyse.get("/synthese").get_data(as_text=True)
    assert "lab.adremedy.local" in synthese and "Score global" in synthese
    assert "Trajectoire si le plan est suivi" in synthese and "objectif" in synthese.lower()
    plan = analyse.get("/plan").get_data(as_text=True)
    assert "Semaine 1 — Quick wins" in plan and "A-Krbtgt" in plan
    assert "Gravité relevée à « critique »" in plan                   # justification visible
    action = analyse.get("/action/1").get_data(as_text=True)
    assert "Remediate-A-Krbtgt.ps1" in action and "-Executer" in action
    assert "irréversible" in action and "Action suivante" in action


def test_rapport_de_demonstration(client):
    r = client.post("/analyser", data={"csrf": jeton(client), "demo": "1"})
    assert r.status_code == 302
    assert client.get("/synthese").status_code == 200


def test_filtres_du_plan(analyse):
    page = analyse.get("/plan?semaine=1&gravite=critique").get_data(as_text=True)
    assert "4 actions affichées sur 13" in page
    assert analyse.get("/plan?semaine=9").status_code == 404
    assert analyse.get("/action/999").status_code == 404


def test_regle_a_zero_point_signalee(analyse):
    data = json.loads(analyse.get("/export/plan.json").data)
    zero = [a for s in data["semaines"] for a in s["actions"] if a["points"] == 0]
    assert zero, "le rapport de démonstration contient une règle à 0 point"
    page = analyse.get(f"/plan?semaine={zero[0]['semaine']}").get_data(as_text=True)
    assert "0 point au score, mais faille réelle" in page


def test_sans_analyse_retour_accueil(client):
    for url in ("/synthese", "/plan", "/action/1", "/export/plan.pdf", "/export/scripts.zip"):
        r = client.get(url)
        assert r.status_code == 302 and "expiree=1" in r.headers["Location"], url


def test_analyse_rattachee_au_navigateur(app, analyse):
    autre = app.test_client()
    assert autre.get("/synthese").status_code == 302          # un autre navigateur ne voit rien


def test_effacer(analyse):
    r = analyse.post("/effacer", data={"csrf": jeton(analyse)})
    assert r.status_code == 302
    assert analyse.get("/synthese").status_code == 302


def test_expiration_et_limite_memoire():
    app = create_app({"TESTING": True, "DUREE_VIE_ANALYSE": 0})
    c = app.test_client()
    deposer(c)
    assert c.get("/synthese").status_code == 302               # expirée immédiatement
    app = create_app({"TESTING": True, "ANALYSES_MAX": 2})
    clients = [app.test_client() for _ in range(3)]
    for c in clients:
        deposer(c)
    assert len(app.extensions["adremedy_stockage"]) == 2
    assert clients[0].get("/synthese").status_code == 302      # la plus ancienne est évincée
    assert clients[2].get("/synthese").status_code == 200


# --- Exports ----------------------------------------------------------------------------

def test_exports(analyse):
    r = analyse.get("/export/plan.json")
    assert r.mimetype == "application/json" and "attachment" in r.headers["Content-Disposition"]
    assert json.loads(r.data)["domaine"] == "lab.adremedy.local"
    r = analyse.get("/export/plan.pdf")
    assert r.mimetype == "application/pdf" and r.data.startswith(b"%PDF")
    r = analyse.get("/export/scripts.zip")
    with zipfile.ZipFile(io.BytesIO(r.data)) as z:
        assert "LISEZMOI.txt" in z.namelist()
        assert sum(n.endswith(".ps1") for n in z.namelist()) == 25
    r = analyse.get("/export/scripts.zip?semaine=1")
    with zipfile.ZipFile(io.BytesIO(r.data)) as z:
        scripts = [n for n in z.namelist() if n.endswith(".ps1")]
        assert len(scripts) == 13 and all(n.startswith("Semaine1/") for n in scripts)
    r = analyse.get("/action/1/script")
    assert r.data.startswith(b"\xef\xbb\xbf") and b"Remediate-A-Krbtgt" in r.headers["Content-Disposition"].encode()


def test_fiches(client):
    page = client.get("/fiches").get_data(as_text=True)
    assert page.count('href="/fiches/') == 187
    assert "1 fiche affichée" in client.get("/fiches?q=A-Krbtgt").get_data(as_text=True)
    assert client.get("/fiches/S-Domain$$$").status_code == 200
    assert client.get("/fiches/X-Inconnue").status_code == 404
    r = client.get("/fiches/A-Krbtgt/script")
    assert r.status_code == 200 and b"#Requires -Version 5.1" in r.data


def test_comparaison(client):
    apres = XML.replace(b"<RiskId>A-Krbtgt</RiskId>", b"<RiskId>A-KrbtgtX</RiskId>")
    data = {"csrf": jeton(client), "avant": (io.BytesIO(XML), "avant.xml"), "apres": (io.BytesIO(apres), "apres.xml")}
    page = client.post("/comparer", data=data, content_type="multipart/form-data").get_data(as_text=True)
    assert "Failles corrigées (1)" in page and "Nouvelles failles (1)" in page


def test_pages_annexes(client):
    assert "POST /api/analyse" in client.get("/aide").get_data(as_text=True)
    assert client.get("/comparer").status_code == 200
    assert client.get("/page-inexistante").status_code == 404


# --- Sécurité -------------------------------------------------------------------------------

def test_csrf_obligatoire(client):
    r = client.post("/analyser", data={"rapport": (io.BytesIO(XML), "r.xml")}, content_type="multipart/form-data")
    assert r.status_code == 400 and "Formulaire expiré" in r.get_data(as_text=True)
    r = client.post("/analyser", data={"csrf": "faux", "demo": "1"})
    assert r.status_code == 400
    assert client.post("/effacer").status_code == 400


@pytest.mark.parametrize("contenu, nom, message", [
    (XML, "rapport.html", "n'est pas un fichier XML"),
    (b"<!DOCTYPE html><html></html>", "rapport.xml", "rapport HTML"),
    (b'<?xml version="1.0"?><!DOCTYPE x [<!ENTITY e SYSTEM "file:///etc/passwd">]><HealthcheckData>&e;</HealthcheckData>',
     "xxe.xml", "constructions XML interdites"),
    (b"<autre/>", "autre.xml", "Ce n'est pas un rapport Health Check"),
    (b"", "vide.xml", "vide"),
], ids=["extension", "html", "xxe", "autre-xml", "vide"])
def test_rapports_refuses(client, contenu, nom, message):
    r = deposer(client, contenu, nom)
    assert r.status_code == 400
    assert message in html.unescape(r.get_data(as_text=True))


def test_aucun_fichier(client):
    r = client.post("/analyser", data={"csrf": jeton(client)}, content_type="multipart/form-data")
    assert r.status_code == 400 and "Aucun fichier reçu" in r.get_data(as_text=True)


def test_taille_maximale():
    app = create_app({"TESTING": True, "MAX_CONTENT_LENGTH": 10_000})
    c = app.test_client()
    r = deposer(c, XML + b" " * 20_000)
    assert r.status_code == 413 and "trop volumineux" in r.get_data(as_text=True)
    r = c.post("/api/analyse", data=XML + b" " * 20_000, content_type="application/xml")
    assert r.status_code == 413 and r.is_json


def test_echappement_des_donnees_du_rapport(client):
    piege = (XML.replace(b"<DomainFQDN>lab.adremedy.local</DomainFQDN>", b"<DomainFQDN>&lt;script&gt;alert(1)&lt;/script&gt;</DomainFQDN>")
             .replace(b"<string>DN: CN=jdupont", b"<string>DN: CN=&lt;img src=x onerror=alert(2)&gt;"))
    assert deposer(client, piege, "<b onmouseover=alert(3)>.xml").status_code == 302
    pages = "".join(client.get(u).get_data(as_text=True) for u in ("/synthese", "/plan", "/action/1", "/plan?semaine=4"))
    for action in range(1, 26):
        pages += client.get(f"/action/{action}").get_data(as_text=True)
    assert "<script>alert(1)" not in pages and "&lt;script&gt;alert(1)" in pages
    assert "<img src=x" not in pages
    assert "<b onmouseover" not in pages


def test_entetes_de_securite(analyse):
    r = analyse.get("/synthese")
    csp = r.headers["Content-Security-Policy"]
    assert "default-src 'self'" in csp and "script-src 'self'" in csp and "frame-ancestors 'none'" in csp
    assert r.headers["X-Content-Type-Options"] == "nosniff"
    assert r.headers["X-Frame-Options"] == "DENY"
    assert r.headers["Cache-Control"] == "no-store"
    entete = deposer(analyse).headers.get("Set-Cookie", "")
    assert "HttpOnly" in entete and "SameSite=Strict" in entete


def test_rapport_jamais_ecrit_sur_disque(client, monkeypatch):
    """Werkzeug écrit par défaut sur disque les envois de plus de 500 Ko : interdit ici."""
    import tempfile

    def interdit(*args, **kwargs):
        raise AssertionError("fichier temporaire créé pour l'envoi")

    monkeypatch.setattr(tempfile, "SpooledTemporaryFile", interdit)
    monkeypatch.setattr(tempfile, "TemporaryFile", interdit)
    monkeypatch.setattr(tempfile, "NamedTemporaryFile", interdit)
    gros = XML.replace(b"</HealthcheckData>", b"<!--" + b"x" * 2_000_000 + b"--></HealthcheckData>")
    r = deposer(client, gros)
    assert r.status_code == 302


def test_gabarits_compatibles_csp():
    """Aucun style ni script en ligne : la politique CSP stricte les bloquerait."""
    for g in GABARITS.glob("*.html"):
        texte = g.read_text(encoding="utf-8")
        assert not re.search(r"\sstyle=", texte), g.name
        assert not re.search(r"<script(?![^>]*\ssrc=)", texte), g.name
        assert not re.search(r"\son[a-z]+=", texte), g.name
        assert "|safe" not in texte, g.name


# --- API -----------------------------------------------------------------------------------

def test_api_sante(client):
    assert client.get("/api/sante").get_json() == {"statut": "ok", "version": __version__, "regles": 187}


def test_api_analyse_multipart_et_brut(client):
    r = client.post("/api/analyse", data={"rapport": (io.BytesIO(XML), "r.xml")}, content_type="multipart/form-data")
    assert r.status_code == 200 and r.is_json
    plan = r.get_json()
    assert plan["domaine"] == "lab.adremedy.local" and len(plan["semaines"]) == 5
    assert "Set-Cookie" not in r.headers                         # API sans état
    r = client.post("/api/analyse", data=XML, content_type="application/xml")
    assert r.status_code == 200 and r.get_json()["score_initial"]["global"] == 100


def test_api_formats(client):
    r = client.post("/api/analyse?format=zip", data=XML, content_type="application/xml")
    assert r.mimetype == "application/zip" and zipfile.ZipFile(io.BytesIO(r.data)).testzip() is None
    r = client.post("/api/analyse?format=pdf", data=XML, content_type="application/xml")
    assert r.data.startswith(b"%PDF")
    r = client.post("/api/analyse?format=exe", data=XML, content_type="application/xml")
    assert r.status_code == 400 and "format" in r.get_json()["erreur"]


def test_api_erreurs(client):
    r = client.post("/api/analyse", data=b"{}", content_type="application/json")
    assert r.status_code == 415 and r.is_json
    r = client.post("/api/analyse", data=b"<html></html>", content_type="application/xml")
    assert r.status_code == 422 and "HTML" in r.get_json()["erreur"]
    r = client.get("/api/regles/X-Inconnue")
    assert r.status_code == 404 and r.is_json
    assert client.get("/api/inexistant").get_json()["code"] == 404


def test_api_regles(client):
    regles = client.get("/api/regles").get_json()
    assert len(regles) == 187
    fiche = client.get("/api/regles/A-Krbtgt").get_json()
    assert fiche["gravite"] and fiche["actions"] and fiche["pingcastle"]["titre"]
    r = client.get("/api/regles/A-Krbtgt/script")
    assert r.status_code == 200 and r.data.startswith(b"\xef\xbb\xbf")


def test_api_comparer(client):
    data = {"avant": (io.BytesIO(XML), "a.xml"), "apres": (io.BytesIO(XML), "b.xml")}
    r = client.post("/api/comparer", data=data, content_type="multipart/form-data")
    resultat = r.get_json()
    assert resultat["regles_corrigees"] == [] and len(resultat["regles_persistantes"]) == 25


def test_api_cle(monkeypatch):
    app = create_app({"TESTING": True, "CLE_API": "secret-de-test"})
    c = app.test_client()
    assert c.get("/api/sante").status_code == 200                # le contrôle de santé reste libre
    assert c.get("/api/regles").status_code == 401
    assert c.get("/api/regles", headers={"X-API-Key": "mauvaise"}).status_code == 401
    assert c.get("/api/regles", headers={"X-API-Key": "secret-de-test"}).status_code == 200
