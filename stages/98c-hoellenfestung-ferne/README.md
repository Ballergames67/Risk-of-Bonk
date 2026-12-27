# Paket 98c: Kulissentürme der Höllenfestung (Ebene 5, Brille)

> **Berichtigte Fassung, 27.12., 10:14 Uhr.** In der ersten Fassung fehlte an `B5_TurmB` von vorn der Lavastrahl aus dem Drachenmaul. Mein Messwerkzeug hatte beidseitig gezeichnet, das Spiel zeichnet einseitig. Der Strahl ist wieder da, dazu ein paar feinere Stücke an beiden Türmen. Bitte `b5f_horizont.bin` von hier nehmen.

![Im Spiel: oben main, unten neu](Bilder-im-spiel.jpg)

Aufnahmen aus dem Spiel, vom Vorsprung und von der Insel aus auf die Türme in 52 bis 82 m Entfernung, stark vergrößert. Oben main, unten neu.

![Modelle einseitig gezeichnet wie im Spiel](Bilder-rundum.jpg)

Je Dreiergruppe: volles Modell, main, neu, einseitig gezeichnet wie im Spiel. Gezeigt sind die Blickrichtungen, in denen die neue Fassung am schlechtesten abschneidet. Die Spielaufnahmen oben stammen noch aus der ersten Fassung.

Nur Daten, kein Code: eine Datei. Gerechnet gegen main `994308e`.

## Was anders ist

Die Türme rings um die Halle laufen fast immer in ihrer gröbsten Stufe (ab 40 m). Dort waren die Dächer von zwei der drei Türme zerfetzt: Löcher, dunkle Flecken, herausgedrehte Dreiecke. Jetzt sind Dach und Mauer geschlossen, die Ziegel wieder rot.

| Bauteil | main ab 40 m | neu ab 40 m |
|---|---:|---:|
| `B5_TurmA` | 1295 | 1292 |
| `B5_TurmB` | 1248 | 1250 |

`B5_TurmC`, `B5_Viadukt` und `B5_Zitadelle` sind unverändert.

## Einbauen

`v2/assets/bauten/b5f_horizont.bin` ersetzen (ungepackt). Kein Modell ist geändert, die Kernquader bleiben.

## Gemessen

Es geht hier ums Bild, nicht um die Last: Beide Türme zusammen haben so viele Dreiecke wie vorher (2542 statt 2543). In der ersten Fassung lag der schwerste Blick in der Halle bei 468.100 Dreiecken statt 468.300, gemessen mit dem Spieler an zehn Orten auf Inseln und Vorsprung, je acht Richtungen, Brillen-Fassung. Die berichtigte Fassung ist nicht neu gemessen.

**Wichtig für ältere Zahlen:** Die Festung ist nur sichtbar, wenn der Spieler in der Halle steht (`glutthron.js`, `burg.gruppe.visible`). Meine üblichen 444 Messblicke versetzen nur die Kamera, die Festung fehlt darin also ganz. Meine Lastzahlen zur Ebene 5 in den Paketen 88 und 92 sind so entstanden und enthalten die Festung nicht. `Quelle/halle5.js` stellt den Spieler wirklich in die Halle.

## Bewusst nicht dabei

- **Bauten auf den Inseln (`b5`):** Für Kerker, Schmiede und Wachhaus hatte ich bessere Listen gerechnet. Ihre Fernstufe ab 62 m kommt in der Halle aber so gut wie nie vor (13 von rund 3.100 gezeichneten Zellen), deshalb lohnt der Austausch nicht.
- **Fünfte Grenze für `stadt5.js`:** Ausprobiert mit 110 m, sie spart kein einziges Dreieck. Bitte so lassen.

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen das Modell: 0 Fehler; die drei übrigen Bauteile sind Wert für Wert gleich.
- Ebene 5 mit der berichtigten Datei als Brillen-Fassung geladen: keine Fehlermeldung, keine fehlende Datei. Als VR-Turbo habe ich nur die erste Fassung geladen.
- Nicht geprüft: eine echte Quest.

## Bekannt

Die Fenster der Türme sind in der Ferne wie bisher vereinfacht, ihre untere Kante läuft schräg.

## Werkzeuge

In `Quelle/`: `haus2.mjs` rechnet die Stufen am Bild, `fest.mjs` wählt aus, `setz.mjs` und `einfach.mjs` schreiben die Datei, `tafel.mjs` malt den Vergleich, `halle5.js` misst in der Halle. `rundum.mjs` vergleicht aus 48 Richtungen, `ergaenze.mjs` füllt fehlende Stücke nach, `haus.html` zeichnet Stoffe jetzt einseitig wie das Spiel.
