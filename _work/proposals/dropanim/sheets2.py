import json, glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/dropanim/'; Q=D+'q/'
FP='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; F=ImageFont.truetype(FP,22); FS=ImageFont.truetype(FP,15)
R=json.load(open(Q+'seq.json')); NAMES=['現在','なめらか','ふわっと','ぽよん','波のように','地面から']
BG=(255,247,234); INK=(74,47,24); ACC=(138,74,18)
T=1; TW=150
def crop(im): w,h=im.size; return im.crop((0,0,w,int(h*.86)))
cols=[]
def pick(v):
    s=R[f'v{v}_t{T}']; rec=s['rec']; st=s['sum']['step']; go=rec[0]['now']-st
    t=lambda r:(r['now']-go)/1000
    ds=(rec[[i for i,r in enumerate(rec) if r.get('startAt')][0]]['startAt']-go)/1000
    de=(rec[[i for i,r in enumerate(rec) if r.get('doneAt')][0]]['doneAt']-go)/1000
    want=[('つくっています',.6),('名前',2.6),('幕が上がる',ds+.1)]+[(f'降りる {int(f*100)}%',ds+f*(de-ds)) for f in (.15,.3,.45,.6,.75,.9)]+[('できました',de+.3),('できました',de+1.3)]
    out=[]
    for lab,tt in want:
        i=min(range(len(rec)),key=lambda k:abs(t(rec[k])-tt)); out.append((lab,t(rec[i]),Q+f'v{v}_t{T}_{i:03d}.png'))
    return out,ds,de
rows=[(v,)+pick(v) for v in range(6) if f'v{v}_t{T}' in R]
sample=crop(Image.open(rows[0][1][0][2])); TH=int(TW*sample.size[1]/sample.size[0])
LW=150; HH=70; n=len(rows[0][1])
img=Image.new('RGB',(LW+n*(TW+4)+10,HH+len(rows)*(TH+30)+10),BG); d=ImageDraw.Draw(img)
d.text((10,10),'「まちをつくる」を押してからの流れ（花畑のまち・速さ1.0）：つくっています → 降りる → できました',font=F,fill=ACC)
for c,(lab,_,_) in enumerate(rows[0][1]): d.text((LW+c*(TW+4)+3,HH-24),lab,font=FS,fill=INK)
y=HH
for v,cells,ds,de in rows:
    d.text((10,y+TH//2-20),f'{v} {NAMES[v]}',font=F,fill=INK); d.text((10,y+TH//2+8),f'降りる {de-ds:.2f}秒',font=FS,fill=(120,90,60))
    for c,(lab,tt,f) in enumerate(cells):
        img.paste(crop(Image.open(f)).resize((TW,TH),Image.LANCZOS),(LW+c*(TW+4),y)); d.text((LW+c*(TW+4)+3,y+TH+3),f'{tt:.1f}秒',font=FS,fill=(120,90,60))
    y+=TH+30
img.save(D+'preview.png',optimize=True); print('preview',img.size)
for v in range(6):
    fs=sorted(glob.glob(Q+f'v{v}_t{T}_*.png'))
    if not fs: continue
    tmp=Q+f'wc{v}/'; os.makedirs(tmp,exist_ok=True)
    for k,f in enumerate(fs):
        im=crop(Image.open(f)); im.resize((480,int(480*im.size[1]/im.size[0])),Image.LANCZOS).save(tmp+f'{k:03d}.png')
    fr=str(round(1000/R[f'v{v}_t{T}']['sum']['step']))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',fr,'-i',tmp+'%03d.png','-loop','0','-c:v','libwebp_anim','-quality','65',D+f'anim_v{v}.webp'],check=True)
    print('webp',v,len(fs),os.path.getsize(D+f'anim_v{v}.webp'))
# plants: v1 on the hilly town, modes A–D
QP=D+'qp/'; RP=json.load(open(QP+'seq.json')); PN={'A':'A 一緒に落とす','B':'B 落とさない','C':'C その場で生える','D':'D 最後にまとめて'}
keys=[('A','v1_t2'),('B','v1_t2_pB'),('C','v1_t2_pC'),('D','v1_t2_pD')]
times=[2.3,2.6,2.9,3.2,3.5,3.8,4.1,4.4,4.7,5.0]
def cropc(im): w,h=im.size; return im.crop((int(w*.05),0,int(w*.75),int(h*.7)))
s0=cropc(Image.open(QP+'v1_t2_000.png')); TW2=170; TH2=int(TW2*s0.size[1]/s0.size[0])
img=Image.new('RGB',(200+len(times)*(TW2+4),70+len(keys)*(TH2+26)),BG); d=ImageDraw.Draw(img)
d.text((10,10),'植物の出かた（1 なめらか・速さ1.0・山あいのまち）',font=F,fill=ACC)
for c,tt in enumerate(times): d.text((200+c*(TW2+4)+3,46),f'{tt:.1f}秒',font=FS,fill=INK)
y=70
for pm,k in keys:
    rec=RP[k]['rec']; st=RP[k]['sum']['step']; go=rec[0]['now']-st
    d.text((10,y+TH2//2-10),PN[pm],font=F,fill=INK)
    for c,tt in enumerate(times):
        i=min(range(len(rec)),key=lambda q:abs((rec[q]['now']-go)/1000-tt)); f=QP+(f'{k}_{i:03d}.png')
        img.paste(cropc(Image.open(f)).resize((TW2,TH2),Image.LANCZOS),(200+c*(TW2+4),y))
    y+=TH2+26
img.save(D+'plants.png',optimize=True); print('plants',img.size)
for pm,k in keys:
    fs=sorted(glob.glob(QP+k+'_[0-9]*.png')); tmp=QP+f'wc_{pm}/'; os.makedirs(tmp,exist_ok=True)
    for j,f in enumerate(fs):
        im=crop(Image.open(f)); im.resize((480,int(480*im.size[1]/im.size[0])),Image.LANCZOS).save(tmp+f'{j:03d}.png')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','5','-i',tmp+'%03d.png','-loop','0','-c:v','libwebp_anim','-quality','65',D+f'anim_plant{pm}.webp'],check=True)
    print('webp plant',pm,len(fs))
