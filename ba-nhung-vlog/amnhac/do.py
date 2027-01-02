import wave,numpy as np
q=wave.open("vo/out/phim/tieng-cuoi.wav");r=wave.open("vo/out/phim/nhac-rieng.wav")
B=dict(c8=594.143,modau=0,cas3=1282.621,c6=368.01,c4=263.989,c16=1496.774,c2=132.255,c7=527.327,cas1=1114.965)
def L(w,a,b): w.setpos(int(a*44100)); y=np.frombuffer(w.readframes(int((b-a)*44100)),np.int16)/32768.; return round(20*np.log10(np.sqrt((y**2).mean())+1e-6),1)
for t,a,b,g in (("c8",28.3,31,"cười vỡ đấu trường"),("cas3",20,25,"tối đen"),("cas3",62.9,66,"nổ mặt trời"),("cas3",104,112,"hô ZERO"),("c6",126.35,126.9,"đấm núi"),("c6",129.5,131,"núi nổ"),("c6",132,136,"nắng"),("c4",32.5,32.9,"lặng"),("c16",24,26,"vắng bóng"),("c2",13,16,"ảnh mẹ cháy"),("c2",38.5,40,"vỗ tay"),("c7",45.3,48,"nín"),("c7",50.6,52,"tượng vỡ"),("cas1",20,40,"đánh")): print(g,L(q,B[t]+a,B[t]+b),"nhạc",L(r,B[t]+a,B[t]+b))
