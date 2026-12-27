# Paket 98e: Eisburg der Ebene 2 aus der Ferne (Brille)

**Eine Datei**, nur Daten: `v2/assets/bauten/b2_horizont.bin`. Sie ersetzt die Fassung aus Paket 98d und enthält deren `B2_TurmB` unverändert mit.

![Bergfried](Bergfried.jpg)

![Tor](Tor.jpg)

![Turm A, Turm C](Tuerme.jpg)

Von links: volles Modell, bisherige Liste ab 85 m (`horizont`), Stufe davor (ab 42 m), neu ab 85 m, neu ab 135 m. Gezeichnet wie im Spiel, einseitig. Die Zahl am Ende der Beschriftung ist die Blickrichtung in Grad.

## Was anders ist

- **`B2_Bergfried`:** Das schwarze Loch im Portal ist zu. Giebel, Rosette, Fenster, Zinnen und Dachrippen sind da.
- **`B2_Tor`:** Turmkränze, Banner und Giebel sind heil, auch auf der Rückseite.
- **`B2_TurmA` und `B2_TurmC`:** Zinnenkranz, Sockel, Fenster und Dächer sind heil.

| Bauteil | bisher ab 85 m | Stufe davor | neu ab 85 m | neu ab 135 m |
|---|---:|---:|---:|---:|
| `B2_Bergfried` | 6.705 | 15.948 | 10.000 | 8.000 |
| `B2_Tor` | 2.054 | 5.364 | 3.500 | 3.000 |
| `B2_TurmA` | 1.316 | 3.278 | 1.900 | 1.700 |
| `B2_TurmC` | 949 | 2.441 | 1.800 | 1.500 |

Abweichung vom vollen Modell aus 85 m, kleiner ist besser:

| Bauteil | bisher | Stufe davor | neu |
|---|---:|---:|---:|
| `B2_Bergfried` | 60 | 25 | 26 |
| `B2_Tor` | 85 | 36 | 37 |
| `B2_TurmA` | 81 | 39 | 42 |
| `B2_TurmC` | 68 | 36 | 36 |

Diese Zahlen zählen dunkle Löcher stärker als die in Paket 98d und sind damit nicht vergleichbar.

## Wie

Nichts ist neu vergröbert. Ausgangspunkt ist die saubere Stufe davor. Weggelassen sind zuerst die Dreiecke, die aus keiner Richtung zu sehen sind (beim Bergfried 3.141 von 15.948), danach die mit den wenigsten Bildpunkten. Diese zweiten füllen aus 85 m im Schnitt weniger als einen Bildpunkt der Brille.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen das Modell: 0 Fehler.
- Rundum aus 48 Richtungen gegen die bisherige Liste verglichen (Bergfried aus 150 und 200 m, die anderen aus 85 und 135 m): bei jedem Teil und jeder Stufe näher am vollen Modell.
- Ebene 2 als Brillen-Fassung geladen (mit den Dateien aus 98d): keine Fehlermeldung, keine fehlende Datei.
- Nicht geprüft: Last im Spiel, VR-Turbo, echte Quest. Je Bauteil sind es mehr Dreiecke als bisher ab 85 m, siehe Tabelle.

## Werkzeuge

`Quelle/sieb.mjs` dünnt aus, `Quelle/schau3.mjs` zeichnet die Tafeln.
