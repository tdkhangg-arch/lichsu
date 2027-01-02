#!/bin/bash
# sheet.sh <cột> <ra.jpg> <khung...>: ghép ảnh soát
c=$1; o=$2; shift 2; a=(); for f in "$@"; do a+=(-i out/still-$f.jpg); done; n=$#; r=$(( (n+c-1)/c ))
l=""; for ((i=0;i<n;i++)); do l+="$( [ $i -gt 0 ] && echo '|')$((i%c*960))_$((i/c*540))"; done
ffmpeg -y -loglevel error "${a[@]}" -filter_complex "$(for ((i=0;i<n;i++)); do echo -n "[$i]"; done)xstack=inputs=$n:layout=$l:fill=black" $o
