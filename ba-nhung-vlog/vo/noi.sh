#!/bin/bash
# noi.sh COMP SỐ_KHUNG SỐ_ĐOẠN TỆP_TIẾNG TÊN_RA [ghep]: xuất một cảnh theo đoạn, 3 tiến trình song song, ghép tiếng. Đoạn đã có thì bỏ qua (xoá out/<COMP>-*.mp4 để làm lại).
find /tmp -maxdepth 1 -name "remotion-webpack-bundle-*" -mmin +180 -exec rm -rf {} + 2>/dev/null # dọn gói dựng cũ, không thì đầy ổ
C=$1; N=$2; K=$3; W=$4; R=$5; if [ "$6" != ghep ]; then
seq 0 $((K-1)) | xargs -P ${SONG:-4} -I{} bash -c 'i={}; C='$C'; N='$N'; K='$K'; F=out/$C-$i.mp4; [ -f $F ] && exit 0; A=$((N*i/K)); B=$((N*(i+1)/K-1)); sleep $(((i%4)*4)); for k in 1 2 3; do COMP=$C CC=1 FROM=$A TO=$B OUT=out/tam-$C-$i.mp4 node render.mjs video > out/log-$C-$i.log 2>&1 && mv out/tam-$C-$i.mp4 $F && break; done'; fi
for i in $(seq 0 $((K-1))); do [ -f out/$C-$i.mp4 ] || { echo "THIẾU đoạn $i"; exit 1; }; echo "file '$C-$i.mp4'"; done > out/$C.txt
ffmpeg -y -v error -f concat -safe 0 -i out/$C.txt -i $W -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 320k -af loudnorm=I=-14:TP=-1.2:LRA=14,aresample=192000,alimiter=limit=0.68:level=0:attack=2:release=60 -ar 48000 -shortest -movflags +faststart out/$R.mp4; ls -la out/$R.mp4
