#!/bin/bash
# kiểm tra bản cuối rồi chia khúc nhị phân < 390 MB kèm GHEP-PHIM.bat (Windows ghép lại thành đúng một file)
cd "$(dirname "$0")/vo/out/phim"; F=THE-SHADOW-1080p-CUOI.mp4; rm -rf gui; mkdir gui
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=size,bit_rate -of csv=p=0 $F
split -b 385M -d -a 1 --numeric-suffixes=1 $F gui/THE-SHADOW.phan
Z=$(stat -c %s $F); L=$(ls gui | paste -sd+ ); K=""; for x in $(ls gui); do K+="if not exist \"$x\" ( echo THIEU FILE: $x & pause & exit /b 1 )"$'\n'; done
printf '%s' "@echo off
cd /d \"%~dp0\"
echo Dang ghep phim, doi khoang 1 phut...
${K}copy /b $L THE-SHADOW-1080p-CUOI.mp4 >nul
for %%A in (THE-SHADOW-1080p-CUOI.mp4) do if \"%%~zA\"==\"$Z\" ( echo XONG. File phim: THE-SHADOW-1080p-CUOI.mp4 ) else ( echo LOI: file ghep thieu dung luong, hay tai lai cac phan )
pause
" | sed 's/$/\r/' > gui/GHEP-PHIM.bat
cat $(ls gui/THE-SHADOW.phan*) | cmp - $F && echo "ghép lại khớp từng byte"; cat gui/GHEP-PHIM.bat; ls -la gui
