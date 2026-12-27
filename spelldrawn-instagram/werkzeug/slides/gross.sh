#!/bin/bash
# gross.sh <port> <szene> <name> <bild> "<a>" "<la>" <fov>: grosses Bild und Maske des Bosses
cd /tmp/claude-0/s/100718590741/scratchpad/n51/alt/slide; P=$1;R="timeout 200 ../../../studio/r.sh $P"
curl -s "localhost:$P/size?w=540&h=675" >/dev/null
echo "await F.stell('$2');F.vorw($4);return 1" | $R - >/dev/null
curl -s "localhost:$P/size?w=1620&h=2025" >/dev/null
echo "const k=F.kam([$5],[$6],$7);const b=F.bild(k,{png:true});return [b,...F.maske(k)]" | $R $PWD/g_$3_%.png
convert g_$3_0002.png g_$3_0001.png -compose difference -composite -negate -colorspace Gray g_$3_m.png; rm g_$3_0001.png g_$3_0002.png
convert g_$3_0000.png -resize 400x v_$3.jpg; curl -s "localhost:$P/size?w=540&h=675" >/dev/null
