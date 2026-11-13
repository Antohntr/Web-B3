// Génère un document Word à la charte ADRemedy à partir d'un fichier Markdown.
// Usage : node build.js source.md sortie.docx [toc.json]
//   toc.json : {"entries": [{"niveau":1,"texte":"...","page":3}, ...]} (sommaire statique)
const fs = require("fs");
const path = require("path");
const { marked } = require("marked");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, Header, Footer,
  AlignmentType, BorderStyle, WidthType, ShadingType, LevelFormat, PageNumber, TabStopType,
  TabStopPosition, VerticalAlign, ExternalHyperlink, PageBreak, HeadingLevel, TableLayoutType,
} = require("docx");

const [, , SOURCE, SORTIE, TOC_JSON] = process.argv;
const BASE = path.dirname(SOURCE);

// --- Charte graphique --------------------------------------------------------------
const C = {
  encre: "16202E", accent: "1D4ED8", texte: "1F2937", gris: "5B6472", clair: "F3F5F8",
  pale: "E8EEFC", bordure: "D5DAE1", blanc: "FFFFFF", attention: "FFF7E6", ambre: "B45309",
};
const POLICE = "Calibri";
const MONO = "Consolas";
const LARGEUR = 9638;            // A4 (11906) - marges 2 cm x 2
const PX_MAX = 642;              // largeur utile en pixels (96 ppp)

// --- Lecture du Markdown : titre, métadonnées, corps ---------------------------------
const brut = fs.readFileSync(SOURCE, "utf8").replace(/\r\n/g, "\n");
const lignes = brut.split("\n");
const titreH1 = lignes.find((l) => l.startsWith("# ")).slice(2).trim();
const separateur = lignes.findIndex((l) => l.trim() === "---");
const meta = {};
for (const l of lignes.slice(0, separateur)) {
  const m = l.match(/^\*\*(.+?) :\*\*\s*(.*)$/);
  if (m) meta[m[1].trim()] = m[2].trim();
}
const corps = lignes.slice(separateur + 1).join("\n");

let type, titre, sousTitre;
const mCr = titreH1.match(/^Compte rendu — (Jalon \d+) : (.+)$/);
if (mCr) {
  type = `Compte rendu · ${mCr[1]}`;
  titre = mCr[2].charAt(0).toUpperCase() + mCr[2].slice(1);
  sousTitre = meta["Projet"] || "";
} else {
  type = titreH1.split(" — ")[0];
  titre = meta["Sous-titre"] || titreH1.split(" — ")[1] || titreH1;
  sousTitre = meta["Sous-titre"] ? "" : meta["Projet"] || "";
}
const titreCourt = mCr ? `Compte rendu — ${mCr[1]}` : type;

