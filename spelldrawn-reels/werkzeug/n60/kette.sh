#!/bin/bash
# kette.sh <warte-log> <port neu> <ebene> <stimmung> <port alt> <js> <szene…>: wartet auf den Dreh, startet die naechste Buehne, probt die Szenen
W=$1;P=$2;E=$3;V=$4;A=$5;J=$6;shift 6;S=/tmp/reelwerkstatt;cd $S/n60;./warte.sh $W;cd $S/n51;rm -f k$P.log;:>q$P.txt
(VAR=$V setsid nohup ../n60/buehne.sh $P $E 1337 $A "kino.js boss.js $J" q$P.txt k$P.log >/dev/null 2>&1 &);for i in $(seq 200);do grep -q BEREIT k$P.log 2>/dev/null&&break;sleep 2;done;tail -4 k$P.log
for n in "$@";do ./probe.sh $P $n .1,.5,.9;done
