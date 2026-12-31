#!/bin/bash
# chờ hàng 8 xong rồi xuất đoạn thử sân trường MINKU
cd "$(dirname "$0")"; LOG=vo/out/hang.log; while pgrep -f hang8.sh >/dev/null; do sleep 5; done
while read -r D C N K W R; do echo "$(date +%T) bắt đầu $R" >> $LOG; (cd $D && ./noi.sh $C $N $K $W $R </dev/null) >> $LOG 2>&1; echo "$(date +%T) xong $R" >> $LOG; done < hang9.txt
