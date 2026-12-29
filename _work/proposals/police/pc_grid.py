# preview.png: every card x (通り 昼 / 通り 夜 / 近く 昼・前から / 近く 夜・後ろから / 近く 昼・後ろから), same town, same moment
from PIL import Image,ImageDraw,ImageFont
D='/home/user/proposals/police/';F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f=ImageFont.truetype(F,22);fs=ImageFont.truetype(F,16);fx=ImageFont.truetype(F,13)
rows=[(0,'0 現在','白・黒帯・青赤ライト'),(1,'1 白黒パトカー','長く低い赤色灯'),(2,'2 1＋「警察」','前ドアに白文字'),(3,'3 1＋丸い回転灯','昔ながらの一灯')]
cols=[('昼','street','通り・昼'),('夜','street','通り・夜'),('昼','close','近く・昼（前）'),('夜','back','近く・夜（後ろ）'),('昼','back','近く・昼（後ろ）')]
W,H=330,196;LW=190;TH=44
img=Image.new('RGB',(LW+W*len(cols),TH+H*len(rows)+8),'#fbf4ea');d=ImageDraw.Draw(img)
d.text((12,12),'パトカー比較',fill='#1f1f22',font=f)
for j,(_,_,t) in enumerate(cols):d.text((LW+j*W+10,14),t,fill='#5a3a1c',font=fs)
for i,(v,t,sub) in enumerate(rows):
    y=TH+i*H;d.text((12,y+H//2-26),t,fill='#1f1f22',font=fs);d.text((12,y+H//2+2),sub,fill='#8a5a3a',font=fx)
    for j,(tm,cam,_) in enumerate(cols):
        im=Image.open(f'{D}shots/v{v}_{tm}_{cam}.png').convert('RGB');w0,h0=im.size;im=im.crop((int(w0*.03),int(h0*.06),int(w0*.97),int(h0*.94)));im.thumbnail((W-6,H-6));img.paste(im,(LW+j*W+3,y+3))
img.save(D+'preview.png',optimize=True);print(img.size)
