# preview.png: every variant x 4 seasons at the normal (全体) camera, plus one close-up row (and a night strip)
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/paddy/';F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f=ImageFont.truetype(F,20);fs=ImageFont.truetype(F,15)
rows=[('0 現在','花田',0),('1 あぜ道でくっきり','花田',1),('2 四季の田んぼ','花田',2),('3 棚田（山田の町）','山田',3),('4 低ポリのやさしい田んぼ','花田',4),('5 四季＋小物','花田',5)]
S=['春','夏','秋','冬'];W,H=360,250;LW=210;TH=40
close=[('0 現在・春','cl0'),('1 春','cl1'),('2 秋・はさがけ','cl2'),('3 棚田・春','cl3'),('4 春','cl4'),('5 夏・案山子','cl5')]
night=[('2 春・夜（鏡の水田）','nt2'),('1 秋・夜','nt1'),('3 冬・夜','nt3'),('3 秋・低い目線','lo3')]
CW=(LW+W*4)//6
img=Image.new('RGB',(LW+W*4,TH+H*len(rows)+TH+int(CW*.69)+TH+int((LW+W*4)//4*.69)+10),'#fdf3e3');d=ImageDraw.Draw(img)
for j,s in enumerate(S):d.text((LW+j*W+W//2-10,10),s,fill='#5a3a1c',font=f)
for i,(t,n,v) in enumerate(rows):
    y=TH+i*H;d.text((12,y+H//2-24),t,fill='#3d2f22',font=fs);d.text((12,y+H//2),'全体の視点',fill='#9a6a3a',font=fs)
    for j,s in enumerate(S):
        im=Image.open(f'{D}dist/{n}_v{v}_{s}.png').convert('RGB');w0,h0=im.size;im=im.crop((int(w0*.06),int(h0*.04),int(w0*.94),int(h0*.9)));im.thumbnail((W-6,H-6));img.paste(im,(LW+j*W+3,y+3))
y=TH+H*len(rows);d.text((12,y+10),'近くで見る（案ごと）',fill='#5a3a1c',font=f);y+=TH
for k,(t,fn) in enumerate(close):
    im=Image.open(f'{D}shots/{fn}.png').convert('RGB');im.thumbnail((CW-6,int(CW*.69)));img.paste(im,(k*CW+3,y));d.rectangle((k*CW+3,y,k*CW+3+len(t)*15+10,y+22),fill='#fdf3e3');d.text((k*CW+8,y+3),t,fill='#3d2f22',font=fs)
y+=int(CW*.69)+4;d.text((12,y+10),'夜・低い目線',fill='#5a3a1c',font=f);y+=TH;NW=(LW+W*4)//4
for k,(t,fn) in enumerate(night):
    im=Image.open(f'{D}shots/{fn}.png').convert('RGB');im.thumbnail((NW-6,int(NW*.69)));img.paste(im,(k*NW+3,y));d.rectangle((k*NW+3,y,k*NW+3+len(t)*15+10,y+22),fill='#fdf3e3');d.text((k*NW+8,y+3),t,fill='#3d2f22',font=fs)
img.save(D+'preview.png',optimize=True);print(img.size)
