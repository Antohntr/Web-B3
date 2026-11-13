"""Construit les documents Word et PDF à la charte ADRemedy à partir des sources Markdown.

    python tools/documents/generer_documents.py docs/sources/comptes-rendus/jalon-01-parser.md docs/comptes-rendus/jalon-01-parser.docx
    python tools/documents/generer_documents.py docs/sources/rapport-final.md docs/rapport-final.docx --sommaire

Prérequis (outil de maintenance, non nécessaire pour utiliser ADRemedy) : Node.js avec les
paquets npm « docx » et « marked », LibreOffice (conversion PDF) et Poppler (pdfinfo, pdftotext).
Le sommaire du rapport final est calculé en deux passes : un premier PDF donne la page de
chaque titre, puis le document est reconstruit avec ces numéros.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).parent
ENV = dict(os.environ, NODE_PATH=os.pathsep.join(filter(None, [os.environ.get("NODE_PATH", ""), subprocess.run(["npm", "root", "-g"], capture_output=True, text=True, shell=(os.name == "nt")).stdout.strip()])))
SOFFICE = os.environ.get("ADREMEDY_SOFFICE", "soffice")

def construire(md: Path, docx: Path, toc: Path | None = None):
    args = ["node", str(ICI / "construire_docx.js"), str(md), str(docx)] + ([str(toc)] if toc else [])
    subprocess.run(args, check=True, env=ENV, capture_output=True)

def pdf(docx: Path) -> Path:
    commande = (["python3", SOFFICE] if SOFFICE.endswith(".py") else [SOFFICE])
    subprocess.run(commande + ["--headless", "--convert-to", "pdf", "--outdir", str(docx.parent), str(docx)],
                   check=True, capture_output=True, timeout=180)
    return docx.with_suffix(".pdf")

def titres(md: Path):
    out = []
    for l in md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(##|###) (.+)$", l)
        if m:
            out.append({"niveau": 1 if m.group(1) == "##" else 2, "texte": m.group(2).replace("**", "").replace("`", "")})
    return out

def pages_titres(pdf_: Path, entrees, premiere_page_corps):
    nb = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf_)], capture_output=True, text=True).stdout).group(1))
    textes = [subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", str(pdf_), "-"], capture_output=True, text=True).stdout
              for p in range(1, nb + 1)]
    norm = lambda t: re.sub(r"\s+", " ", t).strip()
    page = premiere_page_corps
    for e in entrees:
        cible = norm(e["texte"])[:40]
        for p in range(page, nb + 1):
            if cible in norm(textes[p - 1]):
                e["page"] = p; page = p; break
        else:
            e["page"] = page
    return entrees

def document(md: Path, sortie_docx: Path, avec_sommaire=False):
    tmp = Path(tempfile.mkdtemp(prefix="adremedy_doc_"))
    if avec_sommaire:
        entrees = [dict(e, page=0) for e in titres(md)]
        toc = tmp / "toc.json"; toc.write_text(json.dumps({"entries": entrees}), encoding="utf-8")
        brouillon = tmp / sortie_docx.name
        construire(md, brouillon, toc)
        p = pdf(brouillon)
        # page de garde (1) + sommaire : le corps commence après
        txt1 = [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), str(p), "-"], capture_output=True, text=True).stdout for i in range(1, 6)]
        debut = next(i for i, t in enumerate(txt1, 1) if i > 2 and "Sommaire" not in t)
        entrees = pages_titres(p, entrees, debut)
        toc.write_text(json.dumps({"entries": entrees}), encoding="utf-8")
        construire(md, sortie_docx, toc)
    else:
        construire(md, sortie_docx)
    return pdf(sortie_docx)

if __name__ == "__main__":
    md, sortie = Path(sys.argv[1]), Path(sys.argv[2])
    print(document(md, sortie, avec_sommaire="--sommaire" in sys.argv))
