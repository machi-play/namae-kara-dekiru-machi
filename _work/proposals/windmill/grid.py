# python3 grid.py out.png a.png b.png ... -> 2-column grid (scaled), labels from file names
import sys
from PIL import Image,ImageDraw,ImageFont
out,fs=sys.argv[1],sys.argv[2:];W,H=640,372;cols=2 if len(fs)<5 else 3
g=Image.new('RGB',(W*cols,H*((len(fs)+cols-1)//cols)),'#f6f1e8');d=ImageDraw.Draw(g)
try:F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
except Exception:F=ImageFont.load_default()
for i,f in enumerate(fs):
    im=Image.open(f.split('=')[0]).convert('RGB');im=im.resize((W,int(im.height*W/im.width)));g.paste(im.crop((0,0,W,H)),((i%cols)*W,(i//cols)*H))
    lab=f.split('=')[1] if '=' in f else f.split('/')[-1];d.rectangle(((i%cols)*W+8,(i//cols)*H+H-40,(i%cols)*W+12+len(lab)*22,(i//cols)*H+H-8),fill='#fbf7f0');d.text(((i%cols)*W+12,(i//cols)*H+H-38),lab,fill='#3b332b',font=F)
g.save(out)
