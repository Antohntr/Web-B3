"""Tests de l'application Windows (Jalon 5) : jeton d'accès, mode application, empaquetage."""
import io
import re
import sys
from pathlib import Path

import pytest

from adremedy import __version__, bureau
from adremedy.web import COOKIE_ACCES, create_app

RACINE = Path(__file__).resolve().parent.parent
JETON = "jeton-de-test-0123456789abcdef"


@pytest.fixture(autouse=True)
def donnees_locales(tmp_path, monkeypatch):
    """L'application écrit son journal dans %LOCALAPPDATA%\\ADRemedy : redirigé pendant les tests."""
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))


@pytest.fixture
def client():
    return create_app({"TESTING": True, "MODE_APPLICATION": True, "JETON_APPLICATION": JETON}).test_client()


def entrer(client):
    r = client.get(f"/demarrage?jeton={JETON}")
    assert r.status_code == 302 and r.headers["Location"].endswith("/")
    return r


def test_acces_refuse_sans_jeton(client):
    for url in ("/", "/fiches", "/api/sante", "/static/app.css"):
        assert client.get(url).status_code == 403, url
    assert client.get("/demarrage?jeton=mauvais").status_code == 403
    assert client.get("/demarrage").status_code == 403


def test_jeton_place_dans_un_cookie_protege(client):
    r = entrer(client)
    cookie = r.headers["Set-Cookie"]
    assert cookie.startswith(f"{COOKIE_ACCES}={JETON}") and "HttpOnly" in cookie and "SameSite=Strict" in cookie
    assert client.get("/").status_code == 200
    assert client.get("/api/sante").status_code == 200


def test_parcours_dans_l_application(client):
    entrer(client)
    page = client.get("/").get_data(as_text=True)
    csrf = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    sample = (RACINE / "samples" / "ad_hc_lab.adremedy.local.xml").read_bytes()
    r = client.post("/analyser", data={"csrf": csrf, "rapport": (io.BytesIO(sample), "r.xml")}, content_type="multipart/form-data")
    assert r.status_code == 302
    assert client.get("/synthese").status_code == 200
    assert client.get("/export/plan.pdf").data.startswith(b"%PDF")


def test_mode_application_masque_l_api_dans_l_aide(client):
    entrer(client)
    page = client.get("/aide").get_data(as_text=True)
    assert "POST /api/analyse" not in page and "jeton d'accès" in page
    assert ">Aide<" in client.get("/").get_data(as_text=True)
    site = create_app({"TESTING": True}).test_client()
    assert "POST /api/analyse" in site.get("/aide").get_data(as_text=True)


def test_liens_externes_ouverts_hors_de_la_fenetre():
    """Dans la fenêtre, seuls les liens target=_blank partent vers le navigateur (pywebview)."""
    for g in (RACINE / "adremedy" / "web" / "templates").glob("*.html"):
        for lien in re.findall(r'<a [^>]*href="https?://[^"]*"[^>]*>', g.read_text(encoding="utf-8")):
            assert 'target="_blank"' in lien and "noopener" in lien, f"{g.name} : {lien}"


def test_serveur_local_et_autotest():
    serveur = bureau.ServeurLocal(JETON)
    assert serveur.adresse.startswith("http://127.0.0.1:") and serveur.port > 0
    assert serveur.adresse_entree.endswith(f"/demarrage?jeton={JETON}")
    serveur.arreter()
    assert bureau.autotest() == 0
    rapport = (bureau.dossier_donnees() / "autotest.txt").read_text(encoding="utf-8")
    assert f"ADRemedy {__version__} — autotest : RÉUSSI" in rapport


def test_instance_unique_hors_windows():
    if sys.platform != "win32":
        assert bureau.deja_ouverte() is False


def test_repli_navigateur_si_fenetre_impossible(monkeypatch):
    ouvertes, messages = [], []
    monkeypatch.setattr(bureau, "ouvrir_fenetre", lambda serveur, journal: False)
    monkeypatch.setattr(bureau.webbrowser, "open", lambda url: ouvertes.append(url))
    monkeypatch.setattr(bureau, "message", lambda texte, erreur=False: messages.append(texte))
    monkeypatch.setattr(bureau, "deja_ouverte", lambda: False)
    assert bureau.main([]) == 0
    assert len(ouvertes) == 1 and "/demarrage?jeton=" in ouvertes[0]
    assert "WebView2" in messages[0]


def test_fichiers_d_empaquetage():
    spec = (RACINE / "packaging" / "adremedy.spec").read_text(encoding="utf-8")
    for dossier in ('"data"', '"samples"', '"adremedy/templates"', '"adremedy/web/templates"', '"adremedy/web/static"'):
        assert dossier in spec, dossier
    assert "console=False" in spec and "upx=False" in spec
    iss = (RACINE / "packaging" / "ADRemedy.iss").read_bytes()
    assert iss.startswith(b"\xef\xbb\xbf") and b"\r\n" in iss          # Inno Setup : UTF-8 avec BOM
    texte = iss.decode("utf-8-sig")
    assert "PrivilegesRequired=lowest" in texte and "guide-utilisateur.pdf" in texte
    assert (RACINE / "docs" / "guides" / "guide-utilisateur.pdf").is_file()
    ico = (RACINE / "packaging" / "adremedy.ico").read_bytes()
    assert ico[:4] == b"\x00\x00\x01\x00" and int.from_bytes(ico[4:6], "little") >= 5   # plusieurs tailles
    exigences = (RACINE / "packaging" / "requirements-application.txt").read_text(encoding="utf-8")
    assert re.search(r"^pywebview==", exigences, re.M) and re.search(r"^pyinstaller==", exigences, re.M)
