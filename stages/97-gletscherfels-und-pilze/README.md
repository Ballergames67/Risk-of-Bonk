# Paket 97: Gletscherfels und Riesenpilze

![vorher, nachher](Bilder.jpg)

Nur Daten, kein Code. Gerechnet gegen main `50e1245`; auf `be01c66` sind die fünf Dateien dieselben.

## Was anders ist

- **`RK_Gletscherfels` (Ebene 2):** Der Schnee war eine dünne Schale, die bis zu 24 cm über dem Eis schwebte und unten offen war. Jetzt liegt jeder Rand auf dem Eis, die Mitte bleibt gewölbt. Die dunkle Kante kam zusätzlich vom Eis darunter: Es hatte dort fast schwarze Eckfarben. Diese Ecken haben jetzt die Farbe des Eises daneben.
- **`MH_Riesenpilze` (Ebene 1):** Alle acht Stiele reichen jetzt durch die Öffnung bis in den Hut, auch die kleinen Pilze. Dasselbe gilt für die Fernfassung `MH_Riesenpilze_fern`.

Der Gletscherfels heißt im Spiel `RK_Gletscherfels` und liegt in `reifkrone`. `RF_Gletscherfels` in `raureif.glb` ist nur der alte Ersatz und bleibt, wie er ist.

## Einbauen

Diese fünf Dateien aus `Einbau/v2/assets/` ersetzen (ungepackt):

| Datei | Inhalt |
|---|---|
| `reifkrone.glb` | Gletscherfels, PC |
| `reifkrone_plus.glb` | Gletscherfels, PC fein |
| `reifkrone_mobil.glb` | Gletscherfels, Brille |
| `stage1_neu.glb` | Riesenpilze, PC |
| `stage1_neu_mobil.glb` | Riesenpilze, Brille |

Geändert sind nur Orte, Normalen und Farben vorhandener Ecken. Zahl und Reihenfolge der Ecken und Dreiecke bleiben, deshalb passen alle Fernlisten, Horizontlisten und Rückseitenlisten weiter. Die Dreieckszahl ist gleich.

Kernquader: Das Eis des Gletscherfelsens ist unverändert, nur der Schnee darauf liegt tiefer. Ein neues Vermessen ist nur nötig, falls der Kern den Schnee einschließt.

## Geprüft

Ebenen 1 und 2 als Brillen-Fassung, VR-Turbo und PC geladen: keine Fehlermeldung, keine fehlende Datei. Beide Modelle in allen Fassungen von mehreren Seiten und von unten angesehen. Nicht geprüft: eine echte Quest.

## Werkzeuge

`Quelle/schnee.mjs` und `Quelle/pilz.mjs` sind die Regeln für `Quelle/eckwerte.mjs <Bausatz> <Ziel> <Regeln>`.
