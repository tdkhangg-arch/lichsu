#!/bin/bash
# dien.sh: xuất đoạn thử chuyển động (Shadow-Dien) -> out/NHAN-VAT-3D-dien-thu.mp4
N=900; rm -f out/dien-?.mp4; seq 0 3 | xargs -P 4 -I{} bash -c 'i={}; N='$N'; sleep $((i*3)); COMP=Shadow-Dien CC=1 FROM=$((N*i/4)) TO=$((N*(i+1)/4-1)) OUT=out/dien-$i.mp4 node render.mjs video > out/dn$i.log 2>&1'
printf "file 'dien-%d.mp4'\n" 0 1 2 3 > out/dien.txt; ffmpeg -y -v error -f concat -safe 0 -i out/dien.txt -i out/sfx_dien.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart out/NHAN-VAT-3D-dien-thu.mp4; ls -la out/NHAN-VAT-3D-dien-thu.mp4
