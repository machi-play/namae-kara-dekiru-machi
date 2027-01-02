# contrast of the name / 「〜のまち」 / the marks against the sky that lies behind them (the app's canvas just before the words, and just after)
import json,sys,numpy as np
from PIL import Image
def lin(v):
    v=v/255.0; return np.where(v<=.03928,v/12.92,((v+.055)/1.055)**2.4)
def lum(a): return .2126*lin(a[...,0])+.7152*lin(a[...,1])+.0722*lin(a[...,2])
def hexrgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def con(ink,bg,pre,box,tol=10):
    x0,y0,x1,y1=[int(v) for v in box]; B=bg[y0:y1,x0:x1,:3].astype(float); P=pre[y0:y1,x0:x1,:3].astype(float)
    m=(np.abs(P-ink).max(-1)<=tol)
    if m.sum()<50: return None
    li=float(lum(ink[None,:])[0]); lb=lum(B)[m]; r=(np.maximum(li,lb)+.05)/(np.minimum(li,lb)+.05); r.sort()
    return r[int(len(r)*.1)],float(np.median(r)),int(m.sum())
res={}
for tag in sys.argv[1:]:
    for k in ('now','1','2'):
        try: j=json.load(open('h_%s_%s.json'%(tag,k)))
        except FileNotFoundError: continue
        th=(json.load(open('th.json'))[k] if j['T']['time']=='朝' else None) or json.load(open('th_all.json'))[j['T']['time']]
        bg=np.array(Image.open('h_%s_%s_bg.png'%(tag,k)).convert('RGB')); pre=np.array(Image.open('h_%s_%s_pre.png'%(tag,k)).convert('RGB'))
        ink=hexrgb(th.get('tt',{}).get('ink') or th['ink']); nm=j['nm']; W=1080
        name=con(ink,bg,pre,(W/2-nm['nw']/2,nm['y']-nm['nf'],W/2+nm['nw']/2,nm['y']+nm['nf']*.2))
        who=con(ink,bg,pre,(150,372-52,W-150,372+16))
        mk=con(hexrgb(th['sp']),bg,pre,(0,100,W,230),14)
        f=lambda r:'%.1f (median %.1f)'%(r[0],r[1]) if r else '-'
        print(j['T']['name'],j['T']['time'],k,'| name',f(name),'| 〜のまち',f(who),'| marks',f(mk))
        res[tag+'_'+k]={'name':name and round(float(name[0]),1),'who':who and round(float(who[0]),1),'mk':mk and round(float(mk[0]),1)}
json.dump(res,open('meas.json','w'))
