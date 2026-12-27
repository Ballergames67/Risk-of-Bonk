# Paket 94: Mine aus der Ferne und fünf Einzelteile (Ebenen 1, 2 und 3)

Nur Daten, kein Code. Gerechnet gegen main `4fcfa04`, unabhängig von den Paketen 92 und 95.

## Mine, große Hallenteile

![aus der Nähe, main ab 19 m, neu ab 19 m](Mine.jpg)

`stage3_neu_mobil_fern.bin` war auf main leer. Deshalb rechnete das Spiel die Fernstufen der 28 großen Teile (`EH_…`) selbst, und schon ab 19 m, also quer durch jede Halle, fehlte viel:

- **Zahnradwand:** Zahnräder waren Sechsecke.
- **Zwergentor:** ohne Türflügel, Mauersteine und Zinnen.
- **Goldlager, Zwergentafel, Erzbunker:** ohne Münzen, Truhen, Gedeck, Wappen und Erz.
- **Gerüstturm:** ohne Leiter und Streben. **Hochofen, Viaduktturm:** glatte Flächen statt Mauerwerk.

Jetzt bleiben Form, Muster und Farbe erhalten. Bezahlt wird das mit leichteren Stufen ab 9 m.

Damit ist vermutlich auch die **Helligkeitsstufe an der Mauernaht** erledigt: Die alten Fernstufen der Mauern waren glatter und heller als das volle Modell. In acht Hallenblicken ist keine Stufe mehr zu sehen.

## Einzelteile

![vorher und neu](Einzelteile.jpg)

- **Umhang des Zwergenwächters:** Einige Ecken lagen im Stein- und Goldstreifen der Bildtafel. Das ergab braune und graue Keile, die wie Risse aussahen.
- **Tür des Haintors** (`MH_DoorsGothicArchCovered`): Zwischen den Brettern schien der Himmel durch.
- **Fellteppich** (`RK_Jagdhuette`): Zotteln standen als Zacken ab, eine Dielenfuge war offen. Jetzt liegt das Fell flach, mit dunklem Rücken und hellem Rand.
- **Fledermausohren** (`CaveBat`): Ohrspitzen ausgefranst, violette Adern schwebten vor dem Ohr (am PC).

Geprüft und in Ordnung: `MH_Bush_Common_Flowers`, Spalt an den Hausecken. Blumenwagen und `WS_Pilzhaus` stecken schon in Paket 90a. Das **türkise Teil hinter dem Portal** habe ich im heutigen Thronsaal nicht mehr gefunden. Wenn du es noch siehst, schick mir bitte Ort und Blickrichtung.

## Einbauen

9 Dateien aus `Einbau/v2/assets/`, roh, alle ersetzen eine vorhandene:

| Datei | |
|---|---|
| `stage3_neu_mobil_fern.bin` | Fernlisten der Hallenteile, bisher leer |
| `stage3_neu.glb`, `stage3_neu_mobil.glb` | Umhang |
| `morgenhain.glb`, `morgenhain_mobil.glb` | Tür des Haintors |
| `stage2_neu.glb`, `stage2_neu_mobil.glb` | Fellteppich |
| `erzherz/CaveBat.glb`, `erzherz/CaveBat_mobil.glb` | Ohren |

In den `.glb` sind nur Werte einzelner Ecken geändert (Ort, Normale, Farbe, Bildort). Zahl und Reihenfolge der Ecken und Dreiecke sind gleich, alle übrigen Fern- und Horizontlisten bleiben gültig. Kernquader unverändert. Die Rückseitenlisten der geänderten Dateien bitte neu rechnen.

## Gemessen

Mine auf der Brille, Dreiecke je Blick:

| | Mittel main | Mittel neu | schwerster main | schwerster neu |
|---|---|---|---|---|
| Hallen (900 Blicke) | 119.100 | 118.100 | 242.700 | 244.100 |
| Strecken (546) | 144.800 | 144.400 | 341.000 | 341.000 |

Die Einzelteile ändern keine Dreieckszahl. Bildspeicher unverändert.

Die Ebenen 1, 2 und 3 laden auf einer Kopie von `4fcfa04` mit den Paketen 92, 94 und 95 auf der Brille, im VR-Turbo und am PC ohne Fehler und ohne fehlende Dateien.

## Werkzeuge

`Quelle/eckwerte.mjs` ändert einzelne Eckwerte in gepackten `.glb`, die Regeln stehen in `umhang.mjs`, `fell.mjs`, `tor.mjs` und `ohr.mjs`. `neu4.mjs` rechnet die Hallenlisten nach `plan94d.json`, `innen3.js` misst die Blicke, `nahansicht.cjs` macht die Bilder.
