import json,sys,math
from PIL import Image,ImageDraw
R=json.load(open(sys.argv[1]));N=R['N'];S=60;im=Image.new('RGB',(N*S,N*S),(40,90,160));d=ImageDraw.Draw(im)
P=lambda x,z:((x+N/2)*S,(z+N/2)*S)
for i,j in R['land']:d.rectangle([P(i,j),P(i+1,j+1)],fill=(200,190,150))
cols=[(255,80,80),(255,255,255),(255,220,0),(0,255,120),(255,0,255),(0,255,255)]
for k,tr in enumerate(R['tr']):
  pts=[P(a[0],a[1]) for a in tr];d.line(pts,fill=cols[k%6],width=2)
  for a in tr[::30]:
    x,y=P(a[0],a[1]);h=a[2];d.line([x,y,x+math.cos(h)*12,y-math.sin(h)*12],fill=(0,0,0),width=2)
w=R['wind'];c=(N*S/2,N*S/2);d.line([c,(c[0]+w[0]*80,c[1]+w[1]*80)],fill=(255,0,0),width=4)
im.save(sys.argv[2])
