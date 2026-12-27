# Paket 96: Figuren der Ebene 1 leichter in der Ferne

![voll, ab 9 m, main ab 16 m, neu ab 16 m, neu ab 35 m, neu ab 55 m](Bilder.jpg)

Spalten im Bild: volles Netz, neu ab 9 m, **main ab 16 m**, **neu ab 16 m**, neu ab 35 m, neu ab 55 m. Alle Stufen sind hier gleich groß gezeichnet, im Spiel sind sie viel kleiner.

Nur die Brillen-Fassung ändert sich. Gerechnet gegen main `50e1245`; auf `be01c66` sind alle betroffenen Dateien dieselben.

## Was anders ist

- **Fernlisten ab 16 m** für alle Gegner und die meisten Tiere neu: weniger Dreiecke und trotzdem näher am vollen Modell. Der Wolf behält Krallen und Mähne, der Pilzkrieger seine Punkte und das Schwert, der ThornScout Bogen und Pfeile.
- **Zwei Zusatzstufen ab 9 m und ab 35 m** (brauchen den Patch).
- **Liste ab 55 m** etwas näher am Original, nie mehr Dreiecke als bisher.
- Netze, Skelette, Gewichte und Farben sind unverändert, es sind nur neue Indexlisten auf denselben Ecken.

Dreiecke je Figur (main → neu):

| Figur | voll | ab 9 m (neu) | ab 16 m | ab 35 m (neu) | ab 55 m |
|---|---|---|---|---|---|
| `BrambleSpider` | 6.226 | 4.622 | 1.895 → 1.266 | 712 | 480 → 466 |
| `ThornScout` | 8.992 | 4.019 | 2.517 → 2.416 | 958 | 474 → 456 |
| `BriarWolf` | 4.868 | 2.830 | 1.479 → 1.163 | 698 | 477 → 462 |
| `SporeDuelist` | 4.827 | 3.060 | 1.352 → 1.108 | 724 | 480 → 466 |
| `GroveSpirit` | 4.633 | 3.316 | 1.297 → 1.223 | 682 | 466 → 451 |
| `ThornBoar` | 10.173 | 6.013 | 3.267 → 2.643 | 1.523 | 930 → 901 |
| `ForestGiant` | 18.292 | 13.615 | 4.985 → 3.959 | – | – |
| `deer` | 3.199 | 2.069 | 1.523 → 1.475 | 876 | 623 → 603 |
| `stag` | 3.617 | 1.996 | 1.488 → 1.435 | 1.105 | 688 |
| `fox` | 2.989 | 1.970 | 1.465 → 1.415 | 805 | 546 |
| `frog` | 2.990 | 2.383 | 1.697 → 1.644 | 1.245 | 764 |
| `glowfly` | 1.840 | – | 831 → 680 | 387 | 478 |
| `blue_wing` | 1.300 | – | 328 → 304 | – | – |

Marienkäfer und Himmelsschwalbe bleiben wie auf main. Der Waldriese hat keine Weitliste und bekommt nur die Stufe ab 9 m.

## Einbauen

1. Diese drei Dateien aus `Einbau/v2/assets/morgenhain/` ersetzen (ungepackt). Sie gehören zusammen, bitte nur gemeinsam einbauen:

| Datei | Inhalt |
|---|---|
| `figuren_mobil_fern.bin` | Listen ab 16 m |
| `figuren_mobil_weit.bin` | Listen ab 55 m, dahinter die Zusatzstufen mit der Entfernung als sechster Zahl |
| `rueck_mobil.bin` | Rückseiten der Figuren, mit `figurrueck.cjs` passend zu den neuen Fernlisten neu gerechnet |

2. `figurstufen.patch` anwenden (nur `figurStufen()` und `figurVor()` in `assets.js`, gegen `be01c66`). Ohne Zusatzeinträge verhält sich der Code wie bisher; ohne den Patch werden die Zusatzeinträge übergangen.

Falls `figurweit.mjs` später für diesen Ordner neu läuft, gehen die Zusatzeinträge verloren.

## Gemessen

80 Blicke im Spiel rund um die Gegner der Ebene 1, nur Dreiecke der Figuren, ohne Rückseiten:

| | main | nur Daten | mit Patch |
|---|---|---|---|
| Mittel je Blick | 13.000 | 12.000 | 11.600 |
| schwerster Blick | 94.800 | 80.200 | 80.200 |

Je Spinne sind es zwischen 16 und 35 m ein Drittel weniger Dreiecke, zwischen 35 und 55 m mit Patch gut 60 % weniger.

## Geprüft

Ebene 1 als Brillen-Fassung mit und ohne Patch, VR-Turbo mit Patch, Schloss samt Museum mit Patch: keine Fehlermeldung, keine fehlende Datei. Ebene 1 am PC mit Patch und einer früheren Fassung der Listen ebenfalls ohne Fehler; der PC liest diese drei Dateien nicht.

Die Auswahl vergleicht jede Liste in echter Brillengröße (25 Bildpunkte je Grad) aus vier Richtungen und in drei Haltungen mit dem vollen Netz. Lose Blättchen, deren Ast in der Stufe fehlt, sind ab 9, 16 und 35 m entfernt. Nicht geprüft: das Umschalten auf einer echten Quest.

## Werkzeuge

`Quelle/figurwahl.mjs` rechnet und wählt die Listen, `Quelle/schwebt.mjs` entfernt schwebende Kleinteile.
