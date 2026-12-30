#!/bin/bash
# hàng chờ: Isolde2 -> sửa lốc Bram2 -> Wren2 (thêm việc: ghi "THUMUC COMP KHUNG DOAN TIENG TEN" vào hang5.txt)
cd "$(dirname "$0")"; LOG=vo/out/hang.log; until grep -q "xong Shadow-Isolde2" $LOG; do sleep 5; done
n=1; while true; do L=$(sed -n ${n}p hang5.txt); if [ -z "$L" ]; then sleep 10; continue; fi; [ "$L" = HET ] && break; set -- $L; echo "$(date +%T) bắt đầu $2 ($1)" >> $LOG; (cd $1 && ./noi.sh $2 $3 $4 $5 $6) >> $LOG 2>&1; echo "$(date +%T) xong $2 ($1)" >> $LOG; n=$((n+1)); done
