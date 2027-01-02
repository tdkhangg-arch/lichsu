import numpy as np, subprocess as s
L=[l.strip().split(" ",1) for l in open("vo/out/phim/ds.txt")]; F={k:r.split("|")[0] for k,r in L}
def ev(y,sr,w=.05): n=int(sr*w); y=y[:len(y)//n*n].reshape(-1,n); return np.sqrt((y**2).mean(1))
for l in open("amnhac/danhsach.txt"):
    k,t=l.split(); z=np.load(f"stem/{t}.npz"); x=(z["vo"]+z["fx"]).mean(1)
    a=np.frombuffer(s.check_output(["ffmpeg","-v","error","-i",F[k],"-vn","-ac","1","-ar","44100","-f","f32le","-"]),np.float32)
    e1,e2=ev(x,44100),ev(a,44100); n=min(len(e1),len(e2)); e1,e2=np.log(e1[:n]+1e-3),np.log(e2[:n]+1e-3)
    c=[np.corrcoef(e1[max(0,d):n+min(0,d)],e2[max(0,-d):n-max(0,d)])[0,1] for d in range(-6,7)]; d=int(np.argmax(c))-6
    db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
    print(k,t,"dai %.2f/%.2f khop %.2f lech %d ms vo %.1f fx %.1f"%(len(x)/44100,len(a)/44100,max(c),d*50,db(z["vo"]),db(z["fx"])),"nhan",[round(float(v),1) for v in z["nhan"]])
