# web/ = index.html (cards) + live.html (3D) + img/*.jpg + preview.png   (revision 2: designs 0, 1a-1d, 3a-3c (+ winter B), 4; 2 not adopted)
import json,os,shutil,glob,statistics
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/mountain/';W=D+'web/'
shutil.rmtree(W+'img',ignore_errors=True);os.makedirs(W+'img',exist_ok=True)
M=json.load(open(D+'meta.json',encoding='utf-8'))
CK=[];[CK.extend(json.load(open(D+f'check_{t}.json',encoding='utf-8'))) for t in ('嶺','峠路','山田')]
json.dump(CK,open(D+'check_out.json','w'),ensure_ascii=False)
SRC={}
def add(f,name):SRC[name]=f
for f in glob.glob(D+'shots/final/*.png'):
    b=os.path.basename(f)
    if b[:2] in ('v0','v4'):add(f,b)
    elif b[:2]=='v1':add(f,'v1a'+b[2:])
for f in glob.glob(D+'shots/r2/*.png'):add(f,os.path.basename(f))
for f in glob.glob(D+'shots/r2/ph/*.png'):b=os.path.basename(f);add(f,'vph_'+b[1:])
for name,f in SRC.items():
    im=Image.open(f).convert('RGB');w,h=im.size;tw=720 if not name.startswith('vph_') else 360
    if name.startswith('vph_'):
        th=int(tw*1.25);s=max(tw/w,th/h);im=im.resize((round(w*s),round(h*s)),Image.LANCZOS);x=(im.size[0]-tw)//2;y=(im.size[1]-th)//2;im=im.crop((x,y,x+tw,y+th))
    else:im=im.resize((tw,round(tw*h/w)),Image.LANCZOS)
    im.save(W+'img/'+name[:-4]+'.jpg',quality=84,optimize=True)
shutil.copy(D+'live.html',W+'live.html')
codes=['0','1a','1b','1c','1d','3a','3b','3c','3b2','3c2','4']
base=[r for r in CK if r['v']=='0'];c0=statistics.mean(r['cost']['calls'] for r in base);t0=statistics.mean(r['cost']['tris'] for r in base)
C={};K={}
for c in codes:
    rs=[r for r in CK if r['v']==c]
    if not rs:continue
    ca=statistics.mean(r['cost']['calls'] for r in rs);ta=statistics.mean(r['cost']['tris'] for r in rs)
    C[c]={'calls':round(ca,1),'tris':round(ta),'rel':f"メッシュ {100*(ca/c0-1):+.0f}%・三角形 {100*(ta/t0-1):+.0f}%"}
    fl=max((r['feet']['maxFloat'] for r in rs if r.get('feet')),default=0)
    K[c]={'same':sum(r['scan']['same'] for r in rs),'float':'0' if fl<=1e-4 else f'{fl:.3f}','holes':sum(r['holes']['holes'] for r in rs),'errors':sum(r['errors'] for r in rs),'lay':'○' if all(r['layEq'] for r in rs) else '×'}
LAB={'0':'0 現在','1a':'1a 里山・今の樹冠','1b':'1b 里山・細かい樹冠','1c':'1c 里山・凸凹の森の面','1d':'1d 里山・杉檜の縞','3a':'3a 富士山型・今の高さ','3b':'3b 富士山型・約1.5倍','3c':'3c 富士山型・約2倍','3b2':'3b 冬B（厚い雪・雪けむり）','3c2':'3c 冬B','4':'4 棚田・茶畑と杉林'}
ROWS=[[c,LAB[c]] for c in codes if c in C]
REF={v:M['REF'][v] for v in range(len(M['REF']))}
V=[{'v':v,'name':name,'desc':desc,'ref':REF[v],'note':M.get('NOTE',{}).get(str(v),''),'tab':{0:'0',1:'1a',3:'3b',4:'4'}[v]} for v,name,desc in M['VS']]
tpl=open(D+'page_tpl.html',encoding='utf-8').read()
tpl=tpl.replace('__DATA__',json.dumps({'V':V,'C':C,'K':K,'ROWS':ROWS,'REJ':M['REJ'],'def':M['DEF'],'rec':M['REC']},ensure_ascii=False)).replace('__BAD__',''.join(f'<li>{b}</li>' for b in M['BAD']))
open(W+'index.html','w',encoding='utf-8').write(tpl)
# preview.png
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';f1,f2,f3,f4=[ImageFont.truetype(F,s) for s in (34,22,16,14)]
COLS=['春','夏','秋','冬','夕方','斜め','近く／全体','峠路','山田']
def row(c):
    std=['嶺_春_昼_front','嶺_夏_昼_front','嶺_秋_昼_front','嶺_冬_昼_front','嶺_夏_夕方_front','嶺_夏_昼_oblique',None,'峠路_夏_昼_front','山田_夏_昼_front']
    if c in ('1b','1c','1d','1a'):std[6]=('嶺_秋_昼_near','近く・秋')
    if c in ('3a','3b','3c'):std[6]=('嶺_夏_昼_all','全体')
    if c=='0' or c=='4':std[6]=('嶺_夏_昼_low','低い目線')
    return std
TW,TH,LW,P=330,220,260,8
RW=[c for c in ['0','1a','1b','1c','1d','3a','3b','3c','4']]
img=Image.new('RGB',(LW+len(COLS)*(TW+P)+P,96+len(RW)*(TH+P)+P),'#fffdf8');d=ImageDraw.Draw(img)
d.text((P+6,16),'山の描き方比較（2回目）：案 × 季節・夕方・視点・町（「山あい」の町。嶺・峠路・山田）',font=f1,fill='#2f2720')
for i,lab in enumerate(COLS):d.text((LW+i*(TW+P)+6,64),lab,font=f2,fill='#b8572f')
y=96
for c in RW:
    lab=LAB[c];d.text((P+6,y+TH//2-40),lab.split(' ')[0]+' '+lab.split(' ')[1].split('・')[0],font=f2,fill='#2f2720')
    sub='・'.join(lab.split(' ')[1].split('・')[1:]);d.text((P+6,y+TH//2-8),sub,font=f3,fill='#76695b')
    if c in C:d.text((P+6,y+TH//2+16),f"{C[c]['calls']} メッシュ・{C[c]['tris']} 三角",font=f4,fill='#76695b')
    for i,k in enumerate(row(c)):
        cap=None
        if isinstance(k,tuple):k,cap=k
        f=SRC.get(f'v{c}_{k}.png') if k else None
        x=LW+i*(TW+P)
        if f:
            im=Image.open(f).convert('RGB');w,h=im.size;cw=int(w*.84);im=im.crop((int(w*.08),int(h*.075),int(w*.08)+cw,int(h*.075)+int(cw*TH/TW))).resize((TW,TH),Image.LANCZOS);img.paste(im,(x,y))
            if cap:d.rectangle((x,y+TH-24,x+len(cap)*15+12,y+TH),fill='#fffdf8');d.text((x+6,y+TH-21),cap,font=f4,fill='#2f2720')
        else:d.rectangle((x,y,x+TW,y+TH),fill='#f3ece0');d.text((x+TW//2-8,y+TH//2-10),'—',font=f2,fill='#b9ad9e')
    y+=TH+P
img.save(W+'preview.png',optimize=True);shutil.copy(W+'preview.png',D+'preview.png');print('ok',img.size,len(RW),len(SRC))