// --- Outils ---------------------------------------------------------------------------
const ENTITES = { "&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&#39;": "'", "&#x27;": "'" };
const decoder = (t) => t.replace(/&(amp|lt|gt|quot|#39|#x27);/g, (e) => ENTITES[e]);
const nettoyer = (t) => decoder(t).replace(/[✅❌⏳]️?\s?/g, "");

function inline(tokens, base = {}) {
  const runs = [];
  for (const t of tokens || []) {
    switch (t.type) {
      case "strong": runs.push(...inline(t.tokens, { ...base, bold: true })); break;
      case "em": runs.push(...inline(t.tokens, { ...base, italics: true })); break;
      case "codespan":
        runs.push(new TextRun({ ...base, text: nettoyer(t.text), font: MONO, size: Math.round((base.size || 21) * 0.9),
          color: base.color || C.encre, shading: base.surFond ? undefined : { type: ShadingType.CLEAR, color: "auto", fill: C.clair } }));
        break;
      case "link":
        runs.push(new ExternalHyperlink({ link: t.href, children: inline(t.tokens, { ...base, color: C.accent, underline: {} }) }));
        break;
      case "br": runs.push(new TextRun({ ...base, text: "", break: 1 })); break;
      case "text":
        if (t.tokens) runs.push(...inline(t.tokens, base));
        else runs.push(new TextRun({ ...base, text: nettoyer(t.text) }));
        break;
      case "escape": runs.push(new TextRun({ ...base, text: nettoyer(t.text) })); break;
      case "del": runs.push(...inline(t.tokens, { ...base, strike: true })); break;
      default: runs.push(new TextRun({ ...base, text: nettoyer(t.raw || t.text || "") }));
    }
  }
  return runs;
}
const texteBrut = (tokens) => (tokens || []).map((t) => (t.tokens ? texteBrut(t.tokens) : nettoyer(t.text || ""))).join("");

function para(runs, opts = {}) {
  return new Paragraph({ children: runs, spacing: { after: 120, line: 276 }, ...opts });
}

// --- Tableaux ---------------------------------------------------------------------------
const bord = (couleur = C.bordure, taille = 4) => ({ style: BorderStyle.SINGLE, size: taille, color: couleur });

function largeurs(table) {
  const n = table.header.length;
  const poids = [], minimum = [];
  for (let i = 0; i < n; i++) {
    const textes = [table.header[i], ...table.rows.map((r) => r[i])].map((c) => texteBrut(c.tokens));
    const moyen = textes.reduce((s, t) => s + Math.min(t.length, 60), 0) / textes.length;
    const motMax = Math.max(...textes.map((t) => Math.max(...t.split(/\s+/).map((m) => m.length))));
    poids.push(Math.max(moyen, 6));
    minimum.push(Math.min(motMax, 26) * 105 + 260);   // un mot ne doit jamais être coupé
  }
  const total = poids.reduce((a, b) => a + b, 0);
  let l = poids.map((p, i) => Math.max(minimum[i], Math.round((p / total) * LARGEUR)));
  for (let tour = 0; tour < 20 && l.reduce((a, b) => a + b, 0) > LARGEUR; tour++) {
    const exces = l.reduce((a, b) => a + b, 0) - LARGEUR;
    const marge = l.map((x, i) => Math.max(0, x - minimum[i]));
    const totalMarge = marge.reduce((a, b) => a + b, 0) || 1;
    l = l.map((x, i) => Math.round(x - (exces * marge[i]) / totalMarge));
    if (totalMarge <= 1) break;
  }
  const s = l.reduce((a, b) => a + b, 0);
  if (s !== LARGEUR) l = l.map((x) => Math.round((x * LARGEUR) / s));
  l[l.length - 1] += LARGEUR - l.reduce((a, b) => a + b, 0);
  return l;
}

function tableau(table) {
  const cols = largeurs(table);
  const cellule = (cell, i, enTete, impaire) => new TableCell({
    width: { size: cols[i], type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, color: "auto", fill: enTete ? C.encre : impaire ? C.clair : C.blanc },
    margins: { top: 70, bottom: 70, left: 110, right: 110 },
    verticalAlign: VerticalAlign.CENTER,
    borders: { top: bord(enTete ? C.encre : C.bordure), bottom: bord(enTete ? C.encre : C.bordure),
      left: bord(enTete ? C.encre : C.bordure), right: bord(enTete ? C.encre : C.bordure) },
    children: [new Paragraph({
      spacing: { after: 0, line: 252 },
      alignment: table.align[i] === "center" ? AlignmentType.CENTER : table.align[i] === "right" ? AlignmentType.RIGHT : AlignmentType.LEFT,
      children: inline(cell.tokens, enTete ? { bold: true, color: C.blanc, size: 18, surFond: true } : { size: 18, color: C.texte }),
    })],
  });
  const lignesT = [new TableRow({ tableHeader: true, cantSplit: true, children: table.header.map((c, i) => cellule(c, i, true)) })];
  table.rows.forEach((r, j) => lignesT.push(new TableRow({ cantSplit: true, children: r.map((c, i) => cellule(c, i, false, j % 2 === 1)) })));
  return [new Table({ width: { size: LARGEUR, type: WidthType.DXA }, columnWidths: cols, layout: TableLayoutType.FIXED, rows: lignesT }),
    new Paragraph({ spacing: { after: 120 }, children: [] })];
}

// --- Images -----------------------------------------------------------------------------
let numFigure = 0;
function image(href, legende) {
  const fichier = path.resolve(BASE, href);
  const data = fs.readFileSync(fichier);
  const w = data.readUInt32BE(16), h = data.readUInt32BE(20);
  let largeur = Math.min(PX_MAX, w);
  let hauteur = Math.round((largeur * h) / w);
  const HMAX = 560;
  if (hauteur > HMAX) { hauteur = HMAX; largeur = Math.round((HMAX * w) / h); }
  numFigure += 1;
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 60 },
      children: [new ImageRun({ type: "png", data, transformation: { width: largeur, height: hauteur },
        altText: { title: `Figure ${numFigure}`, description: legende, name: path.basename(href) } })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 220 },
      children: [new TextRun({ text: `Figure ${numFigure} — `, bold: true, size: 17, color: C.gris }),
        new TextRun({ text: legende, italics: true, size: 17, color: C.gris })] }),
  ];
}

