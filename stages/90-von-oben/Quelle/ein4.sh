# ein4.sh <Lambda>: Ebene 4 wählen und einsetzen
S=/arbeit; cd $S; export MESHOPT=$S/mopt/node_modules/meshoptimizer EIGEN=1; W=rw_82/v2/assets; A=rw_neu90/v2/assets
python3 t90/plan4.py $1 $2 $3; for p in p4 d4 s4; do node tools/waehl5.mjs t90/$p.json | tail -1; done
node tools/waehl5.mjs t90/a4.json | tail -1; cp t90/v5/a4_mobil_fern.bin $A/arena/a4_mobil_fern.bin.neu && mv $A/arena/a4_mobil_fern.bin.neu $A/arena/a4_mobil_fern.bin
k=duenenglanz_mobil_plus; node tools/rueckdazu.mjs t90/tunnel.json $W/$k.glb t90/v5/${k}_fern.bin $W/${k}_rueck.bin t90/v5/${k}_rueck.bin
node tools/horizrueck.mjs t90/v5/${k}_horizont.bin t90/v5/${k}_rueck.bin t90/v5/x.bin && mv t90/v5/x.bin t90/v5/${k}_horizont.bin; node tools/horizrueck.mjs t90/v5/duenenglanz_mobil_horizont.bin $W/duenenglanz_mobil_rueck.bin t90/v5/x.bin && mv t90/v5/x.bin t90/v5/duenenglanz_mobil_horizont.bin
for f in duenenglanz_mobil_plus_horizont.bin duenenglanz_mobil_horizont.bin stage4_neu_mobil_horizont.bin duenenglanz_mobil_plus_fern.bin duenenglanz_mobil_plus_vor.bin duenenglanz_mobil_plus_rueck.bin duenenglanz_mobil_fern.bin duenenglanz_mobil_vor.bin stage4_neu_mobil_fern.bin; do cp t90/v5/$f $A/$f.neu && mv $A/$f.neu $A/$f; ls -la $A/$f | awk '{print $5,$9}'; done
