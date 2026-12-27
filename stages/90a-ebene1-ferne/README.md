# Paket 90a: Ebene 1 aus der Ferne

![voll, main ab 60 m, neu ab 60 m, neu ab 120 m](Bilder.jpg)

Gerechnet gegen main `5e150e5`. Nur die Brillen-Fassung ändert sich; Modelle und Texturen bleiben unverändert.

## Was anders ist

- **Neue Fernlisten für alle sechs Bausätze der Ebene 1** (15, 26 und 60 m) und eine **eigene Liste ab 120 m**.
- **Kaputte Fernformen repariert.** Auf main waren zum Beispiel:
  - Sonnenblumen ab 60 m nur noch Stängel, jetzt mit Blüte
  - Blumenwagen ab 60 m ein brauner Haufen, jetzt mit Rädern, Blumen und gestreiftem Dach
  - Brunnendach zerrissen, Marktkarren ohne Dach, Pilzhaus ohne Schornstein
  - Vogelhausdach ab 60 m braun statt türkis
  - Rotkehlchen und Meise aus der Ferne nur Flügel, Goldschlüssel verschwunden
  - Wäsche ohne Muster, Moosfels verfärbt, Ruinenbogen ein glatter Klotz
  - Efeu an den Dorfwänden ab 26 m weg
- **Turmhelme** (rot und türkis): ab 26 m gilt schon die bisherige 60-m-Liste. Sie trifft Farbe und Umriss fast genau und spart je Helm 2.700 bis 3.000 Dreiecke.

`MH_Blumenwagen` und `WS_Pilzhaus` aus Auftrag 94 sind damit erledigt.

## Einbauen

1. `umriss.patch` anwenden (5 Stellen in `assets.js`, `hd.js`, `mondschloss.js`): liest in `_horizont.bin` ein freiwilliges zweites Listenpaar und zeigt es ab der fünften Grenze (120 m). Alte Dateien bleiben lesbar und sehen aus wie bisher. `hd.js` lädt zusätzlich die Horizontdatei von `stage1_neu`.
2. 12 Dateien aus `Einbau/v2/assets/` kopieren, alle roh:

| Bausatz | `_fern.bin` | `_horizont.bin` |
|---|---|---|
| `morgenhain_mobil` | ersetzt | ersetzt |
| `morgenhain_mobil_plus` | ersetzt | ersetzt |
| `dorf_mobil` | ersetzt | ersetzt |
| `wiesenwerk_mobil` | ersetzt | ersetzt |
| `lebenswelt/w1_mobil` | ersetzt | ersetzt |
| `stage1_neu_mobil` | ersetzt | **neu** |

Ohne den Patch laufen die Dateien auch; dann gilt ab 120 m einfach die 60-m-Liste, und `stage1_neu_mobil_horizont.bin` bleibt ungenutzt.

Die Netze selbst sind unverändert, die Kernquader bleiben gültig.

## Gemessen

Brille, 294 Blicke vom Boden und 150 aus 14 m Höhe, Dreiecke:

| | Mittel main | neu | schwerster Blick main | neu |
|---|---|---|---|---|
| Boden | 320.100 | 315.800 | 675.100 | 661.800 |
| Flug | 344.100 | 339.400 | 688.100 | 675.100 |

Gemessen auf `af3b8db`, dessen Dateien für Ebene 1 mit `5e150e5` übereinstimmen; die Ladeprüfungen liefen auf `5e150e5`.

Die Ersparnis ist klein (1 bis 2 %), weil viele reparierte Teile mehr Dreiecke brauchen als ihre kaputten Vorgänger. Der Gewinn liegt vor allem im Bild. Im schwersten Blick entfallen rund 230.000 Dreiecke auf Gegnerfiguren, daran ändert dieses Paket nichts.

Kosten: gepackt 186 KB mehr Download (646 auf 832 KB).

Das Ziel „ab 120 m höchstens ein Viertel" ist nicht überall erreicht: Brunnen, Marktkarren, Blumenwagen und Turmhelme verlieren darunter sichtbar Form oder Farbe und behalten deshalb mehr.

Bäume haben keine neue Horizontstufe. Ihre Fernnetze liegen ab 60 m schon bei rund 90 bis 170 Dreiecken, noch weniger dünnt die Krone sichtbar aus.

Geprüft: Brillen-Fassung, VR-Turbo und PC geladen, keine Fehlermeldung, keine fehlende Datei. 14 Bausteine im Spiel aus 30, 64 und 125 m neben dem vollen Modell angesehen, die übrigen geänderten Listen als Bildbogen. Nicht geprüft: eine echte Quest.

## Werkzeuge

`Quelle/bau1.sh` rechnet alles in einem Zug. `neu2.mjs` erzeugt Listen mit gemeinsamer Fehlergrenze je Modell und bringt kleine Teile (Blütenblätter, Schindeln) einzeln auf ein bis zwei Dreiecke, damit ihre Farbe bleibt. `nach.mjs` mischt geprüfte Listen und sorgt dafür, dass weiter weg nie mehr Dreiecke liegen als näher dran.
