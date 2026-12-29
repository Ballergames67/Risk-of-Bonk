#!/bin/bash
# probe.sh <port> <szene> "<anteile>" <js…>: Skripte neu laden, Szene proben, Blatt bauen (n60/t/<szene>blatt.jpg)
P=$1;N=$2;A=$3;shift 3;S=/tmp/reelwerkstatt;cd $S/n51;curl -s "localhost:$P/size?w=540&h=960" >/dev/null;rm -f $S/n60/t/${N}*
for j in "$@";do timeout 60 ../studio/r.sh $P - <$j|head -c 400;echo;done
echo "try{return await F.drehe('$N',[$A])}catch(e){F.kp=null;return e.stack.slice(0,600)}"|timeout 170 ../studio/r.sh $P -|head -c 700;echo
cd $S/n60;../tr/v/bin/python blatt.py t/${N}blatt.jpg ${W:-190} ${C:-12} "t/${N}*_*.jpg"
