# ein2.sh <kopie> [Kits]: Fassungen aus t90/fa/2Z einsetzen (Horizontlisten auf die Ecken nach rueckseiten() umgeschrieben)
S=/arbeit; cd $S; export MESHOPT=$S/mopt/node_modules/meshoptimizer; A=$1/v2/assets; V=t90/fa/2Z
for z in ${2:-morgenhain_mobil dorf_mobil stage1_neu_mobil wiesenwerk_mobil morgenhain_mobil_plus lebenswelt/w1_mobil laubwerk_mobil}; do [ -f $V/${z}_horizont.bin ] || continue; r=$A/${z}_rueck.bin
 if [ -f $r ]; then node tools/horizrueck.mjs $V/${z}_horizont.bin $r $V/x.bin | sed 's/.*Eintr/  Eintr/' && mv $V/x.bin $V/${z}_horizont.bin; fi
 for e in fern horizont; do cp $V/${z}_$e.bin $A/${z}_$e.bin.neu && mv $A/${z}_$e.bin.neu $A/${z}_$e.bin; ls -la $A/${z}_$e.bin | awk '{print $5,$9}'; done; done
