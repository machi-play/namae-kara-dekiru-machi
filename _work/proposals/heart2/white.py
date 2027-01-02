# python3 white.py name.. : share of near-white pixels (each channel >= 205, spread <= 30) inside the kerb's outline in a close-up (name.png + name.json from render.js)
import sys,json
from PIL import Image,ImageDraw
D='/home/user/proposals/heart2/'
for n in sys.argv[1:]:
    im=Image.open(D+n+'.png').convert('RGB');m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([tuple(p) for p in json.load(open(D+n+'.json'))],fill=255)
    tot=wh=0
    for (r,g,b),k in zip(im.getdata(),m.getdata()):
        if k:
            tot+=1
            if min(r,g,b)>=205 and max(r,g,b)-min(r,g,b)<=30:wh+=1
    print(f'{n}: {100*wh/tot:.0f}% near-white ({wh}/{tot} px)')
