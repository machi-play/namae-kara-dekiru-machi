# python3 sheet.py out.png "titleL|titleR" label:pathL:pathR ...  (each row before | after)
import sys
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',30)
out,tt=sys.argv[1],sys.argv[2].split('|');rows=[a.split('::') for a in sys.argv[3:]];W,H=800,550
S=Image.new('RGB',(2*W+20,len(rows)*(H+45)+55),'#f4efe6');d=ImageDraw.Draw(S)
d.text((10,10),tt[0],fill='#3b2f25',font=F);d.text((W+30,10),tt[1],fill='#3b2f25',font=F)
for k,(l,a,b) in enumerate(rows):
  y=55+k*(H+45);d.text((10,y),l,fill='#3b2f25',font=F)
  for c,p in enumerate([a,b]):S.paste(Image.open(p).convert('RGB').resize((W,H)),(c*(W+20),y+40))
S.save(out)
