# Paket 98b: Eisstadt der Ebene 2 in der Ferne

> **Überholt, bitte nicht einbauen.** `b2_horizont.bin` und `b2d_horizont.bin` aus diesem Paket lassen im Spiel Flächen aus: Das Messwerkzeug hatte die Stoffe beidseitig gezeichnet, das Spiel zeichnet sie einseitig. Die Dateien sind hier entfernt, berichtigte Fassungen kommen in `stages/98d-stadt-berichtigt/`. Zahlen, Bilder und die Aussagen zur Bildtreue unten gelten nicht mehr.

![Burg: voll, main, neu ab 85 m, neu ab 135 m](Bilder-b2.jpg)
![Häuser, Mühle, Felsen](Bilder-b2d.jpg)

Je Zeile von links: volles Modell, main, neu nah, neu fern (vergrößert), daneben dieselben vier von hinten in Brillengröße. Die Beschriftung nennt die Messentfernungen 75 und 130 m; im Spiel schalten die Stufen bei 85 und 135 m, also etwas später.

Nur Daten, kein Code. Gerechnet gegen main `994308e`. Paket 98 betrifft andere Dateien und stört nicht.

## Was anders ist

- **Stufe ab 85 m:** Auf main waren die Wände von Haus A bis D, `B2_MauerB` und `B2_Tor` grau verschmiert und zerrissen. Jetzt stimmen Wandfarbe, Fenster, Balken und Dach, mit weniger Dreiecken als vorher.
- **Neue Stufe ab 135 m:** Zweites Listenpaar in der `_horizont.bin`, wie in Paket 90a und 98.
- **Türme:** Beim Vergröbern zählt der Umriss dreifach, damit die Spitzdächer gerade bleiben.

| Bau | main ab 85 m | neu ab 85 m | neu ab 135 m |
|---|---|---|---|
| `B2_MauerA` | 867 | 841 | 412 |
| `B2_MauerB` | 555 | 437 | 350 |
| `B2_Tor` | 2.054 | 1.858 | 1.366 |
| `B2_TurmA` | 1.316 | 1.056 | 932 |
| `B2_TurmB` | 1.231 | 1.191 | 782 |
| `B2_TurmC` | 949 | 887 | 691 |
| `B2_Brunnen` | 206 | 170 | 170 |
| `B2_FelsA` | 1.567 | 1.301 | 618 |
| `B2_FelsB` | 1.840 | 1.735 | 669 |
| `B2_FelsC` | 1.545 | 1.142 | 618 |
| `B2_Fluegel` | 160 | 142 | 113 |
| `B2_HausA` | 1.197 | 958 | 566 |
| `B2_HausB` | 1.176 | 992 | 724 |
| `B2_HausC` | 839 | 595 | 473 |
| `B2_HausD` | 1.434 | 1.191 | 975 |
| `B2_Kapelle` | 855 | 752 | 463 |
| `B2_Muehle` | 3.299 | unverändert | 1.030 |
| `B2_Warte` | 960 | 668 | 471 |
| **Summe** | **22.050** | **19.215** | **11.423** |

`B2_Bergfried` und alle hier nicht genannten Teile sind unverändert.

## Einbauen

`bauten/b2_horizont.bin` und `bauten/b2d_horizont.bin` ersetzen (ungepackt). Sonst nichts: `world2.js:207` hat die fünf Grenzen `[7, 20, 42, 85, 135]` schon. Kein Modell ist geändert, die Kernquader bleiben.

## Gemessen

Dreiecke im Blickfeld der Brille, Ebene 2, 444 Blicke:

| | main | neu |
|---|---|---|
| Boden, Mittel | 181.500 | 181.000 |
| Boden, schwerster Blick | 311.300 | 311.100 |
| Flug 14 m, Mittel | 190.200 | 190.000 |
| Flug 14 m, schwerster Blick | 355.700 | 356.100 |

Bei der Last ändert sich also praktisch nichts, das liegt in der Schwankung bewegter Teile. Der Nutzen des Pakets ist das Bild: Aus 75 m gemessen liegt die Abweichung vom vollen Modell bei den Häusern bei etwa der Hälfte von main (Haus A 19 statt 30, B 15 statt 28, C 17 statt 32, D 16 statt 36). Ab 135 m sind die Häuser ebenfalls näher am Modell als main. Etwas ungenauer als main sind dort nach Messung `B2_Muehle` (15,6 statt 4,8, bei einem Drittel der Dreiecke), `B2_MauerA` und die drei Türme; auf der Tafel sehen die Türme trotzdem besser aus, weil Fenster und Mauerwerk stimmen.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen die Modelle: 0 Fehler.
- Ebene 2 geladen als Brillen-Fassung und als VR-Turbo: keine Fehlermeldung, keine fehlende Datei.
- Nicht geprüft: eine echte Quest.

## Bekannt

- Auf dem hinteren Schneedach von `B2_HausD` bleiben ein paar dunkle Bildpunkte, weniger als auf main.
- `B2_HausD` hat dort auch im vollen Modell eine einzelne graue Kachel (etwa 0,4 m, PC und Brille). Das steckt in `b2d.glb`, die ich nicht angefasst habe.

## Werkzeuge

In `Quelle/`: `haus2.mjs` rechnet die Stufen, `putz.mjs` und `flick.mjs` entfernen am Bild einzelne störende Dreiecke, `setz.mjs` schreibt die Datei, `tafel.mjs` malt den Vergleich.
