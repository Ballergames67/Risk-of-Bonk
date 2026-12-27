# Paket 90: Welten von oben

Teil 1 und 1b (Ebene 4) sind auf main. **Neu ist Teil 2, Ebene 2**, im Unterordner `Teil2/`. Ebene 1 folgt als Paket 90a.

## Teil 2: Das Frostschloss von oben (Ebene 2)

![Links main, Mitte neu, rechts volles Modell, aus 32 und 70 m](Teil2/Bilder.jpg)

### Was anders ist

- **Keine Klötze mehr in der Ferne.** 58 Bausteine benutzten ab 9 m eigene, sehr grobe Fernnetze: Die Eisklippe war ein paar blaue Quader, Statuen waren Kegel, Zelte rot ohne Muster, der Torbogen eine blaue Schachtel. Sie benutzen jetzt neu gerechnete Listen des vollen Modells und behalten Form, Muster und Farbe.
- **Alle übrigen Listen neu gewählt**, mit Blicken von oben und von der Seite. Je Baustein und Stufe trat main gegen bis zu siebzehn neue Fassungen an. Geprüft wird jetzt auch die mittlere Farbe, damit nichts beim Umschalten umkippt (rotes Zelt, blauer Umhang).
- **Zwei neue Horizontdateien** (`stage2_neu`, `w2`), damit auch diese Bausätze ab 80 m leichter werden.
- **Rückseiten geschlossen:** Höhlenmalerei (`stage2_neu`), Mauerkronen und Säulen der Boss-Arena (`a2`).

### Einbauen

15 Dateien aus `Teil2/Einbau/v2/assets/`, alle roh:

| Datei | |
|---|---|
| `reifkrone_mobil_fern.bin`, `_horizont.bin` | ersetzt |
| `reifkrone_mobil_plus_fern.bin`, `_horizont.bin` | ersetzt |
| `stage2_neu_mobil_fern.bin`, `lebenswelt/w2_mobil_fern.bin` | ersetzt |
| **`stage2_neu_mobil_horizont.bin`, `lebenswelt/w2_mobil_horizont.bin`** | **neu** |
| `stage2_neu.glb`, `stage2_neu_mobil.glb` | ersetzt, Rückseiten (auch PC) |
| `arena/a2.glb`, `a2_mobil.glb`, `a2_fern.bin`, `a2_mobil_fern.bin`, `a2_rueck.bin` | ersetzt, Mauerkronen (auch PC) |

- `Teil2/Vorschlag/ebene2-horizont.patch` gegen main `af3b8db` (`patch -p1`), eine Zeile in `hd.js`: lädt die beiden neuen Horizontdateien. **Ohne sie bleiben die zwei Dateien wirkungslos, das Übrige funktioniert trotzdem.**
- Nach dem Packen bitte einmal `node tools/assets/feinorte.mjs` laufen lassen, weil `a2` neu ist.
- Die Form großer Modelle ändert sich nicht, die Kernquader in `kerne.js` bleiben gültig.

### Gemessen

Brille, 294 Blicke vom Boden und 150 aus 14 m Höhe:

| | Mittel main | neu | schwerster Blick main | neu |
|---|---|---|---|---|
| Boden | 182.500 | 183.900 | 310.600 | 310.600 |
| Flug | 194.800 | 197.100 | 352.700 | 359.200 |

Das ist im Mittel rund 1 % mehr als main, im schwersten Flugblick knapp 2 %, am Boden bleibt der schwerste Blick gleich. Dafür kommt das Bild dem vollen Modell deutlich näher. Bildfehler im Spiel, 105 Bausteine:

| Entfernung | main | neu |
|---|---|---|
| 16 m | 31,9 | 27,4 |
| 32 m | 55,8 | 43,5 |
| 70 m | 56,3 | 52,5 |

Die acht Listen und Horizontdateien wachsen gepackt zusammen von 1,09 auf 1,72 MB.

Geprüft: Brillen-Fassung, VR-Turbo und PC geladen, keine Fehlermeldung, keine fehlende Datei. Von 315 verglichenen Stellen (105 Bausteine, drei Entfernungen) sind 101 deutlich näher am vollen Modell und fünf etwas weiter weg als main, am meisten `RF_Mauer` auf 32 m und `NZ_Gipfel` auf 16 m. Rund 15 Bausteine im Bild angesehen, darunter diese beiden: dort ist kein Unterschied zu erkennen. Nicht geprüft: eine echte Quest.

---

## Teil 1b: neun Listen der Wüste, bitte austauschen

