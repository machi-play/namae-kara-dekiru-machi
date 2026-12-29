from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/landing/work3/'
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1=ImageFont.truetype(F,30);f2=ImageFont.truetype(F,24);f3=ImageFont.truetype(F,20)
ks=[('h1','家 h1\n（井郎）'),('h2','家 h2\n（三真）'),('h3','家 h3\n（陽虹）'),('a1','集合住宅 a1\n（奈一）'),('f1','トンネル側\nf1（郎平）')]
TW,TH=720,540;LW=170;top=150
W=LW+2*TW+30;H=top+len(ks)*(TH+12)+60
im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
d.text((20,15),'520 踊り場の継ぎ目（later_list 398「ここが気になる」）— 案1 修正前 / 修正後',font=f1,fill='black')
d.text((20,58),'原因：踊り場の前面（.493）が階段の前面（.47）より 2.3 cm 出ていて、その端面が最上段の横に細い明るい帯として見えていた。',font=f3,fill='#333');d.text((20,86),'修正：踊り場の下の階段を踊り場と同じ奥行きに（前面を同一平面に）。手すりの下端の柱は 8 mm ずらして段から離す。',font=f3,fill='#333')
d.text((LW+TW//2-60,top-35),'修正前（案1）',font=f2,fill='black');d.text((LW+TW+10+TW//2-60,top-35),'修正後（案1）',font=f2,fill='#0a5')
for r,(k,lab) in enumerate(ks):
    y=top+r*(TH+12)
    d.multiline_text((12,y+TH//2-30),lab,font=f2,fill='black',spacing=8)
    for c,v in enumerate(['T_v1_','T_v1n_']):
        t=Image.open(D+v+k+'.png').convert('RGB').resize((TW,TH),Image.LANCZOS)
        im.paste(t,(LW+c*(TW+10),y))
d.text((20,H-45),'同じカメラ（階段側・斜め前から、最上段と踊り場の角を中心に）。main md5 15412935… に fix_landing.py --variant 1 を適用。',font=f3,fill='#555')
im.save('/home/user/review/issues/520_landing_seam.png');print(im.size)
