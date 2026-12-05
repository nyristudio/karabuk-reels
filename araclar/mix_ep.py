import json,numpy as np,subprocess,wave,sys
SR=44100; rng=np.random.default_rng(1)
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
tt=lambda dur: np.arange(int(dur*SR))/SR
def popfx(): t=tt(0.18); f=400+1400*t/0.18; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*18)*0.35
def boing(): t=tt(0.7); f=180+120*np.exp(-t*4)*np.sin(2*np.pi*9*t); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5)*0.5
def crack():
    t=tt(0.7); n=rng.standard_normal(len(t)); c=np.zeros(len(t))
    for x in rng.uniform(0,0.4,25): j=int(x*SR); c[j:j+200]+=rng.standard_normal(200)*np.exp(-np.arange(200)/40)
    return n*np.exp(-t*9)*0.35+c*0.6
def clang(): t=tt(1.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in [(523,3),(1187,4),(1771,5),(2533,6)])*0.22
def horn(): t=tt(0.9); s=np.sign(np.sin(2*np.pi*330*t))*0.15+np.sign(np.sin(2*np.pi*415*t))*0.15; e=np.ones(len(t)); e[int(0.4*SR):int(0.5*SR)]=0; return s*e*np.minimum(1,t*30)
def main(dirn):
    d=json.load(open(f'{dirn}/data.json')); T=d['total']; N=int(T*SR)
    voice=np.zeros(N,np.float32); sfx=np.zeros(N,np.float32); mus=np.zeros(N,np.float32)
    def put(buf,t,x,g=1):
        i=int(t*SR); n=min(len(x),N-i)
        if n>0: buf[i:i+n]+=x[:n]*g
    for l in d['lines']: put(voice,l['start'],load(l['file']))
    for f in d['fx']:
        ty=f['type']
        if ty in('label','sticker','icon'): put(sfx,f['t'],popfx())
        elif ty=='burst': put(sfx,f['t'],horn() if 'DÜÜT' in f['text'] else boing())
        elif ty=='phone': put(sfx,f['t']+0.35,clang()); put(sfx,f['t']+0.35,crack())
    put(sfx,d['lines'][-1]['start']+d['lines'][-1].get('takip',3.5),popfx())
    bpm=112; beat=60/bpm; mel=[0,4,7,4,9,7,4,2,0,4,7,9,7,4,2,4]; roots=[0,0,5,7]
    shift=[0,2,-3,5,-1,3,-2,4,1,-4,0][d['ep']['n']%11]
    hz=lambda s: 261.63*2**((s+shift)/12)
    def note(f,dur,kind):
        t=tt(dur)
        if kind=='p': return (np.sin(2*np.pi*f*t)+0.4*np.sin(4*np.pi*f*t)+0.15*np.sin(6*np.pi*f*t))*np.exp(-t*7)
        return np.sin(2*np.pi*f*t)*np.exp(-t*4)*np.minimum(1,t*200)
    k=0
    while k*beat/2<T:
        t0=k*beat/2; bar=(k//8)%4; m=mel[(k+d['ep']['n']*3)%16]+roots[bar]
        if k%2==0 or rng.random()<0.5: put(mus,t0,note(hz(m+12),0.3,'p'),0.18)
        if k%2==0: put(mus,t0,note(hz(roots[bar]-24),beat*0.9,'b'),0.35)
        if k%2==1: n=rng.standard_normal(int(0.04*SR))*np.exp(-np.arange(int(0.04*SR))/300); put(mus,t0,n,0.06)
        k+=1
    env=np.abs(voice); kk=int(0.15*SR); env=np.convolve(env,np.ones(kk)/kk,'same'); duck=1-0.6*np.clip(env*12,0,1)
    fade=np.ones(N); fl=int(1.5*SR); fade[-fl:]=np.linspace(1,0,fl)
    mix=voice+sfx*0.8+mus*duck*0.55*fade; mix/=max(1e-6,np.abs(mix).max()/0.95)
    with wave.open(f'{dirn}/mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{dirn}/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',f'{dirn}/mix.m4a'],check=True)
for a in sys.argv[1:]: main(a)
