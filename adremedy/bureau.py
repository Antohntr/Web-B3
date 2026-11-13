"""
Jalon 5 — Application Windows : ADRemedy dans sa propre fenêtre.

Au double-clic sur ADRemedy.exe :
  1. le site (adremedy.web) démarre en arrière-plan avec Waitress, sur 127.0.0.1 et un port
     libre tiré au hasard : il n'est jamais joignable depuis le réseau ;
  2. un jeton aléatoire est tiré : seule la fenêtre lancée ici peut utiliser ce serveur
     (voir _proteger_par_jeton dans adremedy/web/__init__.py) ;
  3. une fenêtre Windows native (pywebview, moteur Microsoft Edge WebView2) affiche le site ;
  4. à la fermeture de la fenêtre, le serveur s'arrête et les analyses en mémoire disparaissent.

Si le composant WebView2 est absent, ADRemedy s'ouvre dans le navigateur par défaut.

Lancement sans empaquetage :   python -m adremedy.bureau
Contrôle de l'exe construit :  ADRemedy.exe --autotest   (code de sortie 0 = fonctionnel)
"""
from __future__ import annotations

import argparse
import logging
import logging.handlers
import os
import secrets
import sys
import threading
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path
from typing import Optional

from . import __version__

TITRE = "ADRemedy"
LARGEUR, HAUTEUR = 1320, 880

# Textes de pywebview traduits en français.
LOCALISATION = {
    "global.quitConfirmation": "Voulez-vous vraiment quitter ADRemedy ?",
    "global.ok": "OK",
    "global.quit": "Quitter",
    "global.cancel": "Annuler",
    "global.saveFile": "Enregistrer le fichier",
    "windows.fileFilter.allFiles": "Tous les fichiers",
    "windows.fileFilter.otherFiles": "Autres fichiers",
}


# --- Dossiers et journal -------------------------------------------------------------------

def dossier_donnees() -> Path:
    """Données locales de l'application (journal technique, profil WebView2)."""
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
    dossier = Path(base) / "ADRemedy"
    dossier.mkdir(parents=True, exist_ok=True)
    return dossier


def configurer_journal() -> logging.Logger:
    """Journal technique (démarrage, erreurs) : jamais le contenu d'un rapport."""
    journal = logging.getLogger("adremedy")
    journal.setLevel(logging.INFO)
    gestionnaire = logging.handlers.RotatingFileHandler(dossier_donnees() / "adremedy.log", maxBytes=1_000_000,
                                                        backupCount=2, encoding="utf-8")
    gestionnaire.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s : %(message)s"))
    journal.addHandler(gestionnaire)
    logging.getLogger("waitress").addHandler(gestionnaire)
    return journal


# --- Boîtes de dialogue Windows (sans dépendance) ------------------------------------------

def message(texte: str, erreur: bool = False) -> None:
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, texte, TITRE, 0x10 if erreur else 0x40)
    else:
        print(texte, file=sys.stderr)


_mutex = None


def deja_ouverte() -> bool:
    """Une seule instance : un mutex Windows nommé, libéré automatiquement à la fermeture."""
    global _mutex
    if sys.platform != "win32":
        return False
    import ctypes
    _mutex = ctypes.windll.kernel32.CreateMutexW(None, False, "Local\\ADRemedy-application")
    return ctypes.windll.kernel32.GetLastError() == 183          # ERROR_ALREADY_EXISTS


# --- Serveur local ----------------------------------------------------------------------------

