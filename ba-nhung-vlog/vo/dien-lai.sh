#!/bin/bash
# dien-lai.sh đoạn…: xuất lại vài đoạn (0..3) của Shadow-Dien rồi ghép
echo $@ | tr ' ' '\n' | xargs -P 2 -I{} bash -c 'i={}; N=900; COMP=Shadow-Dien CC=1 FROM=$((N*i/4)) TO=$((N*(i+1)/4-1)) OUT=out/dien-$i.mp4 node render.mjs video > out/dn$i.log 2>&1'
ffmpeg -y -v error -f concat -safe 0 -i out/dien.txt -i out/sfx_dien.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart out/NHAN-VAT-3D-dien-thu.mp4
