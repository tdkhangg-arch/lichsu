import numpy as np, subprocess, glob, os
SR=44100
for f in sorted(glob.glob("amnhac/nhac/*.mp3")):
    y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","2","-ar","44100","-f","f32le","-"]),np.float32).reshape(-1,2)
    n=2*SR; e=[20*np.log10(np.sqrt((y[i:i+n]**2).mean())+1e-5) for i in range(0,len(y)-n//2,n)]
    print(os.path.basename(f)[:-4],"%.1fs pk%.2f"%(len(y)/SR,np.abs(y).max())," ".join("%d"%-v for v in e))
z=np.load("amnhac/mau/phale_0.npy").mean(1);F=np.abs(np.fft.rfft(z*np.hanning(len(z))));q=np.fft.rfftfreq(len(z),1/SR);o=[]
for _ in range(8):
    i=int(F.argmax());o.append((round(q[i],1),round(float(F[i]),1)));F[max(0,i-40):i+40]=0
print("phale",o)
