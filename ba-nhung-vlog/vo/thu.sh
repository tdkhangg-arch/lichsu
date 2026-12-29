#!/bin/bash
# thu.sh: xuất đoạn thử chuyển động (Shadow-Thu) -> out/THU-CHUYEN-DONG.mp4
N=660; rm -f out/thu-?.mp4; seq 0 3 | xargs -P 4 -I{} bash -c 'i={}; N='$N'; sleep $((i*3)); COMP=Shadow-Thu CC=1 FROM=$((N*i/4)) TO=$((N*(i+1)/4-1)) OUT=out/thu-$i.mp4 node render.mjs video > out/t$i.log 2>&1'
printf "file 'thu-%d.mp4'\n" 0 1 2 3 > out/thu.txt; ffmpeg -y -v error -f concat -safe 0 -i out/thu.txt -i out/sfx_thu.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart out/THU-CHUYEN-DONG.mp4; ls -la out/THU-CHUYEN-DONG.mp4
