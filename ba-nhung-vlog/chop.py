import subprocess,numpy as np,sys
# dem chop sang theo o 8x8: doi chieu >=10% do sang tuong doi, vung toi <0.8, dien tich >=25%
for f in sys.argv[1:]:
  b=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=32:18:flags=area","-pix_fmt","gray","-f","rawvideo","-"],capture_output=True).stdout
  a=(np.frombuffer(b,np.uint8).reshape(-1,576)/255.)**2.2
  N=len(a);rev=np.zeros((N,576))
  for p in range(576):
    ext=a[0,p];dr=0
    for i in range(1,N):
      v=a[i,p]
      if dr>=0 and v>ext: ext=v
      elif dr<=0 and v<ext: ext=v
      if dr>=0 and ext-v>=.1 and v<.8: rev[i,p]=1;dr=-1;ext=v
      elif dr<=0 and v-ext>=.1 and ext<.8: rev[i,p]=1;dr=1;ext=v
  c=np.cumsum(np.vstack([np.zeros((1,576)),rev]),0);w=c[60:]-c[:-60]
  ar=(w>=7).mean(1);print(f,"max dien tich >3 chop/s",ar.max().round(2),"giay vuot 25%:",sorted({round(i/60,1) for i in np.where(ar>.25)[0]}))
