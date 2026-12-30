#!/bin/bash
# hang.sh: xuất lần lượt đoạn nối, Bram, Isolde, Wren; chạy lại được (đoạn nào có rồi thì bỏ qua). Tiến độ: out/hang.log
while pgrep -f "tran4.sh 5 6" >/dev/null; do sleep 5; done
x() { echo "$(date +%T) bắt đầu $1"; ./noi.sh "$@" || ./noi.sh "$@"; echo "$(date +%T) xong $1"; }
x Shadow-NoiDong 1193 6 out/sfx_noi.wav NOI-TRAN-ROOK
x Shadow-Bram 3227 14 out/sfx_bram.wav TRAN-BRAM
x Shadow-Isolde 3320 14 out/sfx_isolde.wav TRAN-ISOLDE
x Shadow-Wren 3985 16 out/sfx_wren.wav TRAN-WREN
echo HET
