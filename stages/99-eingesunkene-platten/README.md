# Paket 99: eingesunkene Platten in der Wüste

![oben main, unten neu](Bilder.jpg)

Nur Daten, kein Code. Gerechnet gegen main `994308e`.

## Was anders ist

- **`B4_Wachturm`:** Alle vier Fenster sahen halb zugemauert aus. Die Scheiben sind eben, die Turmwand ist rund und wölbte sich bis zu 3,5 cm davor. Die Scheiben sitzen jetzt 6 mm vor der Wand und 13 cm hinter der Vorderkante des Rahmens.
- **`DG_Obelisk`:** Von den vier Schriftbändern am Sockel steckten zwei im Stein. Jetzt läuft die Schrift um den ganzen Sockel.
- **`DG_Pyramide`:** Dasselbe an den beiden Obelisken vor dem Eingang.

## Einbauen

Diese vier Dateien aus `Einbau/v2/assets/` ersetzen (ungepackt):

| Datei | Inhalt |
|---|---|
| `bauten/b4d.glb`, `bauten/b4d_mobil.glb` | Wachturm |
| `duenenglanz.glb`, `duenenglanz_mobil.glb` | Obelisk, Pyramide |

`b4d` stand nicht auf der Liste der freigegebenen Bausätze. Wer ihn nicht ändern will, lässt die beiden Dateien weg, der Rest ist davon unabhängig.

Geändert sind nur Orte einzelner Ecken (60 am Wachturm, 16 am Obelisken, 24 bis 32 an der Pyramide), jeweils um höchstens 5 cm. Zahl und Reihenfolge der Ecken und Dreiecke bleiben, alle Fernlisten passen weiter, auch die aus Paket 98. Die Kernquader ändern sich nicht.

## Was ich sonst abgesucht habe

`Quelle/versunken.mjs` sucht Platten, deren Vorderseite bis 4,5 cm hinter einer anderen Fläche liegt. Es findet in der alten Fassung von `b4` die Kachelbänder und Rauten, die schon auf main behoben sind.

Ohne sichtbaren Fund: `b3`, `b3d`, `b3e`, `b5`, `b5f`, `dorf`, `mondschloss_haus`. Gemeldet werden dort nur Unterseiten von Dachschindeln, verdeckte Schmalseiten von Rahmen und Leisten unter 5 cm Höhe. Die habe ich nicht angefasst.

## Geprüft

- Ebene 4 mit allen vier Dateien geladen, Brillen-Fassung und PC: keine Fehlermeldung, keine fehlende Datei.
- Alle geänderten Stellen in der PC-Fassung und der Brillen-Fassung angesehen.
- Nicht geprüft: eine echte Quest.

## Werkzeuge

`Quelle/scheiben.mjs` (Wachturm) und `Quelle/baender.mjs` (Schriftbänder) sind die Regeln für `Quelle/eckwerte.mjs <Bausatz> <Ziel> <Regeln>`.
