# Paket 100: Dorf der Ebene 1 in der Ferne (Brille)

![Wände und Ecken](Bilder-waende.jpg)
![Giebel, Gauben, Dächer, Türme](Bilder-dach.jpg)

Je Zeile von links: volles Modell, main ab 60 m, neu ab 60 m, neu ab 120 m, vergrößert; daneben dieselben vier in Brillengröße. Die Beschriftung in den Bildern sagt „75 m" und „130 m" (Text des Werkzeugs); gerechnet und gezeigt ist aus 60 und etwa 104 m, die ferne Liste also von näher, als sie im Spiel zu sehen ist.

Nur Daten, kein Code: eine Datei. Gerechnet gegen main `994308e`.

## Was anders ist

- 38 von 89 Bauteilen des Dorfs sind geändert.
- **Ab 60 m:** 34 Bauteile haben eine neue Liste, jede mit weniger Dreiecken und im Bildvergleich näher am vollen Modell als main.
- **Ab 120 m:** Bisher hatten nur 14 Bauteile eine eigene Liste für diese Stufe, jetzt sind es 45. Die 31 neuen haben 51 bis 97 % der bisherigen Dreiecke, 7 vorhandene sind ersetzt.
- **Repariert:** Die Hausecke der Blockhäuser (`NH_B_Ecke`) war ab 60 m in zwei Stücke zerrissen. Am Rand des Reetdachs (`NH_D_Reet_L`) und unter dem Erkerturm (`NH_Eckturm`) waren dunkle Lücken.

| Bauteil | main ab 60 m | neu ab 60 m | main ab 120 m | neu ab 120 m |
|---|---:|---:|---:|---:|
| `NH_B_Ecke` | 234 | 208 | 234 | 208 |
| `NH_B_Tuer` | 411 | 407 | 411 | 374 |
| `NH_D_Reet_L` | 172 | 108 | 172 | 87 |
| `NH_F_Ecke` | 144 | 112 | 144 | 112 |
| `NH_F_Tuer` | 391 | 346 | 363 | 201 |
| `NH_First_Schindel_E` | 130 | 125 | 130 | 125 |
| `NH_Gaube_Reet` | 184 | 107 | 184 | 94 |
| `NH_Giebel_F_1` | 371 | 268 | 371 | 191 |
| `NH_Giebel_K_2` | 267 | 235 | 267 | 138 |
| `NH_Kamin_F` | 181 | 174 | 181 | 174 |
| `NH_S_Ruine_1` | 302 | 217 | 302 | 155 |
| `NH_Vordach_Reet` | 348 | 326 | 324 | 178 |
| `NH_D_Schuppe_T` | 213 | 159 | 213 | 109 |
| `NH_D_Reet_R` | 194 | 127 | 194 | 98 |
| `NH_F_Fenster_R` | 384 | 384 (wie main) | 384 | 226 |
| `NH_F_Raute` | 299 | 190 | 299 | 153 |
| `NH_Gaube_Rot` | 192 | 179 | 192 | 153 |
| `NH_Giebel_F_2` | 257 | 197 | 257 | 132 |
| `NH_Giebel_S` | 326 | 205 | 326 | 167 |
| `NH_S_Ruine_2` | 362 | 208 | 362 | 186 |
| `NH_F_Fenster_T` | 376 | 376 (wie main) | 376 | 203 |
| `NH_Giebel_G_1` | 371 | 238 | 371 | 191 |
| `NH_K_Seite` | 311 | 304 | 311 | 231 |
| `NH_S_Feld_2` | 258 | 150 | 258 | 132 |
| `NH_S_Ruine_Tuer` | 368 | 336 | 368 | 231 |
| `NH_T_Helm_Rot` | 1851 | 1410 | 1851 | 1255 |
| `NH_Vordach_Schindel` | 287 | 220 | 193 | 148 |
| `NH_B_Geraet` | 269 | 259 | 269 | 234 |
| `NH_Eckturm` | 1371 | 1307 | 1371 | 995 |
| `NH_F_Kreuz` | 177 | 177 (wie main) | 177 | 142 |
| `NH_F_Seite_T` | 329 | 304 | 329 | 304 |
| `NH_Gaube_Gold` | 192 | 176 | 192 | 153 |
| `NH_Giebel_B` | 596 | 306 | 596 | 306 |
| `NH_Giebel_K_1` | 466 | 410 | 466 | 237 |
| `NH_K_Fenster` | 354 | 354 (wie main) | 354 | 232 |
| `NH_K_Tuer` | 366 | 350 | 366 | 215 |
| `NH_S_Fenster` | 529 | 490 | 529 | 272 |
| `NH_T_Helm_Schuppe` | 2125 | 2062 | 2125 | 2062 |

Alle nicht genannten Teile sind unverändert, auch ihre vorhandenen zweiten Listen.

## Einbauen

`v2/assets/dorf_mobil_horizont.bin` ersetzen (ungepackt). Die fünf Grenzen `[8, 15, 26, 60, 120]` sind schon da. Kein Modell ist geändert, die Kernquader bleiben.

## Gemessen

Ebene 1, Brillen-Fassung, 444 Blicke, Dreiecke je Bild:

| | main | neu |
|---|---:|---:|
| Boden, Mittel | 311.000 | 304.400 |
| Boden, 10 % der Blicke über | 488.000 | 471.000 |
| Boden, schwerster Blick | 662.700 | 640.000 |
| Flug 14 m, Mittel | 334.100 | 326.900 |
| Flug 14 m, 10 % der Blicke über | 527.000 | 512.000 |
| Flug 14 m, schwerster Blick | 653.900 | 634.800 |

## Geprüft

- Aufbau, Zahl und Grenzen der Listen gegen das Modell: 0 Fehler. Keine zweite Liste von main ist verloren gegangen.
- Ebene 1 geladen als Brillen-Fassung und als VR-Turbo: keine Fehlermeldung, keine fehlende Datei.
- Nicht geprüft: eine echte Quest.

## Bekannt

- Bei sieben Bauteilen liegt die Liste ab 120 m im Bildvergleich leicht hinter der von main, die dort bisher weiterlief (3 bis 22 % mehr Abweichung): `NH_F_Fenster_R` (+22 %), `NH_F_Fenster_T` (+15 %), `NH_K_Seite` (+14 %), `NH_B_Tuer` (+11 %), `NH_B_Ecke` (+8 %), `NH_K_Fenster` und `NH_S_Ruine_Tuer` (je +3 %). Zu sehen ist davon vor allem, dass die Blumen in den Fensterkästen fehlen und der Kasten von `NH_K_Fenster` dunkel statt grün ist. Acht Listen mit mehr Abweichung habe ich deshalb nicht übernommen. Wenn eine der sieben im Spiel auffällt, reicht es, für dieses Teil das zweite Paar auf `-1, 0` zu setzen.
- `NH_Holzstoss` ist auf main ab 60 m stark verformt und bleibt es: Meine neue Liste war nicht besser.
- Ebenso bei main geblieben, weil das Ergebnis nicht besser war: `NH_T_Ruine`, `NH_Kamin_S`, `NH_Gaube_Schuppe`, `NH_S_Feld_1`, `NH_S_Tuer`, `NH_B_Feld`.

## Werkzeuge

In `Quelle/`: `haus2.mjs` rechnet die Stufen am Bild (Wände vor allem von außen), `waehl.mjs` und `fest.mjs` wählen aus, `setz.mjs` schreibt die Datei, `tafel.mjs` malt den Vergleich, `zweite.mjs` und `zahl100.mjs` prüfen und zählen gegen main.
