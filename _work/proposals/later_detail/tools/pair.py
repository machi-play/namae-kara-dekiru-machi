# python3 pair.py out.png labelA:fileA labelB:fileB ... [--w 900] : side by side with labels
import sys
from PIL import Image, ImageDraw, ImageFont
a=sys.argv[2:];w=900
if '--w' in a:i=a.index('--w');w=int(a[i+1]);a=a[:i]+a[i+2:]
ims=[];labs=[]
for x in a:
    l,f=x.split(':',1);im=Image.open(f).convert('RGB');h=int(im.height*w/im.width);ims.append(im.resize((w,h),Image.LANCZOS));labs.append(l)
H=max(i.height for i in ims);O=Image.new('RGB',(w*len(ims)+8*(len(ims)-1),H+40),'white');d=ImageDraw.Draw(O)
F=ImageFont.load_default(size=28)
for k,(im,l) in enumerate(zip(ims,labs)):O.paste(im,(k*(w+8),40));d.text((k*(w+8)+8,4),l,fill='black',font=F)
O.save(sys.argv[1])