Teil 1 hatte zwischen 10 und 56 m einige Bausteine gröber gemacht als vorher, zum Beispiel Zwischenwand, Siegeltür und Kolossstatue. Diese Listen sind jetzt neu gewählt: Je Baustein und Stufe tritt der alte Stand (`e5ad06b`) gegen alle neuen Fassungen an, und eine Stufe wird nur ersetzt, wenn ihr Bildfehler nicht spürbar über dem alten liegt.

| Datei in `Einbau/v2/assets/` | |
|---|---|
| `duenenglanz_mobil_vor.bin`, `_fern.bin`, `_horizont.bin` | ersetzt |
| `duenenglanz_mobil_plus_vor.bin`, `_fern.bin`, `_horizont.bin` | ersetzt |
| `stage4_neu_mobil_fern.bin`, `_horizont.bin` | ersetzt |
| `arena/a4_mobil_fern.bin` | ersetzt: Nische und Säule haben wieder ihre feineren Stufen, die Statue in der Nische behält auf 32 m ihre Arme |

Kein Code, keine Formänderung, die Kernquader bleiben gültig. Alle anderen Dateien aus Teil 1 bleiben, wie sie sind.

Dreiecke auf der Brille (294 Blicke vom Boden, 150 aus 14 m Höhe), gegen den Stand vor Teil 1:

| | Mittel vor Teil 1 | mit 1b | schwerster Blick vor Teil 1 | mit 1b |
|---|---|---|---|---|
| Boden | 217.900 | 218.000 | 516.100 | 517.900 |
| Flug | 232.400 | 232.700 | 538.500 | 544.900 |

Geprüft: 23 große Bausteine auf 16, 32 und 70 m im Spiel mit dem vollen Modell verglichen, zwölf davon im Bild angesehen (`Bilder-1b.jpg`, je links vor Teil 1, Mitte 1b, rechts volles Modell). Keine Fehlermeldung, keine fehlende Datei. Nicht geprüft: eine echte Quest.

---

## Teil 1: Die Wüste von oben (Ebene 4)

Seit alle bis 18 m hoch fliegen können, sieht man in der Wüste Dinge, die vorher niemand sah: offene Dächer, fehlende Rückseiten und Fernstufen, die von oben zerfallen. Dieser Teil behebt das für Ebene 4. Ebene 2 folgt als Teil 2, Ebene 1 als Paket 90a.

![Vier Blicke aus 15 m Höhe, links bisher, rechts neu](Bilder.jpg)

### Was anders ist

- **Fernstufen neu gerechnet**, mit Blicken von oben und von der Seite. Felssäulen behalten ihre Schichten (bisher glatte Kegel), die Gartenpyramide ihre Ranken und Tore, die Obsidianpyramide ihre Kanten.
- **Offene Dächer und fehlende Rückseiten geschlossen:** Tempeltore, Sachmet-Tempel, Flügel der Isis-Statue (waren von hinten unsichtbar), Mauerkronen der Boss-Arena.
- **Kolosse vor dem Felsentempel haben Köpfe** (Anubis, Horus, Thot, Sachmet). Die Köpfe lagen schon im Bausatz, wurden aber nie aufgestellt.
- **Eine weitere Stufe ab 180 m** und drei neue Horizontdateien. Sie bezahlen die feineren mittleren Stufen.

### Einbauen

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

### Kosten

Dreiecke auf der Brille, 294 Blicke vom Boden und 150 aus 14 m Höhe, beides gegen main `e5ad06b` gemessen:

| | Mittel bisher | neu | schwerster Blick bisher | neu |
|---|---|---|---|---|
| Boden | 217.900 | 216.100 | 516.100 | 520.900 |
| Flug | 232.400 | 231.900 | 538.500 | 552.400 |

- **Der schwerste Blick wird teurer**, um 0,9 % am Boden und 2,6 % im Flug. Dazu dort 7 bis 8 Zeichenaufrufe mehr.
- Kein zusätzliches Bild, der Bildspeicher bleibt gleich.

### Geprüft

- Brille: 155 Bausteine auf 16, 32 und 70 m verglichen. Auf 70 m deutlich näher am vollen Modell, auf 32 m etwas, auf 16 m gleichauf. Vier Flugblicke, Boss-Arena und Isis rundum angesehen.
- VR-Turbo und PC geladen und angesehen. Keine Fehlermeldung, keine fehlende Datei.
- **Nicht geprüft:** eine echte Quest.
- Klein und noch da: An der Halle der Stufenpyramide verschieben sich bei 32 m die Steinfugen leicht. Wasserturm und Palast kommen in Paket 92.

### Quelle

`obenwahl.mjs` rechnet die Listen, `waehl5.mjs` wählt sie nach Bildfehler und Kosten, `horizrueck.mjs` passt Horizontlisten an die Rückseitendateien an, `plan4.py` und `ein4.sh` sind die Einstellungen für Ebene 4.
