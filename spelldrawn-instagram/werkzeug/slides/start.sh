#!/bin/bash
# start.sh <port> <ebene> <seed> <zusatzskripte...>
S=/tmp/claude-0/s/100718590741/scratchpad;P=$1;E=$2;SD=$3;shift 3;cd $S/studio
NOAA=1 SWIFTSHADER_THREADS=4 SWIFTSHADER_SUSTAINED_THREADS=4 nohup node studio.cjs $P $E $SD - 540 675 >$S/n51/alt/slide/st$E.log 2>&1 &
for i in $(seq 150);do grep -qE "Bühne bereit|ABBRUCH" $S/n51/alt/slide/st$E.log&&break;sleep 1;done;cd $S/n51
for j in ../n30/szw0.js buehne.js ../studio/ego.js ichsicht.js welt.js luft.js stumm.js putz.js flug.js wechsel.js welten.js "$@" alt/slide/steh.js;do r=$(timeout 100 ../studio/r.sh $P - <$j|head -c 200);case "$r" in *FEHLER*) echo "$j $r";;esac;done;echo "BEREIT $P $(tail -1 $S/n51/alt/slide/st$E.log)"
