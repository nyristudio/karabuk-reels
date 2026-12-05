import json, subprocess, numpy as np, re
from lines import L
FPS=30; GAP=0.32; START=1.0
lines=[]; t=START
for i,(s,txt) in enumerate(L):
    f=f'el/{i:02d}.mp3'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    d=len(a)/16000
    hop=16000//FPS; env=[float(np.sqrt(np.mean(a[k:k+hop]**2))) if len(a[k:k+hop]) else 0 for k in range(0,len(a),hop)]
    m=max(env); env=[min(1,e/m*1.6) for e in env]
    # word timings weighted by length over voiced region
    words=txt.split(); w=np.array([len(x)+2 for x in words],float); cs=np.concatenate([[0],np.cumsum(w)])/w.sum()
    span=d*0.97; wt=[[words[k],cs[k]*span,cs[k+1]*span] for k in range(len(words))]
    lines.append(dict(i=i,s=s,text=txt,start=t,dur=d,env=env,words=wt,file=f))
    t+=d+GAP
    if i in (7,): t+=0.25
total=t+1.6
json.dump(dict(lines=lines,total=total,fps=FPS),open('data.json','w'),ensure_ascii=False)
print(total); [print(i['i'],round(i['start'],2),round(i['dur'],2)) for i in lines]
