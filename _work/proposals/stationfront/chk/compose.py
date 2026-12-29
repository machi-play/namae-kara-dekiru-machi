# python3 compose.py out.png title tile0.png ... tile5.png  (labels from cfg)
import sys,json
from PIL import Image,ImageDraw,ImageFont
out,title,*tiles=sys.argv[1:]
cfg=json.load(open('/home/user/proposals/stationfront/src/cfg.json'))
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';f1=ImageFont.truetype(F,26);f2=ImageFont.truetype(F,20)
ims=[Image.open(t).convert('RGB') for t in tiles];w,h=ims[0].size;cols=3;rows=(len(ims)+cols-1)//cols;pad=12;lab=40;top=52
W=cols*w+(cols+1)*pad;H=top+rows*(h+lab+pad)+pad;C=Image.new('RGB',(W,H),'#efe7dd');d=ImageDraw.Draw(C)
d.text((pad,14),title,font=f1,fill='#222')
for i,im in enumerate(ims):
  r,c=divmod(i,cols);x=pad+c*(w+pad);y=top+r*(h+lab+pad);card=cfg['cards'][i]
  d.text((x+2,y+8),f"{card[0]}  {card[1]}",font=f2,fill='#c8452b' if card[0] else '#444');C.paste(im,(x,y+lab))
C.save(out);print(out,C.size)
