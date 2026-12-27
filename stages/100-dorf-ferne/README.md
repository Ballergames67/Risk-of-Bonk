# Paket 100: zurückgezogen, bitte nicht einbauen

`dorf_mobil_horizont.bin` bleibt auf dem Stand vor diesem Paket.

**Grund:** Das Spiel zeichnet den Dorfstoff `NH` einseitig (`toLambert` in `assets.js`), mein Messwerkzeug hat ihn beidseitig gezeichnet, weil es in der `.glb` so steht. Dadurch habe ich Dreiecke weggelassen, die man im Spiel braucht: Am Reetdach fehlte der Rand, am Erkerturm und an den Turmhelmen fehlten Schindeln, an den Giebeln Flächen. Einseitig nachgemessen sind fast alle geänderten Teile schlechter als main.

Aufgefallen ist es erst im Spielvergleich nach dem Push. Die Bildtafeln dieses Ordners sind entfernt, weil sie den Fehler nicht zeigten.

In `Quelle/haus.html` ist der Fehler behoben: Stoffe werden dort jetzt so gezeichnet wie im Spiel.
