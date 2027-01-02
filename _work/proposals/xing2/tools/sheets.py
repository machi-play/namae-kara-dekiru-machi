# builds the comparison sheets (Japanese labels, IPA Gothic) from the shots in work/
from PIL import Image,ImageDraw,ImageFont
import sys
W='/home/user/proposals/xing2/work/';O='/home/user/proposals/xing2/img/'
FT='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f=lambda s:ImageFont.truetype(FT,s)
def T(d,xy,s,font,fill):
  # IPA Gothic's '_' does not render here: draw a space and a rule under it
  d.text(xy,s.replace('_',' '),font=font,fill=fill)
  for i,ch in enumerate(s):
    if ch=='_':x=xy[0]+font.getlength(s[:i].replace('_',' '));y=xy[1]+font.size*.98;d.line([x,y,x+font.getlength(' '),y],fill=fill,width=max(1,font.size//14))
def sheet(out,title,cols,rows,cw=600,ch=None,note=None):
  """cols: column headings; rows: [(row label, [image paths per column])]"""
  ims=[[Image.open(p).convert('RGB') for p in r[1]] for r in rows]
  if ch is None:ch=int(cw*ims[0][0].size[1]/ims[0][0].size[0])
  lw=170 if any(r[0] for r in rows) else 0;th=48;hh=34;nh=30 if note else 0
  S=Image.new('RGB',(lw+cw*len(cols),th+hh+ch*len(rows)+nh),'#ffffff');d=ImageDraw.Draw(S)
  T(d,(12,10),title,f(24),'#222')
  for i,c in enumerate(cols):d.rectangle([lw+i*cw,th,lw+(i+1)*cw-1,th+hh-1],fill=['#e9e4dc','#e3e9ef','#e2efe2','#efe6e2'][i%4]);T(d,(lw+i*cw+10,th+6),c,f(19),'#222')
  for j,(lab,ps) in enumerate(rows):
    y=th+hh+j*ch
    if lab:
      for k,line in enumerate(lab.split('\n')):d.text((10,y+12+k*24),line,font=f(18),fill='#222')
    for i,im in enumerate(ims[j]):S.paste(im.resize((cw,ch),Image.LANCZOS),(lw+i*cw,y))
    for i in range(1,len(cols)):d.line([lw+i*cw,th,lw+i*cw,y+ch],fill='#ffffff',width=3)
    d.line([0,y,S.size[0],y],fill='#ffffff',width=3)
  if note:T(d,(12,S.size[1]-nh+5),note,f(16),'#444')
  S.save(O+out);print(out,S.size)
