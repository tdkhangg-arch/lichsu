#!/bin/bash
# Cassian phần 3: chỉ xuất lại đoạn quả cầu lửa nổ + ZERO đấm (khung 3735..4922), hai đầu lấy từ bản cũ (đoạn cũ trong xd3/out/Shadow-Cas3-*.mp4), rồi ghép tiếng mới.
cd "$(dirname "$0")/xd5"; C=Shadow-Cas3; A0=3735; B0=4923; K=${K:-12}; N=$((B0-A0))
seq 0 $((K-1)) | xargs -P 4 -I{} bash -c 'i={}; F=out/moi-$i.mp4; [ -f $F ] && exit 0; A=$(('$A0'+'$N'*i/'$K')); B=$(('$A0'+'$N'*(i+1)/'$K'-1)); sleep $(((i%4)*3)); for k in 1 2 3; do COMP='$C' CC=1 FROM=$A TO=$B OUT=out/tam-$i.mp4 node render.mjs video > out/log-moi-$i.log 2>&1 && mv out/tam-$i.mp4 $F && break; done'
for i in $(seq 0 $((K-1))); do [ -f out/moi-$i.mp4 ] || { echo "THIẾU đoạn $i"; exit 1; }; echo "file 'moi-$i.mp4'"; done > out/moi.txt
for i in $(seq 0 26); do echo "file '../../xd3/out/$C-$i.mp4'"; done > out/cu.txt
ffmpeg -y -v error -f concat -safe 0 -i out/cu.txt -f concat -safe 0 -i out/moi.txt -i out/sfx_cas3.wav -filter_complex "[0:v]split[p][q];[p]trim=end_frame=$A0,setpts=PTS-STARTPTS[a];[q]trim=start_frame=4632,setpts=PTS-STARTPTS[c];[1:v]setpts=PTS-STARTPTS[b];[a][b][c]concat=n=3:v=1:a=0[v]" -map "[v]" -map 2:a -r 60 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 320k -af loudnorm=I=-14:TP=-1.2:LRA=14,aresample=192000,alimiter=limit=0.68:level=0:attack=1:release=60 -ar 48000 -movflags +faststart out/TRAN-CASSIAN-3D.mp4; ls -la out/TRAN-CASSIAN-3D.mp4
