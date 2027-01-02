#!/bin/bash
# chờ hàng 9 xong rồi xuất các chương ở trường
cd "$(dirname "$0")"; LOG=vo/out/hang.log; while pgrep -f hang9.sh >/dev/null; do sleep 5; done
while read -r D C N K W R; do echo "$(date +%T) bắt đầu $R" >> $LOG; (cd $D && ./noi.sh $C $N $K $W $R </dev/null) >> $LOG 2>&1; echo "$(date +%T) xong $R" >> $LOG; done < hang10.txt