class ServeurLocal:
    """Waitress sur 127.0.0.1, port libre attribué par le système, dans un thread de fond."""

    def __init__(self, jeton: str):
        from waitress import create_server

        from .web import create_app
        self.jeton = jeton
        self.app = create_app({"MODE_APPLICATION": True, "JETON_APPLICATION": jeton})
        self.serveur = create_server(self.app, host="127.0.0.1", port=0, threads=4, ident=TITRE)
        self.port = int(self.serveur.effective_port)
        self.thread = threading.Thread(target=self.serveur.run, name="serveur-adremedy", daemon=True)

    @property
    def adresse(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    @property
    def adresse_entree(self) -> str:
        return f"{self.adresse}/demarrage?jeton={self.jeton}"

    def demarrer(self) -> "ServeurLocal":
        self.thread.start()
        return self

    def arreter(self) -> None:
        try:
            self.serveur.close()
        except Exception:                                    # arrêt de l'application : sans effet
            pass


# --- Contrôle de fonctionnement (exe construit) -------------------------------------------------

def autotest() -> int:
    """Vérifie que l'exécutable embarque tout le nécessaire : site, base de connaissances,
    rapport de démonstration, génération de scripts et de PDF. Code de sortie 0 = fonctionnel."""
    serveur = ServeurLocal(secrets.token_urlsafe(32)).demarrer()
    resultat = dossier_donnees() / "autotest.txt"
    lignes, ok = [], True
    try:
        refus = None
        try:
            urllib.request.urlopen(serveur.adresse + "/", timeout=10)
        except urllib.error.HTTPError as exc:
            refus = exc.code
        lignes.append(f"Accès sans jeton refusé (403) : {refus == 403}")
        ok &= refus == 403

        client = serveur.app.test_client()
        client.get("/demarrage?jeton=" + serveur.jeton)
        page = client.get("/").get_data(as_text=True)
        jeton_csrf = page.split('name="csrf" value="', 1)[1].split('"', 1)[0]
        etapes = [
            ("Analyse du rapport de démonstration", client.post("/analyser", data={"csrf": jeton_csrf, "demo": "1"}).status_code == 302),
            ("Synthèse", client.get("/synthese").status_code == 200),
            ("Fiche action et script", client.get("/action/1/script").data.startswith(b"\xef\xbb\xbf")),
            ("Export PDF", client.get("/export/plan.pdf").data.startswith(b"%PDF")),
            ("Archive ZIP des scripts", client.get("/export/scripts.zip").data.startswith(b"PK")),
            ("Base de connaissances (187 fiches)", client.get("/fiches").get_data(as_text=True).count('href="/fiches/') == 187),
        ]
        for libelle, reussi in etapes:
            lignes.append(f"{libelle} : {reussi}")
            ok &= reussi
    except Exception as exc:                                  # le rapport d'autotest doit toujours être écrit
        lignes.append(f"Erreur : {exc!r}")
        ok = False
    finally:
        serveur.arreter()
    lignes.insert(0, f"ADRemedy {__version__} — autotest : {'RÉUSSI' if ok else 'ÉCHEC'}")
    resultat.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print("\n".join(lignes))
    return 0 if ok else 1


# --- Fenêtre ---------------------------------------------------------------------------------------

def ouvrir_fenetre(serveur: ServeurLocal, journal: logging.Logger) -> bool:
    """Affiche le site dans une fenêtre native. Renvoie False si WebView2 est indisponible."""
    try:
        import webview
    except Exception:
        journal.exception("pywebview indisponible")
        return False
    webview.settings["ALLOW_DOWNLOADS"] = True                 # exports PDF, ZIP, scripts .ps1
    webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True  # documentation Microsoft, PingCastle…
    webview.create_window(TITRE, serveur.adresse_entree, width=LARGEUR, height=HAUTEUR, min_size=(960, 640),
                          text_select=True, background_color="#F5F6F8")
    try:
        webview.start(gui="edgechromium" if sys.platform == "win32" else None, private_mode=False,
                      storage_path=str(dossier_donnees() / "WebView2"), localization=LOCALISATION)
    except Exception:
        journal.exception("Ouverture de la fenêtre impossible")
        return False
    return True


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="ADRemedy", description="Application ADRemedy.")
    ap.add_argument("--autotest", action="store_true", help="vérifie le fonctionnement puis quitte")
    ap.add_argument("--navigateur", action="store_true", help="ouvre ADRemedy dans le navigateur par défaut")
    args = ap.parse_args(argv)

    journal = configurer_journal()
    if args.autotest:
        return autotest()
    if deja_ouverte():
        message("ADRemedy est déjà ouvert : utilisez la fenêtre existante (barre des tâches).")
        return 0

    serveur = ServeurLocal(secrets.token_urlsafe(32)).demarrer()
    journal.info("ADRemedy %s démarré sur %s", __version__, serveur.adresse)
    try:
        if args.navigateur or not ouvrir_fenetre(serveur, journal):
            webbrowser.open(serveur.adresse_entree)
            conseil = "" if args.navigateur else (
                "\n\nPour l'ouvrir dans sa propre fenêtre, installez le composant gratuit Microsoft Edge WebView2 "
                "(https://developer.microsoft.com/microsoft-edge/webview2/).")
            message("ADRemedy est ouvert dans votre navigateur.\n\n"
                    "Gardez ce message ouvert pendant l'utilisation : cliquer sur OK ferme ADRemedy." + conseil)
    finally:
        serveur.arreter()
        journal.info("ADRemedy fermé")
    return 0


if __name__ == "__main__":
    sys.exit(main())
