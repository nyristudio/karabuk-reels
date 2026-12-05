import json,numpy as np,subprocess,wave
d=json.load(open('data.json')); SR=44100; T=d['total']; N=int(T*SR)
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
voice=np.zeros(N,np.float32); sfx=np.zeros(N,np.float32)
for l in d['lines']:
    a=load(l['file']); i=int(l['start']*SR); voice[i:i+len(a)]+=a[:N-i]
def put(buf,t,x,g=1):
    i=int(t*SR); n=min(len(x),N-i); buf[i:i+n]+=x[:n]*g
tt=lambda dur: np.arange(int(dur*SR))/SR
rng=np.random.default_rng(1)
def clang(): t=tt(1.6); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in [(523,3),(1187,4),(1771,5),(2533,6),(3411,8)])*0.25
def crack():
    t=tt(0.7); n=rng.standard_normal(len(t)); env=np.exp(-t*9); 
    clicks=np.zeros(len(t)); 
    for c in rng.uniform(0,0.4,25): j=int(c*SR); clicks[j:j+200]+=rng.standard_normal(200)*np.exp(-np.arange(200)/40)
    return (n*env*0.35+clicks*0.6)
def boing(): t=tt(0.8); f=180+120*np.exp(-t*4)*np.sin(2*np.pi*9*t); ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-t*3.5)*0.6
def popfx(): t=tt(0.18); f=400+1400*t/0.18; ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-t*18)*0.35
def whoosh(): t=tt(0.6); n=rng.standard_normal(len(t)); n=np.convolve(n,np.ones(30)/30,'same'); return n*np.sin(np.pi*t/0.6)**2*0.5
def tick(): t=tt(0.12); return np.sin(2*np.pi*1600*t)*np.exp(-t*40)*0.3
L=d['lines']
s8=L[8]['start']; hit=s8+3.58+0.38
put(sfx,hit,clang()); put(sfx,hit,crack()); put(sfx,s8+5.63,crack(),1.3)
put(sfx,L[10]['start']+3.74,boing())
put(sfx,L[2]['start']+3.35,popfx()); put(sfx,L[3]['start'],popfx())
for o in (0.4,2.23,3.99): put(sfx,L[6]['start']+o,popfx())
put(sfx,s8+4.38,tick(),1); put(sfx,s8+5.63,popfx())
for ct in (s8-0.25-0.3, s8+L[8]['dur']+0.2-0.3, L[11]['start']-0.15-0.3): put(sfx,ct,whoosh())
put(sfx,L[11]['start']+3.5,popfx())
# music: bouncy loop 112bpm
bpm=112; beat=60/bpm; mus=np.zeros(N,np.float32)
def note(f,dur,kind='pluck'):
    t=tt(dur)
    if kind=='pluck': return (np.sin(2*np.pi*f*t)+0.4*np.sin(4*np.pi*f*t)+0.15*np.sin(6*np.pi*f*t))*np.exp(-t*7)
    if kind=='bass': return np.sin(2*np.pi*f*t)*np.exp(-t*4)*np.minimum(1,t*200)
mel=[0,4,7,4, 9,7,4,2, 0,4,7,9, 7,4,2,4]
roots=[0,0,5,7]
def hz(semi,base=261.63): return base*2**(semi/12)
nb=int(T/beat*2)+2
for k in range(nb):
    t0=k*beat/2
    if t0>T: break
    bar=(k//8)%4
    m=mel[k%16]+roots[bar]
    if k%2==0 or rng.random()<0.5: put(mus,t0,note(hz(m+12),0.3),0.18)
    if k%2==0: put(mus,t0,note(hz(roots[bar]-24),beat*0.9,'bass'),0.35)
    if k%2==1: n=rng.standard_normal(int(0.04*SR))*np.exp(-np.arange(int(0.04*SR))/300); put(mus,t0,n,0.06)
# duck music under voice
env=np.abs(voice); k=int(0.15*SR); env=np.convolve(env,np.ones(k)/k,'same'); duck=1-0.6*np.clip(env*12,0,1)
fade=np.ones(N); fl=int(1.5*SR); fade[-fl:]=np.linspace(1,0,fl)
mixd=voice*1.0+sfx*0.8+mus*duck*0.55*fade
mixd/=max(1e-6,np.abs(mixd).max()/0.95)
with wave.open('mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mixd*32767).astype(np.int16).tobytes())
print('ok',T)
