# Paket 101: Einzelbauten der Ebene 1 in der Ferne (Brille)

![Sechs Bauten](Bilder-rundum.jpg)

Je Dreiergruppe: volles Modell, main, neu, gezeichnet wie im Spiel. „nah" ist die Liste ab 60 m, „fern" die ab 120 m, dahinter Blickrichtung und Höhe in Grad. Gezeigt sind die Richtungen, in denen die neue Fassung am schlechtesten abschneidet.

Nur Daten, kein Code: eine Datei. Gerechnet gegen main `994308e`.

## Was anders ist

- **Rosenpavillon:** Spitze, Dachrippen und Brüstung bleiben ab 60 m erhalten.
- **Tränkestand:** Fransen am Dach, Kräuterbündel und Flaschen bleiben.
- **Hühnerstall:** Das Strohdach behält seine Fransen, der Zaun ist vollständig.
- **Brotstand, Baumhaus, Tempelruine:** näher am vollen Modell.

| Bauteil | main ab 60 m | neu ab 60 m | main ab 120 m | neu ab 120 m |
|---|---:|---:|---:|---:|
| `MH_Ruine_Tempel` | 2021 | 1741 | 2021 | 1741 |
| `MH_Rosenpavillon` | 1008 | 920 | 1006 | 834 |
| `MH_Baumhaus` | 1442 | 1192 | 1440 | 1192 |
| `MH_Marktstand_Traenke` | 841 | 698 | 743 | 698 |
| `MH_Huehnerstall` | 1771 | 1460 | 1110 | 1095 |
| `MH_Marktstand_Brot` | 1692 | 1496 | 536 | 783 |

Nur der Brotstand hat ab 120 m mehr Dreiecke als bisher (783 statt 536), dort fehlte vorher zu viel. Alle anderen Listen sind kleiner.

## Einbauen

`v2/assets/stage1_neu_mobil_horizont.bin` ersetzen (ungepackt). Kein Modell ist geändert.

## Bewusst nicht dabei

- **Gewächshaus:** verliert in der neuen Fassung den hellen Boden.
- **Stoffstand:** Markise besser, aber die Stoffrollen auf dem Tisch fehlen.
- **Steinbogenbrücke, Ruinenbogen:** im Spiel dunkle Steinflächen.
- **Wiesenwerk (Windmühle, Pilzhaus, Blumenwagen):** einseitig gezeichnet, wie es das Spiel tut, mit Lücken. Bleibt wie main.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen das Modell: 0 Fehler, alle übrigen Bauteile sind Wert für Wert gleich.
- Aus 48 Richtungen (0, 9 und 18 Grad Höhe) einseitig gezeichnet gegen main verglichen: im Mittel bei jedem Teil und jeder Stufe besser. Einzelne Richtungen haben kleine schlechtere Flecken, die auffälligsten zeigt das Bild.
- Ebene 1 als Brillen-Fassung geladen: keine Fehlermeldung, keine fehlende Datei. Danach habe ich nur noch das Baumhaus ab 120 m auf seine Liste ab 60 m gestellt. Nicht als VR-Turbo geladen.
- Last im Spiel nicht neu gemessen, eine echte Quest auch nicht.

## Werkzeuge

In `Quelle/`: `haus2.mjs` rechnet die Stufen am Bild, `setz.mjs` schreibt die Datei, `rundum.mjs` vergleicht aus 48 Richtungen, `haus.html` zeichnet Stoffe einseitig wie das Spiel.
