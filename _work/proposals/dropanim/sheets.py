import json, glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/dropanim/'; M=D+'m/'
F=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',22); FS=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',17)
R=json.load(open(M+'res.json')); NAMES=['現在','なめらか','ふわっと','ぽよん','波のように','地面から']
BG=(255,247,234); INK=(74,47,24)
def crop(im):
    w,h=im.size; return im.crop((int(w*.07),int(h*.0),int(w*.79),int(h*.62)))
def sheet(towns,step,cols,tw,out,title):
    rows=[(t,v) for t in towns for v in range(6)]
    th=None; LW=190; HH=56
    sample=crop(Image.open(M+f's_t{towns[0]}_v0_00.png')); th=int(tw*sample.size[1]/sample.size[0])
    W=LW+cols*(tw+4); H=HH+len(rows)*(th+4)+len(towns)*34
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img); d.text((10,12),title,font=F,fill=(138,74,18))
    for c in range(cols): d.text((LW+c*(tw+4)+4,HH-22),f'{c*step:.1f}秒' if c<cols-1 else '完成',font=FS,fill=INK)
    y=HH
    for t in towns:
        tn=R['t%d'%t]['town']; d.text((10,y+6),f"まち：{tn['name']}（{tn['ter']}{'・花畑' if 'flowers' in tn['fx'] else ''}）",font=FS,fill=(138,74,18)); y+=34
        for v in range(6):
            d.text((10,y+th//2-12),f'{v} {NAMES[v]}',font=F,fill=INK)
            for c in range(cols):
                i=round(c*step/.1); f=M+f's_t{t}_v{v}_{i:02d}.png'
                if c==cols-1: f=M+f's_t{t}_v{v}_end.png'
                if not os.path.exists(f): continue
                im=crop(Image.open(f)).resize((tw,th),Image.LANCZOS); img.paste(im,(LW+c*(tw+4),y))
            y+=th+4
    img.save(out,optimize=True); print(out,img.size)
sheet([0,1],.2,11,150,D+'preview.png','落とす演出のくらべ：0.2秒ごと（上：建物の多いまち、下：花畑のまち）')
for t in [0,1]: sheet([t],.1,20,118,D+f'strip_t{t}.png','0.1秒ごとのコマ送り')
# animated webp per variant (town 1)
for v in range(6):
    fs=sorted(glob.glob(M+f'w_v{v}_*.png'))
    if not fs: continue
    tmp=M+f'wc_{v}/'; os.makedirs(tmp,exist_ok=True)
    for k,f in enumerate(fs):
        im=crop(Image.open(f)); im.resize((480,int(480*im.size[1]/im.size[0])),Image.LANCZOS).save(tmp+f'{k:03d}.png')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','20','-i',tmp+'%03d.png','-loop','0','-c:v','libwebp_anim','-quality','70',D+f'anim_v{v}.webp'],check=True)
    print('webp',v,len(fs))
