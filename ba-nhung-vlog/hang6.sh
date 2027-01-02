#!/bin/bash
# xuất lại đoạn nổ + đấm của Cas3 trước, rồi chạy tiếp hàng chờ hang6.txt
cd "$(dirname "$0")"; LOG=vo/out/hang.log; echo "$(date +%T) bắt đầu Cas3D" >> $LOG; ./noi_cas3.sh >> $LOG 2>&1; echo "$(date +%T) xong Cas3D" >> $LOG
while read -r D C N K W R; do echo "$(date +%T) bắt đầu $C ($D)" >> $LOG; (cd $D && ./noi.sh $C $N $K $W $R </dev/null) >> $LOG 2>&1; echo "$(date +%T) xong $C ($D)" >> $LOG; done < hang6.txt
