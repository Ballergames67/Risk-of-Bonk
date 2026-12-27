# ein5.sh <kopie> <ebene> <λ0,λ1,λ2,λ3> <Fassungen>: mischen und in <kopie> einsetzen
S=/arbeit; cd $S; export MESHOPT=$S/mopt/node_modules/meshoptimizer; A=$1/v2/assets; V=t90/fa/E; python3 t90/misch.py $2 $3 $4
[ $2 = 2 ] && L="reifkrone_mobil:reifkrone_mobil reifkrone_mobil_plus:reifkrone_mobil_plus stage2_neu_mobil:stage2_neu_mobil w2_mobil:lebenswelt/w2_mobil" || L="duenenglanz_mobil:duenenglanz_mobil duenenglanz_mobil_plus:duenenglanz_mobil_plus stage4_neu_mobil:stage4_neu_mobil"
for k in $L; do a=${k%%:*}; z=${k##*:}; r=$A/${z}_rueck.bin; if [ -f $r ]; then node tools/horizrueck.mjs $V/${a}_horizont.bin $r $V/x.bin | sed 's/.*Eintr/  Eintr/' && mv $V/x.bin $V/${a}_horizont.bin; fi
 for e in fern horizont vor; do [ $e = vor ] && [ ! -f $A/${z}_vor.bin ] && continue; cp $V/${a}_$e.bin $A/${z}_$e.bin.neu && mv $A/${z}_$e.bin.neu $A/${z}_$e.bin; ls -la $A/${z}_$e.bin | awk '{print $5,$9}'; done; done
