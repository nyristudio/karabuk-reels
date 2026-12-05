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
    # Yumuşak fon (2026-12-05 kullanıcı isteği: eski zıplayan döngü sinir bozucuydu) — sakin akorlar + seyrek tını
    bpm=84; beat=60/bpm; shift=[0,2,-3,5,-1,3,-2,4,1,-4,0][d['ep']['n']%11]
    hz=lambda s: 220.0*2**((s+shift)/12)
    chords=[[0,4,7],[-3,0,4],[-7,-3,0],[-5,-1,2]]  # I vi IV V
    bar=beat*4; k=0
    while k*bar<T:
        ch=chords[k%4]; t=tt(bar+0.5); env=np.minimum(1,t/0.8)*np.exp(-np.maximum(0,t-bar)*4)
        pad=sum(np.sin(2*np.pi*hz(s)*t)+0.3*np.sin(2*np.pi*hz(s)*2.003*t) for s in ch)/len(ch)
        put(mus,k*bar,pad*env,0.10)
        for j,s in enumerate([ch[0]+12,ch[2]+12,ch[1]+12]):
            if rng.random()<0.7:
                tp=tt(1.2); put(mus,k*bar+j*beat*1.33,np.sin(2*np.pi*hz(s)*tp)*np.exp(-tp*3.5)*0.6,0.07)
        k+=1
    env=np.abs(voice); kk=int(0.15*SR); env=np.convolve(env,np.ones(kk)/kk,'same'); duck=1-0.6*np.clip(env*12,0,1)
    fade=np.ones(N); fl=int(1.5*SR); fade[-fl:]=np.linspace(1,0,fl)
    mix=voice+sfx*0.7+mus*duck*0.8*fade; mix/=max(1e-6,np.abs(mix).max()/0.95)
    with wave.open(f'{dirn}/mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{dirn}/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-ac','2','-c:a','aac','-b:a','192k',f'{dirn}/mix.m4a'],check=True)
for a in sys.argv[1:]: main(a)
