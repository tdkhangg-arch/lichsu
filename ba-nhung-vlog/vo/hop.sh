#!/bin/bash
# hop.sh [đoạn…]: xuất Shadow-Hop theo 8 đoạn (4 tiến trình song song) rồi ghép tiếng -> out/NAM-CHIEU-MOT-CON-PHO.mp4
N=$(cat out/len); P=${@:-0 1 2 3 4 5 6 7}
echo $P | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'i={}; N='$N'; A=$((N*i/8)); B=$((N*(i+1)/8-1)); sleep $(((i%4)*6)); COMP=Shadow-Hop CC=1 FROM=$A TO=$B OUT=out/tmp-$i.mp4 node render.mjs video > out/r$i.log 2>&1 && mv out/tmp-$i.mp4 out/hop-$i.mp4'
printf "file 'hop-%d.mp4'\n" 0 1 2 3 4 5 6 7 > out/hop.txt; ffmpeg -y -v error -f concat -safe 0 -i out/hop.txt -i out/sfx_hop.wav -c:v copy -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart out/NAM-CHIEU-MOT-CON-PHO.mp4
ls -la out/hop-*.mp4 out/NAM*; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 out/NAM-CHIEU-MOT-CON-PHO.mp4
