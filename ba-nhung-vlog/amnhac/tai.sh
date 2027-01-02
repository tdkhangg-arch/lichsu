#!/bin/bash
# tải các tiếng/nhạc đã tạo: lấy đường dẫn trong nhật ký phiên theo mã (ma.txt)
cd "$(dirname "$0")"; J=$(ls -t /root/.claude/projects/-home-user-lichsu/*.jsonl | head -1); R=/root/.claude/projects/-home-user-lichsu/$(basename $J .jsonl)/tool-results
U=$(mktemp); { ls -t $R/*.txt | head -12 | xargs cat; tail -c 30000000 $J; } | grep -oE 'https://elevenlabsusercontent.com/[^" \\]*content.mp3\?Expires=[^" \\]*' | sort -u > $U
while read n m; do [ -s $n.mp3 ] && continue; u=$(grep -m1 "/$m/" $U); [ -n "$u" ] && curl -sf -o $n.mp3 "$u" && echo "ok $n" || echo "chưa $n"; done < ma.txt; rm $U
