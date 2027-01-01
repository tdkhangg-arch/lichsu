import subprocess as s,wave,glob,sys,numpy as np
S,F=sys.argv[1:3]
W=sorted(glob.glob(S+"/am/[0-9][0-9].wav"));D=[wave.open(w).getnframes()/48000 for w in W]
L=[l.strip().split(" ",1)[1].split("|") for l in open("vo/out/phim/ds.txt")]
p=np.array(sorted(float(x.strip(",")) for x in s.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","packet=pts_time","-of","csv=p=0",F]).decode().split() if x.strip(",")))
def fr(f,ss,n):
    b=s.check_output(["ffmpeg","-v","error","-ss",f"{max(ss,0):.4f}","-i",f,"-fps_mode","passthrough","-frames:v",str(n),"-vf","scale=160:90,format=gray","-f","rawvideo","-"])
    return np.frombuffer(b,np.uint8).reshape(-1,90,160).astype(np.float32)
st=[0.0];e=D[0]
for k in range(1,len(W)):
    i0=int(np.searchsorted(p,e-.06));ss=p[i0]-.004
    A=fr(F,ss,26);f,a=L[k][0],float(L[k][1] or 0);R=fr(f,a+(.0 if a==0 else .002),8)
    # khung i của phim khớp chuỗi 8 khung đầu của phần k
    c=[np.mean([np.abs(A[i+j]-R[j]).mean() for j in range(min(8,len(R)))]) for i in range(len(A)-8)]
    i=int(np.argmin(c));t=p[i0+i];d=np.abs(A[i]-A[i-1]).mean() if i else -1
    st.append(t);print(k,f.split("/")[-1],"du kien %.3f that %.3f lech %.0f ms sai %.2f cat %.1f"%(e,t,(t-e)*1000,c[i],d));e=t+D[k]
print("ket thuc",e,"hinh",p[-1]+1/60)
o=wave.open(S+"/am/dung.wav","wb");o.setparams(wave.open(W[0]).getparams());pos=0
for w,t in zip(W,st):
    r=wave.open(w);g=round(t*48000)-pos
    if g>0:o.writeframes(b"\0"*4*g);pos+=g
    d=r.readframes(r.getnframes());o.writeframes(d);pos+=len(d)//4
