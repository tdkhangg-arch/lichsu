#!/bin/bash
# tran4.sh [đoạn…]: xuất trọn trận "ZERO vs ROOK" (Shadow-Tran4, 96,78 giây) theo 16 đoạn, 4 tiến trình song song. tran4.sh ghep: chỉ ghép hình với tiếng.
N=5860; if [ "$1" != ghep ]; then P=${@:-$(seq 0 15)}
echo $P | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'i={}; N='$N'; A=$((N*i/16)); B=$((N*(i+1)/16-1)); sleep $(((i%4)*4)); for k in 1 2; do COMP=Shadow-Tran4 CC=1 FROM=$A TO=$B OUT=out/t4mp-$i.mp4 node render.mjs video > out/t4$i.log 2>&1 && mv out/t4mp-$i.mp4 out/tran4-$i.mp4 && break; done'; fi
printf "file 'tran4-%d.mp4'\n" $(seq 0 15) > out/tran4.txt; ffmpeg -y -v error -f concat -safe 0 -i out/tran4.txt -i out/sfx_tran4.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 320k -af loudnorm=I=-14:TP=-1.2:LRA=14,aresample=192000,alimiter=limit=0.8:level=0:attack=2:release=60 -ar 48000 -shortest -movflags +faststart out/TRAN-ROOK-tron-ven.mp4
ls -la out/TRAN-ROOK-tron-ven.mp4; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 out/TRAN-ROOK-tron-ven.mp4
