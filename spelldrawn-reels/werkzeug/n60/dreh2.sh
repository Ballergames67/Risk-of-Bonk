#!/bin/bash
# dreh2.sh <port> <log> <szene…>: Szenen nacheinander drehen (Groesse ueber G=1080x1920), nur die Zeiten aus bedarf.json
P=$1;L=$2;shift 2;G=${G:-1080x1920};S=/tmp/reelwerkstatt;cd $S/n60;node spec.cjs >/dev/null;../tr/v/bin/python bedarf.py >/dev/null;cd $S/studio;curl -s "localhost:$P/size?w=${G%x*}&h=${G#*x}" >/dev/null
for n in "$@";do rm -f $S/n60/film/${n}*;python3 $S/n60/gedreht.py $n;timeout 60 ./r.sh $P - <$S/n60/bed_$n.js >/dev/null;rm -f $S/n60/bed_$n.js
echo "try{return await F.drehe('$n')}catch(e){F.kp=null;return '$n FEHLER '+e.stack.slice(0,300)}"|timeout 1500 ./r.sh $P -|cut -c1-420 >>$S/n60/$L;done;echo ENDE >>$S/n60/$L
