# python3 sheet.py town cam out : the town's v0..v4 crops of the 3D view, 5 in a row with labels
import sys
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/s/053378638906/scratchpad/wp2/shots/';t,cam,out=sys.argv[1:4]
L=['0 現在','1 掃いた小道（前の案）','2 中央を広く','3 参道の雪かき','4 全幅を除雪']
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',30)
ims=[Image.open(f'{D}t{t}_v{v}_{cam}.png').convert('RGB') for v in range(5)]
w,h=ims[0].size;fh=min(h,1290);ims=[im.crop((0,h-fh,w,h)) for im in ims]  # the 3D view (bottom part)
s=.5;W,H=int(w*s),int(fh*s);cols=3;rows=2
o=Image.new('RGB',(W*cols+8*(cols-1),H*rows+8*(rows-1)),'#f6f3ec');dr=ImageDraw.Draw(o)
for i,im in enumerate(ims):
  x,y=(i%cols)*(W+8),(i//cols)*(H+8);o.paste(im.resize((W,H),Image.LANCZOS),(x,y));tw=dr.textlength(L[i],font=F)
  dr.rectangle([x+10,y+10,x+30+tw,y+56],fill='#24231f');dr.text((x+20,y+14),L[i],font=F,fill='white')
o.save(out);print(out,o.size)
