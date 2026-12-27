# Paket 90, Teil 1: Die Wüste von oben (Ebene 4)

Seit alle bis 18 m hoch fliegen können, sieht man in der Wüste Dinge, die vorher niemand sah: offene Dächer, fehlende Rückseiten und Fernstufen, die von oben zerfallen. Dieser Teil behebt das für Ebene 4. Ebene 2 folgt als Teil 2, Ebene 1 als Paket 90a.

![Vier Blicke aus 15 m Höhe, links bisher, rechts neu](Bilder.jpg)

## Was anders ist

- **Fernstufen neu gerechnet**, mit Blicken von oben und von der Seite. Felssäulen behalten ihre Schichten (bisher glatte Kegel), die Gartenpyramide ihre Ranken und Tore, die Obsidianpyramide ihre Kanten.
- **Offene Dächer und fehlende Rückseiten geschlossen:** Tempeltore, Sachmet-Tempel, Flügel der Isis-Statue (waren von hinten unsichtbar), Mauerkronen der Boss-Arena.
- **Kolosse vor dem Felsentempel haben Köpfe** (Anubis, Horus, Thot, Sachmet). Die Köpfe lagen schon im Bausatz, wurden aber nie aufgestellt.
- **Eine weitere Stufe ab 180 m** und drei neue Horizontdateien. Sie bezahlen die feineren mittleren Stufen.

## Einbauen

17 Dateien aus `Einbau/v2/assets/`, alle roh, bitte wie immer packen.

| Datei | |
|---|---|
| `duenenglanz_mobil_fern.bin`, `_vor.bin` | ersetzt |
| `duenenglanz_mobil_plus_fern.bin`, `_vor.bin`, `_rueck.bin` | ersetzt |
| `stage4_neu_mobil_fern.bin` | ersetzt |
| **`duenenglanz_mobil_horizont.bin`, `duenenglanz_mobil_plus_horizont.bin`, `stage4_neu_mobil_horizont.bin`** | **neu** |
| `stage4_neu.glb`, `stage4_neu_mobil.glb`, `duenenglanz_plus_rueck.bin` | ersetzt, Rückseiten (auch PC) |
| `arena/a4.glb`, `a4_mobil.glb`, `a4_fern.bin`, `a4_mobil_fern.bin`, `a4_rueck.bin` | ersetzt, Mauerkronen (auch PC) |

Dazu `Vorschlag/ebene4-von-oben.patch` gegen main `e5ad06b` (`patch -p1`), fünf Dateien:

- `hd.js`: Horizontdateien auch für `duenenglanz` und `stage4_neu` laden; `gerechnet()` übergeht Feuerteile. **Ohne diese Zeilen bleiben die neuen Horizontdateien wirkungslos.**
- `duenenglanz.js`: Stufengrenze 180 m für feste Dinge.
- `feinbild.js`: neue Bildstellen für `a4` (und `a2`, siehe unten). Nach dem Packen bitte einmal `node tools/assets/feinorte.mjs` laufen lassen, dann stimmen sie sicher.
- `weite4.js`, `world4.js`: Köpfe der Kolosse, Schatten für Horus und Sachmet.

Der `a2`-Wert in `feinbild.js` gehört zu Teil 2. Wer nur Teil 1 einbaut, bekommt ihn durch `feinorte.mjs` richtig.

## Kosten

Dreiecke auf der Brille, 294 Blicke vom Boden und 150 aus 14 m Höhe, beides gegen main `e5ad06b` gemessen:

| | Mittel bisher | neu | schwerster Blick bisher | neu |
|---|---|---|---|---|
| Boden | 217.900 | 216.100 | 516.100 | 520.900 |
| Flug | 232.400 | 231.900 | 538.500 | 552.400 |

- **Der schwerste Blick wird teurer**, um 0,9 % am Boden und 2,6 % im Flug. Dazu dort 7 bis 8 Zeichenaufrufe mehr.
- Kein zusätzliches Bild, der Bildspeicher bleibt gleich.

## Geprüft

- Brille: 155 Bausteine auf 16, 32 und 70 m verglichen. Auf 70 m deutlich näher am vollen Modell, auf 32 m etwas, auf 16 m gleichauf. Vier Flugblicke, Boss-Arena und Isis rundum angesehen.
- VR-Turbo und PC geladen und angesehen. Keine Fehlermeldung, keine fehlende Datei.
- **Nicht geprüft:** eine echte Quest.
- Klein und noch da: An der Halle der Stufenpyramide verschieben sich bei 32 m die Steinfugen leicht. Wasserturm und Palast kommen in Paket 92.

## Quelle

`obenwahl.mjs` rechnet die Listen, `waehl5.mjs` wählt sie nach Bildfehler und Kosten, `horizrueck.mjs` passt Horizontlisten an die Rückseitendateien an, `plan4.py` und `ein4.sh` sind die Einstellungen für Ebene 4.
