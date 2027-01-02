#!/usr/bin/env python3
# sheet.py SPEC.json : a labelled comparison grid. SPEC {out, cols:[label], rows:[label], cells:[[path|null]], w (cell width px), title}
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=json.load(open(sys.argv[1],encoding='utf8'));F='/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf'
f1=ImageFont.truetype(F,26);f2=ImageFont.truetype(F,22)
cells=[[Image.open(p).convert('RGB') if p else None for p in r] for r in S['cells']]
W=S.get('w',560);ref=next(c for r in cells for c in r if c);H=round(W*ref.height/ref.width)
LW=150 if any(S['rows']) else 0;TH=54 if S.get('title') else 0;CH=40;G=6
img=Image.new('RGB',(LW+len(S['cols'])*(W+G)+G,TH+CH+len(cells)*(H+G)+G),'#f4f1ea');d=ImageDraw.Draw(img)
if TH:d.text((G+4,14),S['title'],font=f1,fill='#2a2622')
for i,c in enumerate(S['cols']):d.text((LW+G+i*(W+G)+W//2,TH+CH//2),c,font=f1,fill='#2a2622',anchor='mm')
for j,r in enumerate(cells):
    y=TH+CH+j*(H+G)
    if LW:d.text((LW//2,y+H//2),S['rows'][j],font=f2,fill='#2a2622',anchor='mm')
    for i,c in enumerate(r):
        if c:img.paste(c.resize((W,H),Image.LANCZOS),(LW+G+i*(W+G),y))
img.save(S['out']);print('wrote',S['out'],img.size)
