#!/bin/bash
# nach.sh <port> <szene> '<F.BED-JSON>' <js>: nur einzelne Kameras einer Szene in gleicher Zeit noch einmal drehen (ueberschreibt die Bilder)
S=/tmp/reelwerkstatt;cd $S/studio;curl -s "localhost:$1/size?w=1080&h=1920" >/dev/null;./r.sh $1 - <$S/n51/$4;echo "F.BED={'$2':$3};return 1"|./r.sh $1 -
echo "try{return await F.drehe('$2')}catch(e){F.kp=null;return e.stack.slice(0,300)}"|timeout 1500 ./r.sh $1 -
