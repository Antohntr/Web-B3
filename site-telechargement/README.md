# Site de téléchargement ADRemedy

Site vitrine statique (HTML, CSS, JavaScript), sans dépendance ni compilation.
Tout ce qu'il affiche est dans ce dossier (`assets/`), sauf l'installateur.

## Où est l'installateur ?

Le bouton « Télécharger » pointe vers la **Release GitHub** de la version :
`https://github.com/Antohntr/Web-B3/releases/download/v0.6.0/ADRemedy-0.6.0-installation.exe`

L'installateur n'est pas dans Git (`dist/` est exclu par le `.gitignore`) :
il est déposé à la main dans la Release.

## Publication

Le site est publié sur **GitHub Pages** par `.github/workflows/site.yml`, à chaque
`git push` qui modifie ce dossier : https://antohntr.github.io/Web-B3/

## Nouvelle version

1. Construire l'installateur (`packaging\Construire-Application.ps1`).
2. Créer une Release GitHub `vX.Y.Z` et y joindre `dist\ADRemedy-X.Y.Z-installation.exe`.
3. Remplacer `0.6.0` par `X.Y.Z` dans `index.html` (liens, versions, taille).
4. Commit + push : GitHub Pages republie le site automatiquement.