// --- Blocs ------------------------------------------------------------------------------
let instanceListe = 0;
function blocs(tokens, ctx = {}) {
  const out = [];
  for (const t of tokens) {
    switch (t.type) {
      case "heading": {
        if (t.depth === 1) break;
        const niveaux = { 2: HeadingLevel.HEADING_1, 3: HeadingLevel.HEADING_2, 4: HeadingLevel.HEADING_3 };
        out.push(new Paragraph({ heading: niveaux[t.depth] || HeadingLevel.HEADING_3, children: inline(t.tokens),
          pageBreakBefore: !!(ctx.sautSections && t.depth === 2) }));
        break;
      }
      case "paragraph": {
        const seul = t.tokens.length === 1 && t.tokens[0].type === "image";
        if (seul) { out.push(...image(t.tokens[0].href, nettoyer(t.tokens[0].text))); break; }
        out.push(para(inline(t.tokens, { size: 21, color: C.texte })));
        break;
      }
      case "table": out.push(...tableau(t)); break;
      case "list": {
        instanceListe += 1;
        const inst = instanceListe;
        t.items.forEach((item) => {
          const enfants = item.tokens.filter((x) => x.type !== "list");
          const runs = enfants.flatMap((x) => (x.type === "text" || x.type === "paragraph" ? inline(x.tokens || [x], { size: 21, color: C.texte }) : []));
          out.push(new Paragraph({ children: runs, spacing: { after: 60, line: 276 },
            numbering: { reference: t.ordered ? "numeros" : "puces", level: ctx.niveau || 0, instance: t.ordered ? inst : undefined } }));
          item.tokens.filter((x) => x.type === "list").forEach((sous) => out.push(...blocs([sous], { ...ctx, niveau: (ctx.niveau || 0) + 1 })));
        });
        out.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
        break;
      }
      case "code": {
        const lignesCode = t.text.split("\n");
        // Taille adaptée pour qu'aucune ligne ne soit coupée (Consolas : 0,55 em par caractère, 470 pt utiles).
        const plusLongue = Math.max(...lignesCode.map((l) => l.length), 1);
        const tailleCode = Math.max(12, Math.min(16, Math.floor((2 * 470) / (0.55 * (plusLongue + 3)))));
        lignesCode.forEach((l, i) => out.push(new Paragraph({
          spacing: { before: i === 0 ? 60 : 0, after: i === lignesCode.length - 1 ? 180 : 0, line: 240 },
          shading: { type: ShadingType.CLEAR, color: "auto", fill: C.clair },
          border: { left: { style: BorderStyle.SINGLE, size: 18, color: C.accent, space: 8 } },
          indent: { left: 160, right: 80 },
          keepLines: true, keepNext: i < lignesCode.length - 1,
          children: [new TextRun({ text: l.length ? l : " ", font: MONO, size: tailleCode, color: C.encre })],
        })));
        break;
      }
      case "blockquote": {
        const sous = t.tokens.filter((x) => x.type === "paragraph");
        sous.forEach((p) => out.push(new Paragraph({
          spacing: { after: 120, line: 276 },
          shading: { type: ShadingType.CLEAR, color: "auto", fill: C.pale },
          border: { left: { style: BorderStyle.SINGLE, size: 24, color: C.accent, space: 10 } },
          indent: { left: 200, right: 120 },
          children: inline(p.tokens, { size: 20, color: C.encre }),
        })));
        break;
      }
      case "hr": out.push(new Paragraph({ border: { bottom: bord(C.bordure, 6) }, spacing: { after: 200 }, children: [] })); break;
      case "space": break;
      default: if (t.text) out.push(para([new TextRun({ text: nettoyer(t.text), size: 21 })]));
    }
  }
  return out;
}

