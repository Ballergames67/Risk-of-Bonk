# Paket 91: Das Frostschloss aus der Ferne (Ebene 2)

![Links main, Mitte neu, rechts volles Modell](Bilder.jpg)

Baut auf Paket 90, Teil 2 auf (auf main seit `bdb6808`).

## Was anders ist

- **Neue Fernformen für Kleinteile.** Farn, Schneebusch, Geländer, Schneegras, Frostbeeren und Schneeglöckchen verloren ab 24 m ihre Form: Der Farn war ein flacher Klecks, vom Busch blieben ein paar Lappen, dem Geländer fehlte jeder zweite Pfosten. Sie bekommen eigene, aus dem vollen Modell gezogene Fernnetze.

| Dreiecke ab 24 / 40 / 80 m | main | neu |
|---|---|---|
| Schneebusch | 468 / 220 / 196 | 215 / 161 / 108 |
| Frostbeeren | 738 / 145 / 66 | 158 / 130 / 98 |
| Schneeglöckchen | 176 / 65 / 65 | 80 / 33 / 22 |
| Frostfarn | 32 / 16 / 3 | 66 / 44 / 33 |
| Geländer | 40 / 40 / 28 | 60 / 60 / 60 |
| Schneegras | 6 / 6 / 6 | 8 / 8 / 6 |

- **Schlosstreppe:** wurde ab 24 m zu fünf Riesenstufen. Sie behält jetzt alle Stufen und den Goldrand des Teppichs. Ebenso neu gewählt: großer Kristall, Eisbrocken, Runenstein, Schmucktanne.
- **Truhe:** war aus der Ferne gestreift, man sah zwischen den Brettern hindurch. Jetzt sind die Bretter in voller Breite geschlossen und die Goldbänder vollständig (`Truhe.jpg`).
- **Trittsteine, Schneehaufen, Schneewehe:** neu gebaut, rund statt kantig, ohne Streifen (Brille und PC).
- **Druckwelle des Heulens:** weiche Wellenkämme statt eckiger Scheibe (`Druckwelle.jpg`, oben alt, unten neu).

![Truhe](Truhe.jpg)

## Einbauen

12 Dateien aus `Einbau/v2/assets/`, alle roh, alle ersetzen eine vorhandene:

| Datei | |
|---|---|
| `reifkrone_mobil_plus.glb`, `_fern.bin`, `_horizont.bin` | Schneeteile und neue Fernformen |
| `reifkrone_mobil_fern.bin`, `_horizont.bin` | Treppe, Kristall, Truhe |
| `lebenswelt/w2_mobil.glb`, `_fern.bin`, `_horizont.bin` | Schneeglöckchen |
| `reifkrone_plus.glb`, `reifkrone_plus_fern.bin` | PC, Schneeteile |
| `spells/frostgeheul/frostgeheul_mobil.glb`, `.json` | Druckwelle |

Kein Code. Große Bauten sind unverändert, die Kernquader bleiben gültig. Die neuen Fernformen heißen `<Name>_fern` und liegen im Zusatzkit, wo sie die gleichnamigen des Hauptkits ersetzen.

## Gemessen

Brille, 294 Blicke vom Boden und 150 aus 14 m Höhe, Dreiecke:

| | Mittel main | Teil 2 | mit 91 | schwerster Blick main | Teil 2 | mit 91 |
|---|---|---|---|---|---|---|
| Boden | 182.500 | 183.900 | 182.400 | 310.600 | 310.600 | 310.900 |
| Flug | 194.800 | 197.100 | 195.500 | 352.700 | 359.200 | 361.800 |

Im Mittel steht Ebene 2 damit wieder auf dem Stand von main, bei deutlich mehr Form in der Ferne. Nur der schwerste Flugblick liegt 2,6 % darüber. Der Startblick lag vor den neuen Fernformen bei 560.000 (gezählt ohne Verdeckung), also unter den gewünschten 600.000; danach nicht noch einmal einzeln gemessen.

Geprüft: Brillen-Fassung, VR-Turbo und PC geladen, keine Fehlermeldung, keine fehlende Datei. Alle genannten Teile im Spiel aus 12, 28 bis 30 und 50 bis 60 m neben dem vollen Modell angesehen. Nicht geprüft: eine echte Quest.

## Werkzeuge

`Quelle/fernform.mjs` zieht sparsame Fernformen aus einem vollen Modell (Schlauch, Blatt, gezackter Wedel, Blattstreu), Pläne in `e2.mjs` und `w2.mjs`. `bretter.mjs` macht Fernlisten für Bretterwerk ohne Schlitze. `einbau.mjs` setzt beides ins Kit ein und prüft jede Ecke gegen die Listen.
