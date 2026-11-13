# Site de téléchargement ADRemedy

Site vitrine statique, sans dépendance ni étape de compilation.

## Prévisualiser

Ouvrir `index.html` dans un navigateur. Le bouton de téléchargement récupère
directement l’installateur `../dist/ADRemedy-0.5.0-installation.exe`.

## Publier

Publier le dossier `site-telechargement/` en conservant les dossiers frères
`dist/` et `docs/`, afin que les liens relatifs vers l’installateur et le guide
utilisateur restent valides. Si les fichiers sont hébergés séparément, mettre à
jour leurs liens dans `index.html`.

Avant publication, construire l’installateur correspondant à la version affichée
sur le site et vérifier que le fichier indiqué existe dans `dist/`.