// --- Page de garde ------------------------------------------------------------------------
function garde() {
  const bandeau = new Table({
    width: { size: LARGEUR, type: WidthType.DXA }, columnWidths: [LARGEUR], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ children: [new TableCell({
      width: { size: LARGEUR, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, color: "auto", fill: C.encre },
      borders: { top: bord(C.encre), bottom: bord(C.encre), left: bord(C.encre), right: bord(C.encre) },
      margins: { top: 420, bottom: 420, left: 440, right: 440 },
      children: [
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: "ADRemedy", bold: true, size: 56, color: C.blanc })] }),
        new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: "Générateur de plan de remédiation Active Directory", size: 24, color: "C9D3E3" })] }),
      ] })] })],
  });
  const ligneMeta = (cle, valeur) => new TableRow({ children: [
    new TableCell({ width: { size: 2600, type: WidthType.DXA }, margins: { top: 90, bottom: 90, left: 0, right: 120 },
      borders: { top: bord(C.blanc, 0), left: bord(C.blanc, 0), right: bord(C.blanc, 0), bottom: bord(C.bordure) },
      children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: cle.toUpperCase(), size: 16, bold: true, color: C.gris, characterSpacing: 20 })] })] }),
    new TableCell({ width: { size: LARGEUR - 2600, type: WidthType.DXA }, margins: { top: 90, bottom: 90, left: 120, right: 0 },
      borders: { top: bord(C.blanc, 0), left: bord(C.blanc, 0), right: bord(C.blanc, 0), bottom: bord(C.bordure) },
      children: [new Paragraph({ spacing: { after: 0 }, children: inline(marked.lexer(valeur)[0]?.tokens || [], { size: 21, color: C.texte }) })] }),
  ] });
  const champs = [];
  const ajout = (cle, valeur) => valeur && champs.push(ligneMeta(cle, valeur));
  ajout("Projet", "ADRemedy — Générateur de plan de remédiation Active Directory");
  ajout("Auteur", meta["Auteur"] || "Antoine");
  ajout("Formation", meta["Formation"] || "Expert en cybersécurité — Oteria Cyber School (alternance)");
  ajout("Date", meta["Date"]);
  ajout("Mise à jour", meta["Mise à jour"]);
  ajout("Statut", meta["Statut"]);
  ajout("Version", meta["Version"]);
  return [
    bandeau,
    new Paragraph({ spacing: { before: 1400, after: 160 }, children: [new TextRun({ text: type.toUpperCase(), bold: true, size: 22, color: C.accent, characterSpacing: 40 })] }),
    new Paragraph({ spacing: { after: 200 }, children: [new TextRun({ text: titre, bold: true, size: 60, color: C.encre })] }),
    sousTitre ? new Paragraph({ spacing: { after: 300 }, children: [new TextRun({ text: sousTitre, size: 26, color: C.gris })] }) : null,
    new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 24, color: C.accent, space: 1 } }, spacing: { after: 600 }, indent: { right: LARGEUR - 1700 }, children: [] }),
    new Table({ width: { size: LARGEUR, type: WidthType.DXA }, columnWidths: [2600, LARGEUR - 2600], layout: TableLayoutType.FIXED, rows: champs }),
  ].filter(Boolean);
}

