#!/bin/bash
# roll.sh <nr>: drei Fassungen als Einzelbilder untereinander + Lautheit, Laenge, Format
cd /tmp/reelwerkstatt/n60;for n in "$@";do for p in i t y;do ffmpeg -v error -y -i out/${n}_$p.mp4 -vf "fps=1.4,scale=150:-1,tile=16x1" -frames:v 1 t/r_${n}_$p.png & done;wait;ffmpeg -v error -y -i t/r_${n}_i.png -i t/r_${n}_t.png -i t/r_${n}_y.png -filter_complex vstack=3 -q:v 3 t/R_$n.jpg;rm t/r_${n}_?.png
for p in i t y;do echo "$n $p $(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 out/${n}_$p.mp4|tr '\n' ' ') $(ffmpeg -hide_banner -i out/${n}_$p.mp4 -af ebur128=peak=true -f null - 2>&1|grep -E '^ +(I|Peak):'|tr -s ' '|tr '\n' ' ')" & done;wait;done
