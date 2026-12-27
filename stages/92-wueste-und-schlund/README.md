# Paket 92: Ebenen 4 und 5 aus der Ferne

Nur Daten, kein Code. Gerechnet gegen main `4fcfa04`.

## Ebene 5, Höllenschlund

![voll, main und neu ab 25 m und ab 64 m](Schlund.jpg)

Viele Teile verloren in der Ferne ihre Form. Sie haben neue Fernlisten aus dem vollen Modell. Die Weiten im Bild und im Text gelten für kleine Teile, große wie Gerippe und Decke schalten erst bei 42 und 80 m um:

- **Fackel:** Ab 25 m fehlte der Stiel, Schale und Flamme schwebten. Der Stiel bleibt jetzt.
- **Gerippe:** Ganz fern blieb eine Rippe übrig, davor war es ein eckiges Drahtgestell. Jetzt runde Rippen in jeder Entfernung.
- **Geländer und Ketten:** hatten Lücken und verschwanden ab 64 m fast ganz. Jetzt durchgehend, jedes Glied vorhanden.
- **Drachenei, Klinge, Schild, Helm, Urne, Lilie, Glutpilz, Pfosten, Käfig, Siegel, Geysir, Glutbäume:** keine verlorenen Griffe, Stiele und Spitzen mehr, kein verschmiertes Gold.
- **Felsen und Randsäulen:** verloren schon ab 13 m die Glutadern. Bei den Randsäulen bleiben sie jetzt bis 64 m, bei den Felsen darüber hinaus.
- **Turm:** erste und zweite Fernstufe ohne Schlieren.
- **Laterne, Galgen, Tiegel und die Brücken A und B (`b5`):** durchgehende Ketten, vollständige Balken.

Den Platz dafür geben die Deckensäulen her: Ihre Oberseiten stecken im Fels und fallen in der fernsten Stufe weg. Aus 584 Blicken bis dicht unter die Decke war ab 25 m Abstand keine einzige zu sehen.

## Ebene 4, Wüste

![voll, main und neu ab 42 m und ab 75 m](Wueste.jpg)

- **Wasserturm:** ab 42 m dunkel, ab 75 m voller Schlieren. Jetzt hell und geschlossen.
- **Palast, Häuser A bis D, Basar, Stand, Zelt, Aquädukt, Pavillon, Platz, Taubenturm:** ab 75 m keine Schlieren über Türen und Wänden.
- **Mauer:** ab 75 m mit allen Zinnen.
- **Tor:** gleiches Bild mit der Hälfte der Dreiecke.
- **Widdersphinx und Sphinx:** runder Rücken statt Kanten, auch ab 56 m. **Treibsand:** runder Rand.

## Einbauen

11 Dateien aus `Einbau/v2/assets/`, roh, alle ersetzen eine vorhandene:

| Datei | |
|---|---|
| `glutthron_mobil_fern.bin`, `glutthron_mobil_horizont.bin` | Gerippe, Turm, Felsen, Randsäulen, Klinge, Decke |
| `glutthron_mobil_plus_fern.bin`, `glutthron_mobil_plus_horizont.bin` | Fackel, Geländer, Kette und die übrigen Kleinteile |
| `duenenglanz_mobil_fern.bin` | Sphingen, Treibsand |
| `bauten/b4_fern.bin`, `bauten/b4_horizont.bin` | Häuser, Basar, Stand, Zelt |
| `bauten/b4d_fern.bin`, `bauten/b4d_horizont.bin` | Palast, Wasserturm, Tor, Mauer |
| `bauten/b5_fern.bin`, `bauten/b5_horizont.bin` | Laterne, Galgen, Tiegel, Brücken |

Die beiden `glutthron`-Horizontlisten sind mit `horizmerk.mjs` auf eure `_rueck.bin` von `4fcfa04` umgeschrieben. Rechnest du die Rückseiten neu, bitte wieder nachziehen.

Einige Horizonteinträge haben absichtlich die Länge 0 (Glutadern der Randsäulen ab 64 m, winzige Glutpunkte an Bäumen und Pilzen). Kein Fehler, das Teil entfällt dort.

Die `.glb` der Bauten sind unverändert, die Kernquader bleiben gültig.

## Gemessen

Brille, Dreiecke je Blick, gegen den Stand vor Paket 91:

| | Mittel main | Mittel neu | schwerster main | schwerster neu |
|---|---|---|---|---|
| Ebene 4, Boden (294 Blicke) | 224.300 | 225.400 | 530.500 | 536.000 |
| Ebene 4, 14 m Höhe (150) | 239.400 | 241.000 | 560.100 | 568.500 |
| Ebene 5, Boden (290, nur begehbare Räume) | 165.200 | 167.100 | 341.900 | 342.800 |
| Ebene 5, Flug (290, nur begehbare Räume) | 171.000 | 173.100 | 350.000 | 350.900 |

Also ein bis eineinhalb Prozent über main, nicht darunter. Bildspeicher unverändert.

Beide Ebenen laden auf einer Kopie von `4fcfa04` mit diesen Dateien auf der Brille, im VR-Turbo und am PC ohne Fehler und ohne fehlende Dateien.

## Werkzeuge

`Quelle/neu3.mjs` rechnet Listen mit gemeinsamer Fehlergrenze je Modell, dazu Kettenglieder als echte Ringe (`kette`) und Säulen ohne Deckfläche (`ohneoben`). `setz.mjs` stellt sie je Baustein zusammen, `prueflisten.mjs` und `gerechnet.mjs` prüfen Köpfe, Ecken und leere Listen, `stufenbild.cjs` zeigt jede Stufe eines Bausteins nebeneinander.
