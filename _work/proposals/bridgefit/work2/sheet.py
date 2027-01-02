import sys,glob
from PIL import Image,ImageDraw,ImageFont
# python3 sheet.py out.png cols crop(x0,y0,x1,y1|-) files...
out,cols,crop=sys.argv[1],int(sys.argv[2]),sys.argv[3];fs=sys.argv[4:]
ims=[Image.open(f).convert('RGB') for f in fs]
if crop!='-':
    b=tuple(map(int,crop.split(',')));ims=[i.crop(b) for i in ims]
w,h=ims[0].size;rows=(len(ims)+cols-1)//cols;S=Image.new('RGB',(cols*w,rows*(h+20)),'white');d=ImageDraw.Draw(S)
for k,(i,f) in enumerate(zip(ims,fs)):
    x,y=(k%cols)*w,(k//cols)*(h+20);S.paste(i,(x,y+20));d.text((x+4,y+4),f.split('/')[-1],fill='black')
S.save(out)
