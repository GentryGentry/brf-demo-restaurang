# Demosajt: Solkällan

En exempelwebbplats från Danielsson & Gentry. Allt innehåll är påhittat, formulären skickar inget.

- Gatuköket Demogatans Kebab ligger i det egna repot `kebab`.
- Ren HTML, CSS och JavaScript utan byggsteg. `main` publiceras direkt av GitHub Pages på demo3.danielssongentry.se, så arbeta alltid i en gren.
- `skrollfilm.js` spelar 3D-filmen när man skrollar. Texterna i filmen ligger i `index.html` med `data-fran` och `data-till` (0 till 1 av skrollen).
- `film/` och `bilder/` är genererade. Ändra dem inte för hand.

## Ljuset på sidorna

`ljus.js` ritar fönsterljuset bakom texten (WebGL, inga bilder). `LJUS.satt({ sol, ljus })` ändrar det: `sol` 0 är natt och 1 midsommarkväll, `ljus` är stearinljuset. Startsidans reglage, menyns årstider och vald kväll i bokningen styr det.

## Göra om filmen

Filmen visar en tallrik: solen går ner genom fönstret, kameran sjunker till bordskanten och ett ljus tänds. Skripten ligger i `verktyg/3d` och kräver Python med `bpy` (Blender), `opencv-python-headless`, `numpy` och `pillow`. De läser och skriver i `/tmp/k3d`, så kopiera dit dem först.

    python sol.py allt       # cirka 1,5 timme på fyra kärnor, fortsätter där den slutade
    KVALITET=58 python koda.py sol .

`sol-vag.json` styr hur skrollen översätts till filmtid. `sol.py` hämtar material från `bord.py`, som är den äldre filmen med fyra rätter.

## Bokningen

Allt räknas ut i `script.js`, inget skickas. Nästa månads bord öppnar den första varje månad klockan 10 svensk tid. Vilka kvällar som är fulla är påhittat (`fullt`). Solnedgången räknas ut för Stockholm och stämmer på några minuter när.
