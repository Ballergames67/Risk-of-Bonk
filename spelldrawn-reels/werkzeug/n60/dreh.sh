#!/bin/bash
# dreh.sh <port> <log> <szene…>: Szenen nacheinander in 1080x1920 drehen
P=$1;L=$2;shift 2;S=/tmp/reelwerkstatt;cd $S/studio;curl -s "localhost:$P/size?w=1080&h=1920" >/dev/null
for n in "$@";do rm -f $S/n60/film/${n}*;echo "try{return await F.drehe('$n')}catch(e){F.kp=null;return '$n FEHLER '+e.stack.slice(0,300)}"|timeout 1500 ./r.sh $P -|cut -c1-420 >>$S/n60/$L;done;echo ENDE >>$S/n60/$L
