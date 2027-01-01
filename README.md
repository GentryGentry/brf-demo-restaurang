# Demosajt: Solkällan

En exempelwebbplats från Danielsson & Gentry. Allt innehåll är påhittat, formulären skickar inget.

- Gatuköket Demogatans Kebab ligger i det egna repot `kebab`.
- Ren HTML, CSS och JavaScript utan byggsteg. `main` publiceras direkt av GitHub Pages på demo3.danielssongentry.se, så arbeta alltid i en gren.
- `skrollfilm.js` spelar 3D-filmen när man skrollar. Texterna i filmen ligger i `index.html` med `data-fran` och `data-till` (0 till 1 av skrollen).
- `film/` och `bilder/` är genererade. Ändra dem inte för hand.

## Göra om filmen

Skripten ligger i `verktyg/3d` och kräver Python med `bpy` (Blender), `opencv-python-headless`, `numpy` och `pillow`. De läser och skriver i `/tmp/k3d`, så kopiera dit dem först. `mat.py` innehåller råvarornas ytor (färg per punkt, fibrer, stekyta, såser).

    python bord.py allt      # restaurangen, cirka 3 timmar på fyra kärnor
    python koda.py bord .

`bord-vag.json` styr hur skrollen översätts till filmtid.
