k=${1%% *}; IFS='|' read -r f a b v <<< "${1#* }"; C=(); [ -n "$b" ] && C=(-ss $a -to $b)
G=$(ffmpeg -nostats "${C[@]}" -i "$f" -vn -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{printf "%.2f", -15-$2}'); [ -n "$v" ] && G=$v
D=$(python3 -c "
import subprocess,sys
a,b='$a','$b'
d=float(b)-float(a) if b else float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0','$f']).decode().strip().strip(','))
print(round(round(d*60)/60,6))")
ffmpeg -y -v error "${C[@]}" -i "$f" -vn -af "volume=${G}dB,aresample=192000,alimiter=limit=0.7:level=0:attack=2:release=60,aresample=48000,afade=t=in:d=0.03,apad,atrim=0:$D,afade=t=out:d=0.05:st=$(python3 -c "print($D-0.05)")" -ac 2 -c:a pcm_s16le $2/$k.wav; echo $k $D
