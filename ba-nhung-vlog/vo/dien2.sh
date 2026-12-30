#!/bin/bash
# dien2.sh: xuất đoạn thử chuyển động (Shadow-Dien2) -> out/BAI-CHIEN-TRUONG-dien-thu.mp4
N=1140; rm -f out/dien2-?.mp4; seq 0 7 | xargs -P 4 -I{} bash -c 'i={}; N='$N'; sleep $(((i%4)*3)); COMP=Shadow-Dien2 CC=1 FROM=$((N*i/8)) TO=$((N*(i+1)/8-1)) OUT=out/dien2-$i.mp4 node render.mjs video > out/d2n$i.log 2>&1'
printf "file 'dien2-%d.mp4'\n" 0 1 2 3 4 5 6 7 > out/dien2.txt; ffmpeg -y -v error -f concat -safe 0 -i out/dien2.txt -i out/sfx_dien2.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart out/BAI-CHIEN-TRUONG-dien-thu.mp4; ls -la out/BAI-CHIEN-TRUONG-dien-thu.mp4
