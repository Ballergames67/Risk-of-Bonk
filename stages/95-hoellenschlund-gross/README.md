# Paket 95: Große Gangteile im Höllenschlund (Ebene 5) aus der Ferne

Nur Daten, kein Code, **eine Datei**. Gerechnet gegen main `4fcfa04`, unabhängig von Paket 92.

![aus der Nähe, main ab 46 m, neu ab 46 m](Schlund.jpg)

`stage5_neu_mobil_fern.bin` war auf main leer. Deshalb rechnete das Spiel die Fernstufen der 22 großen Teile (`GT_…`) selbst, und ab 46 m ging viel verloren:

- **Ketten** an Titan, Seelenkäfig und Kettenpfeiler wurden zu Stäben. Jetzt sind einzelne Glieder zu sehen.
- **Titan:** Glutadern fehlten, die Säulen verschmolzen zu einem Klotz.
- **Runenobelisk:** zeigte andere Runen als aus der Nähe, der Sockel war eine Pyramide.
- **Dornenbogen, Rippenbogen:** ohne Dornen und Ringe.
- **Höllenwand, Lavafenster, Fallgittertor:** ohne Beschläge und Mauersteine.
- **Höllenorgel:** ohne Tasten und Hälfte der Pfeifen. **Feuerauge:** ohne Klauen.
- **Speier, Höllenwächter:** ohne Goldleisten.

Bezahlt wird das mit leichteren Stufen ab 13 und ab 26 m. Dort zeigte main noch das volle Netz.

## Einbauen

| Datei aus `Einbau/v2/assets/` | |
|---|---|
| `stage5_neu_mobil_fern.bin` | ersetzt die leere Liste, roh |

Die `.glb` sind unverändert, eine Horizontliste gibt es für diesen Bausatz nicht. Kernquader bleiben gültig. Die Rückseitenliste von `stage5_neu_mobil` bitte neu rechnen, sie kennt die neuen Dreiecke noch nicht.

## Gemessen

Brille, Dreiecke je Blick, nur begehbare Räume. „Neu“ enthält auch Paket 92:

| | Mittel main | Mittel neu | schwerster main | schwerster neu |
|---|---|---|---|---|
| Boden (290 Blicke) | 165.200 | 164.500 | 341.900 | 338.300 |
| Flug (290) | 171.000 | 170.500 | 350.000 | 346.500 |

Damit liegt Ebene 5 trotz der Zugaben aus Paket 92 wieder knapp unter main. Bildspeicher unverändert.

Ebene 5 lädt auf einer Kopie von `4fcfa04` mit den Paketen 92, 94 und 95 auf der Brille und im VR-Turbo ohne Fehler und ohne fehlende Dateien. Den PC betrifft das Paket nicht.

## Werkzeuge

`Quelle/neu5.mjs` rechnet die Listen nach `plan95b.json` (je Baustein und Stufe eine Fehlergrenze, dazu der Anteil der Nebenteile), `innen5.js` misst die Blicke.
