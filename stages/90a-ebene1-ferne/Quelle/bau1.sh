# bau1.sh: alle Listen der Ebene 1 in einem Zug: mischen, nachbessern, Efeu, neue Listen, Regel "weiter weg nie mehr"
S=/arbeit; cd $S; export MESHOPT=$S/mopt/node_modules/meshoptimizer; F=t90/fa; bash t90/misch1.sh > /dev/null
for k in morgenhain_mobil dorf_mobil stage1_neu_mobil wiesenwerk_mobil morgenhain_mobil_plus lebenswelt/w1_mobil; do node t90/nach.mjs $k t90/vorgabe1.json > t90/log/nach_${k//\//_}.txt; done
node t90/efeu.mjs rw_af/v2/assets/dorf_mobil.glb $F/2Z/dorf_mobil_fern.bin $F/x4.bin NH_S_Feld_1,NH_S_Feld_2,NH_S_Fenster,NH_S_Ruine_1,NH_S_Ruine_2,NH_F_Raute,NH_T_Ruine 96 | tail -n 1; cp $F/x4.bin $F/2Z/dorf_mobil_fern.bin
for k in morgenhain_mobil wiesenwerk_mobil morgenhain_mobil_plus; do node t90/neu2.mjs $k t90/plan4.json P4; cp $F/P4/${k}_fern.bin $F/P4/${k}_horizont.bin $F/2Z/; node t90/nach.mjs $k t90/leer.json | head -20; done
# zweiter Durchgang: Sonnenblumen, Pilzhüte, Windmühle, Flint, Menhir; Turmhelme ab 26 m mit der 60-m-Liste
for k in morgenhain_mobil wiesenwerk_mobil; do node t90/neu2.mjs $k t90/plan5.json P5; cp $F/P5/${k}_fern.bin $F/P5/${k}_horizont.bin $F/2Z/; node t90/nach.mjs $k t90/leer.json | head -20; done; node t90/nach.mjs dorf_mobil t90/vorgabe2.json
rm -rf t90/fa/2Zroh; mkdir -p t90/fa/2Zroh/lebenswelt; cp $F/2Z/*.bin $F/2Zroh/; cp $F/2Z/lebenswelt/*.bin $F/2Zroh/lebenswelt/
