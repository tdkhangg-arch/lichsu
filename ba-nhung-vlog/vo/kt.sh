#!/bin/bash
# kt.sh TỆP TÊN: kiểm tra video đã xuất (số khung, âm lượng, khung đen) và làm bảng ảnh
S=/tmp/claude-0/s/576392345164/scratchpad; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv $1; ls -la $1 | awk '{print $5}'
ffmpeg -hide_banner -nostats -i $1 -af ebur128=peak=true -vf blackdetect=d=0.1:pix_th=0.05 -f null - 2>&1 | grep -E "black_start|^ +I:|Peak:" | sed 's/.*black_start/black_start/' | sort -u | tail -14
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); ffmpeg -v error -y -i $1 -vf "fps=71/$D,scale=320:-1,tile=9x8" -frames:v 1 $S/$2.jpg
