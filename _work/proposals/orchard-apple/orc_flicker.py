# python3 orc_flicker.py OUTDIR : differing pixels between the two frames, inside the orchard's screen box and over the whole view
import json,sys
from PIL import Image,ImageChops
D=sys.argv[1];B=json.load(open(D+'/boxes.json'))
for k,(x0,y0,x1,y1) in B.items():
    a=Image.open(f'{D}/f_{k}_a.png').convert('RGB');b=Image.open(f'{D}/f_{k}_b.png').convert('RGB')
    d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>8 else 0)
    inside=sum(1 for v in d.crop((x0,y0,x1,y1)).getdata() if v);whole=sum(1 for v in d.getdata() if v)
    print(k,'orchard',inside,'whole',whole)
