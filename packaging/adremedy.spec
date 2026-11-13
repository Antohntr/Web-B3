# -*- mode: python ; coding: utf-8 -*-
# Construction de l'application Windows ADRemedy (PyInstaller 6).
#   pyinstaller --noconfirm --clean packaging\adremedy.spec
# Résultat : dist\ADRemedy\ADRemedy.exe (dossier complet, sans installation de Python).
# Le mode « dossier » (onedir) est préféré au fichier unique : démarrage plus rapide et
# moins de faux positifs des antivirus (pas d'extraction dans le dossier temporaire).
import re
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

RACINE = Path(SPECPATH).parent
VERSION = re.search(r'__version__ = "([^"]+)"', (RACINE / "adremedy" / "__init__.py").read_text(encoding="utf-8")).group(1)

donnees = [
    (str(RACINE / "data"), "data"),                                         # catalogue, 187 fiches, paramètres
    (str(RACINE / "samples"), "samples"),                                   # rapport de démonstration
    (str(RACINE / "adremedy" / "templates"), "adremedy/templates"),         # modèles PowerShell
    (str(RACINE / "adremedy" / "web" / "templates"), "adremedy/web/templates"),
    (str(RACINE / "adremedy" / "web" / "static"), "adremedy/web/static"),
] + collect_data_files("reportlab") + collect_data_files("webview")   # webview : DLL WebView2

# Sous Windows, la fenêtre utilise le moteur Edge (WebView2) piloté par .NET (pythonnet).
modules_caches = collect_submodules("adremedy") + ["waitress"]
if sys.platform == "win32":
    for paquet in ("pythonnet", "clr_loader"):
        donnees += collect_data_files(paquet)              # Python.Runtime.dll, chargeur .NET
    modules_caches += ["clr", "webview.platforms.winforms", "webview.platforms.edgechromium"]

a = Analysis(
    [str(RACINE / "packaging" / "lanceur.py")],
    pathex=[str(RACINE)],
    datas=donnees,
    hiddenimports=modules_caches,
    excludes=["tkinter", "pytest", "PyQt5", "PyQt6", "PySide2", "PySide6", "gi"],
    noarchive=False,
)
pyz = PYZ(a.pure)

# Informations de version visibles dans Propriétés > Détails de l'exécutable.
nombres = tuple(int(x) for x in (VERSION.split(".") + ["0", "0", "0"])[:4])
version_info = None
try:
    from PyInstaller.utils.win32.versioninfo import (FixedFileInfo, StringFileInfo, StringStruct, StringTable,
                                                     VarFileInfo, VarStruct, VSVersionInfo)
    version_info = VSVersionInfo(
        ffi=FixedFileInfo(filevers=nombres, prodvers=nombres),
        kids=[
            StringFileInfo([StringTable("040C04B0", [
                StringStruct("CompanyName", "Projet étudiant — Oteria Cyber School"),
                StringStruct("FileDescription", "ADRemedy — plan de remédiation Active Directory"),
                StringStruct("FileVersion", VERSION),
                StringStruct("InternalName", "ADRemedy"),
                StringStruct("LegalCopyright", "Règles de référence : PingCastle (licence Non-Profit OSL)"),
                StringStruct("OriginalFilename", "ADRemedy.exe"),
                StringStruct("ProductName", "ADRemedy"),
                StringStruct("ProductVersion", VERSION),
            ])]),
            VarFileInfo([VarStruct("Translation", [0x040C, 1200])]),
        ],
    )
except ImportError:
    pass

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="ADRemedy",
    icon=str(RACINE / "packaging" / "adremedy.ico"),
    version=version_info,
    console=False,          # application fenêtrée : pas de console noire
    upx=False,              # la compression UPX déclenche souvent les antivirus
    disable_windowed_traceback=False,
)
coll = COLLECT(exe, a.binaries, a.datas, name="ADRemedy", upx=False)
