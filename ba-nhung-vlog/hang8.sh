#!/bin/bash
# xuất phần mở màn bản ZERO 16 tuổi
cd "$(dirname "$0")"; LOG=vo/out/hang.log
while read -r D C N K W R; do echo "$(date +%T) bắt đầu $R" >> $LOG; (cd $D && ./noi.sh $C $N $K $W $R </dev/null) >> $LOG 2>&1; echo "$(date +%T) xong $R" >> $LOG; done < hang8.txt
