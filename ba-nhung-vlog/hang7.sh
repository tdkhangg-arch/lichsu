#!/bin/bash
# xuất ba trận có hiệu ứng đòn quyết định (caotrao.ts): hang7.txt
cd "$(dirname "$0")"; LOG=vo/out/hang.log
while read -r D C N K W R; do echo "$(date +%T) bắt đầu $R" >> $LOG; (cd $D && ./noi.sh $C $N $K $W $R </dev/null) >> $LOG 2>&1; echo "$(date +%T) xong $R" >> $LOG; done < hang7.txt
