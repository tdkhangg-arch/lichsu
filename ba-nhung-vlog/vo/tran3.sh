#!/bin/bash
# tran3.sh [đoạn…]: xuất trận "ZERO vs ROOK" (Shadow-Tran3) theo 12 đoạn, 4 tiến trình song song, rồi ghép tiếng -> out/ZERO-vs-ROOK-nhan-vat-3D.mp4
N=4320; P=${@:-0 1 2 3 4 5 6 7 8 9 10 11}
echo $P | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'i={}; N='$N'; A=$((N*i/12)); B=$((N*(i+1)/12-1)); sleep $(((i%4)*5)); COMP=Shadow-Tran3 CC=1 FROM=$A TO=$B OUT=out/t3mp-$i.mp4 node render.mjs video > out/t3$i.log 2>&1 && mv out/t3mp-$i.mp4 out/tran3-$i.mp4'
printf "file 'tran3-%d.mp4'\n" $(seq 0 11) > out/tran3.txt; ffmpeg -y -v error -f concat -safe 0 -i out/tran3.txt -i out/sfx_tran3.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart out/ZERO-vs-ROOK-nhan-vat-3D.mp4
ls -la out/tran3-*.mp4 out/ZERO-vs-ROOK-nhan-vat-3D.mp4; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 out/ZERO-vs-ROOK-nhan-vat-3D.mp4
