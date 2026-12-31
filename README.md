# Demosajter: Solkällan och Demogatans Kebab

Två exempelwebbplatser från Danielsson & Gentry. Allt innehåll är påhittat, formulären skickar inget.

- `/` är restaurangen Solkällan. `/gatukok/` är gatuköket Demogatans Kebab.
- Ren HTML, CSS och JavaScript utan byggsteg. `main` publiceras direkt av GitHub Pages på demo3.danielssongentry.se, så arbeta alltid i en gren.
- `skrollfilm.js` spelar 3D-filmen när man skrollar och används av båda. Texterna i filmen ligger i `index.html` med `data-fran` och `data-till` (0 till 1 av skrollen).
- `film/` och `bilder/` är genererade. Ändra dem inte för hand.

## Göra om filmerna

Skripten ligger i `verktyg/3d` och kräver Python med `bpy` (Blender), `opencv-python-headless`, `numpy` och `pillow`. De läser och skriver i `/tmp/k3d`, så kopiera dit dem först. `mat.py` innehåller råvarornas ytor (färg per punkt, fibrer, stekyta, såser).

    python bord.py allt      # restaurangen, cirka 3 timmar på fyra kärnor
    python kebab.py allt     # gatuköket, cirka 70 minuter
    python koda.py bord .
    python koda.py kebab gatukok

`bord-vag.json` och `kebab-vag.json` styr hur skrollen översätts till filmtid.
