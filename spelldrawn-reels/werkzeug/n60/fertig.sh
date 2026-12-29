#!/bin/bash
# fertig.sh <nr…>: rendern (drei Fassungen), pruefen, Uebersicht bauen
cd /tmp/reelwerkstatt/n60
for n in "$@";do nice -n 5 ../tr/v/bin/python reels/$n.py film 2>&1|tail -1;for p in i t y;do ../tr/v/bin/python pruef.py ${n}_$p & done;wait;./roll.sh $n >/dev/null;done
