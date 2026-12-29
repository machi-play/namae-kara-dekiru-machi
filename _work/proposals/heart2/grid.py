# python3 grid.py -> preview.png: one tile per variant (spring close-up, with the overview cut, winter and autumn beneath), 3 columns
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/heart2/'
N=['現在','案1 毛氈花壇','案2 ツゲの縁取り＋一色','案3 バラの列植','案4 芝生のハート','案5 花株モザイク']
F=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',22);f2=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',15)
W=552;CH=320;SH=104;PAD=8;TH=CH+SH+44
g=Image.new('RGB',(3*W+4*PAD,2*TH+3*PAD),'#f3ece2');d=ImageDraw.Draw(g)
for i,n in enumerate(N):
    x0=PAD+(i%3)*(W+PAD);y0=PAD+(i//3)*(TH+PAD)
    d.rectangle((x0,y0,x0+W-1,y0+TH-1),fill='#fbf7f1');d.text((x0+10,y0+10),n,fill='#3a2f28',font=F)
    im=Image.open(f'{D}hv{i}_close.png').convert('RGB');im=im.resize((W,int(im.height*W/im.width)));g.paste(im.crop((0,0,W,CH)),(x0,y0+40))
    sw=(W-2*6)//3
    for k,(s,lab) in enumerate([('over','全体'),('winter','冬'),('autumn','秋')]):
        t=Image.open(f'{D}hv{i}_{s}.png').convert('RGB')
        if s!='over':t=t.crop((230,110,870,508))  # the plaza's part of the close-up
        t=t.resize((sw,int(t.height*sw/t.width)));t=t.crop((0,(t.height-SH)//2,sw,(t.height-SH)//2+SH))
        xs=x0+k*(sw+6);g.paste(t,(xs,y0+40+CH+4));d.rectangle((xs+4,y0+44+CH+4,xs+8+len(lab)*15,y0+44+CH+24),fill='#fbf7f1');d.text((xs+6,y0+44+CH+5),lab,fill='#3a2f28',font=f2)
g.save(D+'preview.png');print(g.size)
# preview_winter.png: the current plaza in winter (for comparison), 案1's three winter looks (close-up, overview cut beneath) and 冬C at night
T=[('hv0w','現在の冬（比較）'),('hv1w1','冬A 葉ボタンの毛氈'),('hv1w2','冬B 雪のパルテール'),('hv1w3','冬C 冬の灯り（昼）'),('hv1w3_night','冬C 冬の灯り（夜）')]
W2=420;CH2=280;OH=150;TH2=CH2+OH+44
g=Image.new('RGB',(5*W2+6*PAD,TH2+2*PAD),'#f3ece2');d=ImageDraw.Draw(g)
for i,(f,n) in enumerate(T):
    x0=PAD+i*(W2+PAD);y0=PAD
    d.rectangle((x0,y0,x0+W2-1,y0+TH2-1),fill='#fbf7f1');d.text((x0+10,y0+10),n,fill='#3a2f28',font=f2)
    im=Image.open(f'{D}{f}_close.png').convert('RGB').crop((220,100,880,540)).resize((W2,CH2));g.paste(im,(x0,y0+40))
    o=Image.open(f'{D}{f}_over.png').convert('RGB');o=o.resize((W2,int(o.height*W2/o.width)));g.paste(o.crop((0,(o.height-OH)//2,W2,(o.height-OH)//2+OH)),(x0,y0+44+CH2))
g.save(D+'preview_winter.png');print(g.size)
