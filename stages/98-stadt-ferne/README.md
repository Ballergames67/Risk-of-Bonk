# Paket 98: Stadthäuser der Ebene 4 in der Ferne

> **Überholt, bitte nicht einbauen.** `b4_horizont.bin` und `b4d_horizont.bin` aus diesem Paket lassen im Spiel Flächen aus: Das Messwerkzeug hatte die Stoffe beidseitig gezeichnet, das Spiel zeichnet sie einseitig. Die Dateien sind hier entfernt, berichtigte Fassungen kommen in `stages/98d-stadt-berichtigt/`. Zahlen, Bilder und die Aussagen zur Bildtreue unten gelten nicht mehr.

![75 m und 130 m, main und neu](Bilder-b4.jpg)
![Türme, Mauern, Tor](Bilder-b4d.jpg)

Nur Daten, kein Code. Gerechnet gegen main `994308e`, also mit den verschobenen Ecken in `b4`.

## Was anders ist

- **Neue Stufe ab 130 m:** Jeder Eintrag hat jetzt ein zweites Listenpaar, wie bei Ebene 1 in Paket 90a. Häuser liegen bei 515 bis 797 Dreiecken statt 1.270 bis 1.470.
- **Die Stufe ab 75 m ist ebenfalls neu,** wo sie besser wurde: weniger Dreiecke und näher am vollen Modell. Beim Basar halbiert sich die Bildabweichung, bei Stand und Zelt ist sie noch ein Drittel.
- **`B4_Taubenturm`** hatte keinen Horizonteintrag und zeigte in der Ferne die Weitliste (899). Er hat jetzt beide Stufen.

| Bau | main ab 75 m | neu ab 75 m | neu ab 130 m |
|---|---|---|---|
| `B4_Basar` | 1.485 | 1.334 | 906 |
| `B4_Boot` | 299 | 230 | 236 |
| `B4_HausA` | 1.268 | 984 | 515 |
| `B4_HausB` | 1.342 | 981 | 797 |
| `B4_HausC` | 1.470 | 1.180 | 566 |
| `B4_HausD` | 1.317 | 971 | 566 |
| `B4_Springbrunnen` | 526 | 521 | 401 |
| `B4_Stand` | 318 | 314 | 262 |
| `B4_Zelt` | 1.177 | 695 | 638 |
| `B4_Aquaedukt` | 560 | 545 | 288 |
| `B4_MauerBruch` | 338 | 302 | 226 |
| `B4_Pavillon` | 1.145 | 639 | 463 |
| `B4_Platz` | 696 | unverändert | 618 |
| `B4_Schoepfrad` | 216 | 207 | 123 |
| `B4_Sonnenturm` | 2.597 | 1.887 | 927 |
| `B4_Tor` | 2.587 | 2.297 | 926 |
| `B4_Wachturm` | 1.543 | unverändert | 720 |
| `B4_Wasserturm` | 699 | 692 | 329 |
| `B4_Mauer` | 461 | 386 | 339 |
| `B4_Taubenturm` | 899 (Weitliste) | 697 | 432 |
| **Summe** | **20.943** | **17.101** | **10.278** |

Unverändert:

- `B4_Garten`: Die gröberen Listen zeigten Himmel durch die unteren Bögen.
- `B4_Palast`: Keine zweite Liste, er behält die Stufe von main.
- Pflaster, Laterne, Palmen und Rad.

## Einbauen

1. `bauten/b4_horizont.bin` und `bauten/b4d_horizont.bin` ersetzen (ungepackt). PC und Brille benutzen dieselben Dateien wie bisher.
2. In `stadt4.js:62` die fünfte Grenze einschalten: `[8, 21, 42, 75, 130]`.

Ohne Schritt 2 wirken nur die neuen Listen ab 75 m. Kein Modell ist geändert, die Kernquader bleiben.

`b1` und `b1d` haben gar keine Horizontlisten, dort gibt es deshalb nichts zu ergänzen.

## Gemessen

Dreiecke im Blickfeld der Brille, Ebene 4, 444 Blicke, mit fünfter Grenze:

| | main | neu |
|---|---|---|
| Boden, Mittel | 208.000 | 206.000 |
| Boden, schwerster Blick | 496.500 | 487.400 |
| Flug 14 m, Mittel | 227.900 | 225.600 |
| Flug 14 m, schwerster Blick | 541.500 | 531.700 |

Der Gewinn ist also klein: rund 1 % im Mittel, etwa 10.000 Dreiecke in den schwersten Blicken. Der größere Teil des Pakets ist das bessere Bild ab 75 m. Den Startblick selbst habe ich nicht einzeln gemessen.

Bild gegen volles Modell, 20 Bildpunkte je Grad, 16 Blickrichtungen: Ab 130 m liegen die neuen Listen bei den Häusern etwa so nah am Modell wie die jetzige Stufe ab 75 m, bei Zelt, Pavillon, Stand, Mauer und Basar deutlich näher. Etwas schlechter als die jetzige Stufe sind dort `B4_Wachturm` (Abweichung 23 statt 15) und `B4_HausC` (30 statt 24). Auf der Tafel fällt beides nicht auf.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen die Modelle geprüft: 0 Fehler.
- Ebene 4 geladen als Brillen-Fassung (nur Daten) und als VR-Turbo (mit fünfter Grenze): keine Fehlermeldung, keine fehlende Datei.
- Nicht geprüft: eine echte Quest.

## Werkzeuge

In `Quelle/`: `bauwahl.mjs` rechnet je Bau die Stufen (zusammenhängende Teile werden immer als Ganzes vergröbert oder weggelassen, damit keine Wand reißt), `setz.mjs` schreibt die Datei, `tafel.mjs` malt den Vergleich.