// --- Sommaire statique (pages calculées par un premier rendu) ---------------------------
function sommaire(entrees) {
  const out = [new Paragraph({ spacing: { after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.accent, space: 4 } },
    children: [new TextRun({ text: "Sommaire", bold: true, size: 34, color: C.encre })] })];
  for (const e of entrees) {
    const n1 = e.niveau === 1;
    out.push(new Paragraph({
      spacing: { before: n1 ? 100 : 0, after: n1 ? 40 : 20 },
      indent: { left: n1 ? 0 : 400 },
      tabStops: [{ type: TabStopType.RIGHT, position: LARGEUR, leader: "dot" }],
      children: [new TextRun({ text: e.texte, bold: n1, size: n1 ? 21 : 19, color: n1 ? C.encre : C.texte }),
        new TextRun({ text: `\t${e.page}`, bold: n1, size: n1 ? 21 : 19, color: n1 ? C.encre : C.gris })],
    }));
  }
  return out;
}

// --- Assemblage -----------------------------------------------------------------------------
const tokens = marked.lexer(corps);
const toc = TOC_JSON ? JSON.parse(fs.readFileSync(TOC_JSON, "utf8")).entries : null;
const contenu = blocs(tokens, { sautSections: false });

const enTete = new Header({ children: [new Paragraph({
  tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
  border: { bottom: bord(C.bordure, 6) }, spacing: { after: 0 },
  children: [new TextRun({ text: "ADRemedy", bold: true, size: 17, color: C.encre }),
    new TextRun({ text: `\t${titreCourt}`, size: 17, color: C.gris })] })] });
const piedPage = new Footer({ children: [new Paragraph({
  style: "PiedDePage",
  tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }], spacing: { before: 0 },
  children: [new TextRun({ text: "Oteria Cyber School · Expert en cybersécurité · 2026", size: 16, color: C.gris }),
    new TextRun({ text: "\tPage ", size: 16, color: C.gris }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: C.gris }),
    new TextRun({ text: " / ", size: 16, color: C.gris }), new TextRun({ children: [PageNumber.TOTAL_PAGES], size: 16, color: C.gris })] })] });

const marges = { top: 1247, bottom: 1134, left: 1134, right: 1134, header: 567, footer: 567 };
const sections = [
  { properties: { page: { margin: marges } }, children: garde() },
];
if (toc) sections.push({ properties: { page: { margin: marges } }, headers: { default: enTete }, footers: { default: piedPage }, children: sommaire(toc) });
sections.push({ properties: { page: { margin: marges } }, headers: { default: enTete }, footers: { default: piedPage }, children: contenu });

const doc = new Document({
  creator: meta["Auteur"] || "Antoine",
  title: `${titreCourt} — ${titre}`,
  description: "ADRemedy — Générateur de plan de remédiation Active Directory",
  styles: {
    default: { document: { run: { font: POLICE, size: 21, color: C.texte } } },
    paragraphStyles: [
      { id: "PiedDePage", name: "Pied de page ADRemedy", basedOn: "Normal", run: { size: 16, color: C.gris, font: POLICE } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 32, bold: true, color: C.encre, font: POLICE },
        paragraph: { spacing: { before: 420, after: 160 }, keepNext: true, keepLines: true, outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.accent, space: 4 } } } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 26, bold: true, color: C.accent, font: POLICE },
        paragraph: { spacing: { before: 300, after: 100 }, keepNext: true, keepLines: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 22, bold: true, color: C.encre, font: POLICE },
        paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, keepLines: true, outlineLevel: 2 } },
    ],
  },
  numbering: { config: [
    { reference: "puces", levels: [0, 1, 2].map((niveau) => ({ level: niveau, format: LevelFormat.BULLET, text: niveau === 1 ? "–" : "•",
      alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360 + niveau * 360, hanging: 260 } }, run: { color: C.accent } } })) },
    { reference: "numeros", levels: [0, 1].map((niveau) => ({ level: niveau, format: LevelFormat.DECIMAL, text: `%${niveau + 1}.`,
      alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400 + niveau * 360, hanging: 300 } }, run: { bold: true, color: C.encre } } })) },
  ] },
  sections,
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(SORTIE, buf); console.log("écrit", SORTIE); });
