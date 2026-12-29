# web/ = index.html (cards) + live.html (3D) + img/*.jpg + preview.png
import json,os,shutil,glob,statistics
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/mountain/';W=D+'web/';os.makedirs(W+'img',exist_ok=True)
M=json.load(open(D+'meta.json',encoding='utf-8'));CK=json.load(open(D+'check_out.json',encoding='utf-8'))
for f in glob.glob(D+'shots/final/*.png'):
    im=Image.open(f).convert('RGB').resize((720,round(720*Image.open(f).size[1]/Image.open(f).size[0])),Image.LANCZOS);im.save(W+'img/'+os.path.basename(f)[:-4]+'.jpg',quality=84,optimize=True)
shutil.copy(D+'live.html',W+'live.html')
V=[]
base=[r for r in CK if r['v']==0]
c0=statistics.mean(r['cost']['calls'] for r in base);t0=statistics.mean(r['cost']['tris'] for r in base)
for v,name,desc in M['VS']:
    rs=[r for r in CK if r['v']==v];c=statistics.mean(r['cost']['calls'] for r in rs);t=statistics.mean(r['cost']['tris'] for r in rs)
    rel=f"メッシュ {100*(c/c0-1):+.0f}%・三角形 {100*(t/t0-1):+.0f}%"
    fl=max((r['feet']['maxFloat'] for r in rs if r.get('feet')),default=0)
    V.append({'v':v,'name':name,'desc':desc,'ref':M['REF'][v],'note':M.get('NOTE',{}).get(str(v),''),'cost':{'calls':round(c,1),'tris':round(t),'rel':rel},
      'chk':{'same':sum(r['scan']['same'] for r in rs),'float':'0' if fl<=1e-4 else f'{fl:.3f}','holes':sum(r['holes']['holes'] for r in rs),'errors':sum(r['errors'] for r in rs)}})
tpl=open(D+'page_tpl.html',encoding='utf-8').read()
tpl=tpl.replace('__DATA__',json.dumps({'V':V,'def':M['DEF'],'rec':M['REC']},ensure_ascii=False)).replace('__BAD__',''.join(f'<li>{b}</li>' for b in M['BAD']))
open(W+'index.html','w',encoding='utf-8').write(tpl)
# preview.png
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';f1,f2,f3=[ImageFont.truetype(F,s) for s in (34,22,16)]
cols=[('嶺_春_昼_front','春'),('嶺_夏_昼_front','夏'),('嶺_秋_昼_front','秋'),('嶺_冬_昼_front','冬'),('嶺_夏_夕方_front','夕方'),('嶺_夏_昼_oblique','斜め'),('嶺_夏_昼_low','低い目線'),('峠路_夏_昼_front','峠路'),('山田_夏_昼_front','山田')]
TW,TH,LW,P=330,220,250,8
img=Image.new('RGB',(LW+len(cols)*(TW+P)+P,96+len(V)*(TH+P)+P),'#fffdf8');d=ImageDraw.Draw(img)
d.text((P+6,16),'山の描き方比較：案 × 季節・夕方・視点・町（「山あい」の町。嶺・峠路・山田）',font=f1,fill='#2f2720')
for i,(k,lab) in enumerate(cols):d.text((LW+i*(TW+P)+6,64),lab,font=f2,fill='#b8572f')
y=96
for o in V:
    d.text((P+6,y+TH//2-40),f"{o['v']} {o['name']}",font=f2,fill='#2f2720')
    ref=o['ref'];lines=[ref[i:i+14] for i in range(0,min(len(ref),42),14)]
    for k,l in enumerate(lines):d.text((P+6,y+TH//2-8+k*20),l,font=f3,fill='#76695b')
    for i,(k,lab) in enumerate(cols):
        f=D+f"shots/final/v{o['v']}_{k}.png"
        if os.path.exists(f):
            im=Image.open(f).convert('RGB');w,h=im.size;cw=int(w*.84);im=im.crop((int(w*.08),int(h*.075),int(w*.08)+cw,int(h*.075)+int(cw*TH/TW))).resize((TW,TH),Image.LANCZOS);img.paste(im,(LW+i*(TW+P),y))
    y+=TH+P
img.save(W+'preview.png',optimize=True);shutil.copy(W+'preview.png',D+'preview.png');print('ok',img.size,len(V))
