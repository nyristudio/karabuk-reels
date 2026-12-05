import json,subprocess,sys,re,numpy as np,os
from episodes import EPS
from staging import ST
SR=16000;FPS=30;GAP=0.5;START=1.0
W=json.load(open('raw/words.json'))
def load(f,sr=SR):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def norm(s): return re.sub(r"[^\wçğıöşüÇĞİÖŞÜ']",'',s).lower()
def build(n):
    ep=[e for e in EPS if e['n']==n][0]; st=ST[n]
    os.makedirs(f'ep{n:02d}',exist_ok=True)
    segs={}
    for s in set(x for x,_ in ep['lines']):
        fn=f'raw/{n:02d}_{s}.mp3'; ws=W[fn]; groups=[[]]
        for w in ws:
            if w['text'].startswith('<break') or w['text'].startswith('time=') or w['text']=='/>':
                if groups[-1]: groups.append([])
                continue
            groups[-1].append(w)
        groups=[g for g in groups if g]
        exp=sum(1 for x,_ in ep['lines'] if x==s)
        assert len(groups)==exp,(n,s,len(groups),exp)
        segs[s]=(fn,groups)
    used={k:0 for k in segs}; lines=[]; t=START
    full={s:load(segs[s][0],44100) for s in segs}
    for i,(s,text) in enumerate(ep['lines']):
        fn,groups=segs[s]; g=groups[used[s]]; used[s]+=1
        a0=max(0,g[0]['start']-0.05); a1=g[-1]['end']+0.12
        clip=full[s][int(a0*44100):int(a1*44100)]
        out=f'ep{n:02d}/l{i:02d}.wav'
        import wave
        with wave.open(out,'wb') as wv: wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(44100);wv.writeframes((np.clip(clip,-1,1)*32767).astype(np.int16).tobytes())
        d=len(clip)/44100
        hop=44100//FPS; env=[float(np.sqrt(np.mean(clip[k:k+hop]**2))) if len(clip[k:k+hop]) else 0 for k in range(0,len(clip),hop)]
        m=max(env) or 1; env=[min(1,e/m*1.6) for e in env]
        words=[[w['text'],w['start']-a0,w['end']-a0] for w in g]
        cast=st.get('over',{}).get(i,st['cast'])
        opt=st.get('opt',{}).get(i,{})
        if st.get('flex',{}).get(i): opt={**opt,st['flex'][i]:{'flex':1}}
        lines.append(dict(i=i,s=s,text=text,start=t,dur=d,env=env,words=words,file=out,cast=cast,opt=opt,bg=ep['bg']))
        t+=d+GAP
    last=lines[-1]
    for w in last['words']:
        if norm(w[0]).startswith('takip'): last['takip']=w[1]
    total=t+2.6
    fx=[]
    for f in st['fx']:
        l=lines[f['line']]
        if isinstance(f['at'],(int,float)): at=l['start']+f['at']
        else:
            k=norm(f['at']); hit=[w for w in l['words'] if norm(w[0]).startswith(k) or k in norm(w[0])]
            assert hit,(n,f)
            at=l['start']+hit[0][1]
        e={k:v for k,v in f.items() if k not in('line','at','until_line','keep')}; e['t']=at
        if 'until_line' in f: e['until']=lines[f['until_line']]['start']
        elif f.get('keep'): e['until']=last['start']-0.15
        fx.append(e)
    data=dict(lines=lines,total=total,fps=FPS,fx=fx,cuts=[],ep=dict(n=n,title=ep['title'],tag=ep['tag'],slug=ep['slug']))
    json.dump(data,open(f'ep{n:02d}/data.json','w'),ensure_ascii=False)
    return total
if __name__=='__main__':
    for n in ([int(a) for a in sys.argv[1:]] or [e['n'] for e in EPS]):
        print(n,round(build(n),1))
