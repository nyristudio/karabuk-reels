import json,numpy as np,soundfile as sf,subprocess
SR=44100;rng=np.random.default_rng(3)
W=json.load(open('words.json'));T=lambda i:W[i][1]
v,_=sf.read('v_fast.wav',dtype='float32')
if v.ndim>1:v=v.mean(1)
D=50.93;N=int(D*SR);voice=np.zeros(N,np.float32);voice[int(0.0*SR):int(0.0*SR)+len(v)]=v[:N]
mus=np.zeros(N,np.float32);sfx=np.zeros(N,np.float32)
tt=lambda d:np.arange(int(d*SR))/SR
def put(b,t,x,g=1):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def hit(f=55,d=1.2): t=tt(d);return np.sin(2*np.pi*(f+40*np.exp(-t*18))*t)*np.exp(-t*4.5)+lp(rng.standard_normal(len(t)),40)*np.exp(-t*25)*0.4
def pop(): t=tt(0.16);return np.sin(2*np.pi*np.cumsum(500+1500*t/0.16)/SR)*np.exp(-t*16)*0.35
def ding(f=880): t=tt(0.8);return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*2*t))*np.exp(-t*5)*0.25
def whoosh(): t=tt(0.5);n=lp(rng.standard_normal(len(t)),25);return n*np.sin(np.pi*t/0.5)**2*0.6
def tick(): t=tt(0.05);return np.sin(2*np.pi*2200*t)*np.exp(-t*80)*0.35
def rumble(d): t=tt(d);n=lp(rng.standard_normal(len(t)),300)*8;return n*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)*0.5
def growl(): t=tt(1.2);n=lp(rng.standard_normal(len(t)),12);m=0.6+0.4*np.sin(2*np.pi*28*t);return n*m*np.exp(-t*1.5)*np.minimum(1,t*10)*0.9
# drone bed (tension) 0..25.6, lighter after
t=tt(D);drone=(np.sin(2*np.pi*55*t)+0.5*np.sin(2*np.pi*82.4*t)+0.25*np.sin(2*np.pi*110*t*1.003))*0.18
env=np.ones(N);a=int(T(69)*SR);env[a:]=np.linspace(1,0.45,N-a)
mus+=drone*env
bpm=84;beat=60/bpm;k=0
while k*beat<T(69):
    put(mus,k*beat,hit(),0.55 if k%2==0 else 0.3);k+=1
# hopeful plucks during rules/plan
k=0;notes=[0,4,7,12,7,4]
while T(69)+k*beat/2<D-1.5:
    tt0=T(69)+k*beat/2;f=220*2**(notes[k%6]/12);x=tt(0.6);put(mus,tt0,np.sin(2*np.pi*f*x)*np.exp(-x*6)*0.5,0.35);
    if k%4==0: put(mus,tt0,hit(70,0.8),0.3)
    k+=1
# sfx
put(sfx,T(16)-0.2,rumble(3.2),1);put(sfx,T(41),rumble(2.8),0.8);put(sfx,T(49),growl(),1)
for s in range(3): put(sfx,T(53)+s,tick())
for s in range(20): put(sfx,T(53)+3+s,tick(),0.35) if T(53)+3+s<T(69) else None
for i in [72,78,84,91]: put(sfx,T(i),ding(880 if i<84 else 1175));put(sfx,T(i)+0.05,pop())
for j in range(16): put(sfx,T(91)+j*0.06,pop(),0.4) if j<10 else None
for i in [7,16,20,25,32,41,49,53,58,69,95,108,111,115,124]: put(sfx,T(i)-0.15,whoosh(),0.6)
put(sfx,0.05,hit(45,2.0),0.9)
vabs=lp(np.abs(voice),int(0.15*SR));duck=1-0.55*np.clip(vabs*10,0,1)
fade=np.ones(N);fl=int(1.4*SR);fade[-fl:]=np.linspace(1,0,fl)
mix=voice*1.0+sfx*0.7+mus*duck*0.7*fade;mix/=np.abs(mix).max()/0.95
sf.write('mix.wav',mix,SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-ac','2','-c:a','aac','-b:a','192k','mix.m4a'],check=True)
print('ok')
