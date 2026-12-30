#!/bin/bash
# xuất trận 2 bản mới
echo "$(date +%T) bắt đầu Shadow-Bram2" >> out/hang.log; ./noi.sh Shadow-Bram2 4829 20 out/sfx_bram2.wav TRAN-BRAM-2 >> out/hang.log 2>&1; echo "$(date +%T) xong Shadow-Bram2" >> out/hang.log
