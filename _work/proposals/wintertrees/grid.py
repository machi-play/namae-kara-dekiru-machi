# python3 grid.py [prefix] [rows, e.g. 0,1,4,6,7] [out] -> preview.png (prefix v: 友が丘), preview_sakura.png (prefix s: 塔港, the tower's cherries): one row per variant (現在 + 5 案): close-up, street, default view (cut round the middle), night close-up under the lamps
import sys
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/wintertrees/';pre=sys.argv[1] if len(sys.argv)>1 else 'v'
ROWS=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else list(range(8))
N=['現在','案1 裸木のシルエット','案2 低ポリの梢の塊','案3 雪吊り・こも巻き','案4 常緑広葉樹','案5 樹種でまぜる','案6 案1＋案4（裸木60・常緑40）','案6b 案1＋案4（裸木45・常緑55）']
F=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',24);f2=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',16)
W=420;H=260;PAD=8;LH=34
cols=[('close','木に寄る',(.2,.12,.8,.72)),('street','通り',(0,0,1,.89)),('far','全体（中央を拡大）',(.23,.2,.77,.78)),('night','夜・街灯の下',(.2,.12,.8,.72))]
g=Image.new('RGB',(4*W+5*PAD,len(ROWS)*(H+LH+PAD)+PAD),'#f3ece2');d=ImageDraw.Draw(g)
for r,i in enumerate(ROWS):
    n=N[i];y0=PAD+r*(H+LH+PAD);d.text((PAD+4,y0+5),n,fill='#3a2f28',font=F)
    for k,(s,lab,cr) in enumerate(cols):
        im=Image.open(f'{D}{pre}{i}_{s}.png').convert('RGB')
        im=im.crop((int(cr[0]*im.width),int(cr[1]*im.height),int(cr[2]*im.width),int(cr[3]*im.height)))
        r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r),int(im.height*r)));l=(im.width-W)//2;t=(im.height-H)//2;im=im.crop((l,t,l+W,t+H))
        x=PAD+k*(W+PAD);g.paste(im,(x,y0+LH));d.rectangle((x+4,y0+LH+4,x+12+len(lab)*16,y0+LH+26),fill='#fbf7f1');d.text((x+8,y0+LH+6),lab,fill='#3a2f28',font=f2)
g.save(D+(sys.argv[3] if len(sys.argv)>3 else 'preview.png' if pre=='v' else 'preview_sakura.png'));print(g.size)
