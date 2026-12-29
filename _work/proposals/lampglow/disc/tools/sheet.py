# python3 sheet.py out.png title note col1,col2,.. rowlabel1|cell,cell;rowlabel2|cell,cell ; IPA Gothic labels, cells pasted at their own size (DSF 2 shots)
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f=lambda s: ImageFont.truetype(F,s)
out,title,note,cols,rows=sys.argv[1:6]
cols=cols.split(',');rows=[(r.split('|')[0],r.split('|')[1].split(',')) for r in rows.split(';')]
ims=[[Image.open(c).convert('RGB') for c in cs] for _,cs in rows]
cw,ch=ims[0][0].size;lw=200;th=150;hh=60;g=12
img=Image.new('RGB',(lw+len(cols)*(cw+g)+g,th+hh+len(rows)*(ch+g)+g),'#f4f1ea');d=ImageDraw.Draw(img)
d.text((24,24),title,font=f(44),fill='#222');d.text((24,88),note,font=f(30),fill='#444')
for j,c in enumerate(cols):d.text((lw+g+j*(cw+g)+8,th+12),c,font=f(36),fill='#222')
for i,(lab,_) in enumerate(rows):
    y=th+hh+i*(ch+g)
    for k,line in enumerate(lab.split('\\n')):d.text((20,y+ch//2-40+k*48),line,font=f(38),fill='#222')
    for j,im in enumerate(ims[i]):img.paste(im,(lw+g+j*(cw+g),y))
img.save(out,quality=90) if out.endswith('.jpg') else img.save(out)
print(out,img.size)
