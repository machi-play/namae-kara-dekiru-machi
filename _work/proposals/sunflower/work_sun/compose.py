import json, math
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1,f2,f3=ImageFont.truetype(F,34),ImageFont.truetype(F,26),ImageFont.truetype(F,22)
TW,TH=640,448
rows=[('A_asa',0,'背の高い集合住宅のそば・朝（遠め）'),('A_asa',1,'背の高い集合住宅のそば・朝（近く）'),('A_hiru',1,'背の高い集合住宅のそば・昼（近く）'),('B_asa',0,'家の横のひらけた庭・朝（遠め）'),('B_hiru',1,'家の横のひらけた庭・昼（近く）')]
cols=[('sv1','案1（いま）'),('ss1','案1＋日の当たる向きと場所')]
M,HD,LB=16,70,40
W=M+len(cols)*(TW+M);H=HD+len(rows)*(LB+TH+M)+20
im=Image.new('RGB',(W,H),'#f6f3ee');d=ImageDraw.Draw(im)
d.text((M,18),'ひまわり 案1：日の当たる向きと場所（夏）',font=f1,fill='#2a2622')
for r,(tag,v,lab) in enumerate(rows):
    y=HD+r*(LB+TH+M)
    for k,(dr,cl) in enumerate(cols):
        x=M+k*(TW+M)
        d.text((x,y+8),cl+'　'+lab,font=f3,fill='#2a2622')
        t=Image.open(f'{dr}/{tag}_{v}.png').resize((TW,TH),Image.LANCZOS);im.paste(t,(x,y+LB))
        j=json.load(open(f'{dr}/{tag}_{v}.json'))
        # where the sunlight comes from, seen from this camera (camera az = the strip's side + the view's az; LIGHT 朝 -40°, 昼 30°)
        saz={('sv1','A'):180,('ss1','A'):90,('sv1','B'):-90,('ss1','B'):90}[(dr,tag[0])];caz=math.radians(saz+(25 if v==0 else 20))
        laz=math.radians(-40 if 'asa' in tag else 30);sx,sz=math.cos(laz),math.sin(laz)
        to=sx*math.sin(caz)+sz*math.cos(caz);rt=sx*math.cos(caz)-sz*math.sin(caz)
        w=('手前' if to>.38 else '奥' if to<-.38 else '')+('右' if rt>.38 else '左' if rt<-.38 else '')
        txt='日の光：'+('ほぼ真上（少し'+w+'寄り）' if j['el']>60 else w+'から')
        tw=d.textlength(txt,font=f3);bx,by=x+TW-tw-44,y+LB+10
        d.rounded_rectangle((bx,by,x+TW-10,by+38),10,fill='#fffaf0',outline='#c98a1a',width=2)
        d.ellipse((bx+9,by+10,bx+27,by+28),fill='#ffc31f',outline='#e08a00',width=2);d.text((bx+33,by+8),txt,font=f3,fill='#5a3d08')
im.save('/home/user/review/issues/524_sunflower_sun.png');print(im.size)
