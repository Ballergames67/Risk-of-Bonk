# Paket 98d: Stadthäuser der Ebenen 2 und 4, berichtigt (Brille)

**Ersetzt Paket 98 und 98b. Für `b2_horizont.bin` gilt inzwischen die neuere Fassung aus `stages/98e-eisburg-ferne/`.** Dort hatte mein Messwerkzeug die Stoffe beidseitig gezeichnet, das Spiel zeichnet sie einseitig. Deshalb fehlten in der Ferne Flächen, zum Beispiel die Dachterrasse von `B4_HausA`. Hier ist alles einseitig neu gerechnet und verglichen.

Verglichen wird mit dem Stand **vor** Paket 98 und 98b, im Folgenden „alt".

![b4](Bilder-b4.jpg)

![b4d](Bilder-b4d.jpg)

![b2](Bilder-b2.jpg)

![b2d](Bilder-b2d.jpg)

Je Dreiergruppe: volles Modell, alt (beschriftet „main"), neu, gezeichnet wie im Spiel. Gezeigt sind die Blickrichtungen, in denen die neue Fassung am schlechtesten abschneidet.

## Was anders ist

Dreiecke je Bauteil. „Abweichung" ist der Unterschied zum vollen Modell in der nahen Fernstufe, kleiner ist besser.

### Wüstenstadt, Häuser (`b4`, Ebene 4)

| Bauteil | alt | neu ab 75 m | neu ab 130 m | Abweichung alt | Abweichung neu |
|---|---:|---:|---:|---:|---:|
| `B4_Basar` | 1485 | 1409 | 1142 | 245 | 150 |
| `B4_Boot` | 299 | 264 | 264 | 110 | 78 |
| `B4_HausA` | 1268 | 965 | 649 | 61 | 36 |
| `B4_HausB` | 1342 | 1342 | 1342 | 56 | 42 |
| `B4_HausC` | 1470 | 1351 | 1200 | 47 | 34 |
| `B4_HausD` | 1317 | 985 | 985 | 52 | 35 |
| `B4_Springbrunnen` | 526 | 506 | 464 | 28 | 14 |
| `B4_Stand` | 318 | 309 | 309 | 230 | 134 |
| `B4_Zelt` | 1177 | 1171 | 1171 | 85 | 21 |

### Wüstenstadt, Türme und Mauern (`b4d`, Ebene 4)

| Bauteil | alt | neu ab 75 m | neu ab 130 m | Abweichung alt | Abweichung neu |
|---|---:|---:|---:|---:|---:|
| `B4_Aquaedukt` | 560 | 557 | 557 | 53 | 28 |
| `B4_Mauer` | 461 | 460 | 460 | 68 | 37 |
| `B4_MauerBruch` | 338 | 308 | 226 | 52 | 31 |
| `B4_Pavillon` | 1145 | 1144 | 1144 | 134 | 46 |
| `B4_Schoepfrad` | 216 | 207 | 207 | 27 | 10 |
| `B4_Sonnenturm` | 2597 | 2595 | 1690 | 56 | 23 |
| `B4_Tor` | 2587 | 2304 | 2304 | 43 | 29 |
| `B4_Wasserturm` | 699 | 699 | 699 | 44 | 32 |

### Eisstadt, Burg (`b2`, Ebene 2)

| Bauteil | alt | neu ab 85 m | neu ab 135 m | Abweichung alt | Abweichung neu |
|---|---:|---:|---:|---:|---:|
| `B2_TurmB` | 1231 | 1196 | 953 | 70 | 44 |

### Eisstadt, Häuser (`b2d`, Ebene 2)

| Bauteil | alt | neu ab 85 m | neu ab 135 m | Abweichung alt | Abweichung neu |
|---|---:|---:|---:|---:|---:|
| `B2_HausB` | 1176 | 937 | 847 | 46 | 23 |
| `B2_HausC` | 839 | 498 | 498 | 57 | 31 |
| `B2_HausD` | 1434 | 1387 | 994 | 54 | 25 |

Alle nicht genannten Bauteile dieser Dateien sind wieder Wert für Wert wie vor Paket 98 und 98b. Darunter sind `B4_Wachturm`, `B4_Platz` und `B2_TurmC`, weil keine leichtere Liste gut genug war, außerdem `B2_Kapelle` (neue Liste hatte ein Loch im Giebel) und `B2_HausA` (neue Liste hatte Schlitze zwischen den Balken). Nicht neu gerechnet sind die übrigen Türme, Mauern und Kleinteile der Eisstadt.

## Einbauen

Diese Dateien in `v2/assets/bauten/` ersetzen (ungepackt): `b4_horizont.bin`, `b4d_horizont.bin`, `b2_horizont.bin`, `b2d_horizont.bin`. Die fünfte Grenze 130 in `stadt4.js` bleibt. Kein Modell ist geändert.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen die Modelle: 0 Fehler. Keine Liste hat mehr Dreiecke als vorher.
- Aus 48 Richtungen (0, 9 und 18 Grad Höhe) einseitig gegen den alten Stand verglichen: im Mittel bei jedem Teil und jeder Stufe besser. Einzelne Richtungen haben kleine schlechtere Flecken, die auffälligsten zeigen die Bilder.
- Ebene 4 und Ebene 2 mit genau diesen vier Dateien, der Grenze 130 und den Modellen aus Paket 99 als Brillen-Fassung geladen: keine Fehlermeldung, keine fehlende Datei.
- Nicht geprüft: Last im Spiel (die Ersparnis ist kleiner als in Paket 98 und 98b angegeben), VR-Turbo, eine echte Quest.

## Werkzeuge

In `Quelle/`: `haus2.mjs` rechnet die Stufen am Bild, `ergaenze.mjs` füllt fehlende Stücke nach, `waehl2.mjs`, `fest.mjs` und `misch.mjs` wählen aus, `setz.mjs` schreibt die Datei, `rundum.mjs` vergleicht aus 48 Richtungen.
