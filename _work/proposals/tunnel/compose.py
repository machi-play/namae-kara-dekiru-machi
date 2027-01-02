# preview.png: variant x (day, night, winter) x (front, oblique), then cars and a train entering, 0.5 s apart
from PIL import Image,ImageDraw,ImageFont
S='/home/user/proposals/tunnel/shots/';F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1,f2,f3,f4=[ImageFont.truetype(F,s) for s in (30,19,16,14)]
TW,TH=330,228;LW=210;PAD=8
VN=['0 現在','1 コンクリートの坑門','2 石積みの坑門','3 1の昼夜対応','4 ベルマウス＋植栽']
VR=['今のアプリ（黒い四角）','面壁型・扁額・ナトリウム灯','明治・大正のれんがトンネル','夜：路面の光だまり・扁額灯','突出型フード・草の土手']
def tile(f,box=(150,40,780,476)):
    im=Image.open(S+f).convert('RGB').crop(box);return im.resize((TW,TH),Image.LANCZOS)
cols=[('昼','day','front','正面'),('昼','day','oblique','斜め'),('夜','night','front','正面'),('夜','night','oblique','斜め'),('冬','winter','front','正面'),('冬','winter','oblique','斜め')]
W=LW+len(cols)*(TW+PAD)+PAD
H1=70+34+5*(TH+PAD);H2=40+34+4*(TH+PAD)
img=Image.new('RGB',(W,H1+H2+20+74+5*(TH+PAD)+20),'#fbf6ee');d=ImageDraw.Draw(img)
d.text((PAD+4,14),'トンネル 比較：坑門の案 × 昼・夜・冬 × 正面・斜め（滝台、坑口1）',font=f1,fill='#3b2f25')
y=70
for i,(a,b,c,lab) in enumerate(cols):d.text((LW+i*(TW+PAD)+6,y+6),f'{a}・{lab}',font=f2,fill='#9a5a2e')
y+=34
for v in range(5):
    d.text((PAD+4,y+TH//2-34),VN[v],font=f2,fill='#3b2f25');d.text((PAD+4,y+TH//2-6),VR[v],font=f4,fill='#7a6650')
    for i,(a,b,c,lab) in enumerate(cols):img.paste(tile(f'v{v}_{b}_{c}.png'),(LW+i*(TW+PAD),y))
    y+=TH+PAD
y+=14;d.text((PAD+4,y),'車と電車が坑口に入る様子（左から 0・0.5・1・1.5・2 秒 / 電車は約0.4秒おき）',font=f1,fill='#3b2f25');y+=40
rows=[('1 昼','車が入る（滝台）',[f'car_v1_day_{t}.png' for t in (0,500,1000,1500,2000)]),('3 夜','車が入る：尾灯・路面の光',[f'car_v3_night_{t}.png' for t in (0,500,1000,1500,2000)]),
      ('1 昼','電車が入る（峠路）',[f'train_v1_day_{f}.png' for f in (0.9,0.925,0.95,0.975,0.995)]),('4 夜','電車が入る（峠路）',[f'train_v4_night_{f}.png' for f in (0.9,0.925,0.95,0.975,0.995)])]
for lab,sub,fs in rows:
    d.text((PAD+4,y+TH//2-34),lab,font=f2,fill='#3b2f25');d.text((PAD+4,y+TH//2-6),sub,font=f4,fill='#7a6650')
    for i,f in enumerate(fs):img.paste(tile(f,(110,20,830,518) if 'train' in f else (70,10,790,508)),(LW+i*(TW+PAD),y))
    y+=TH+PAD
y+=14;d.text((PAD+4,y),'クローズアップ：車が坑口をくぐる（約0.3秒おき）・天井のライトの列',font=f1,fill='#3b2f25');y+=40
CB=(60,0,784,500)
rows=[('1 昼','車：壁・アーチとすき間あり',[f'close_v1_昼_or_{t}.png' for t in (30,40,48,56,64)]),('4 昼','車：フードとすき間あり',[f'close_v4_昼_or_{t}.png' for t in (30,40,48,56,64)]),
      ('3 夜','車：尾灯・暗がりへ',[f'close_v3_夜_or_{t}.png' for t in (30,40,48,56,64)]),
      ('ライト 昼','1：正面・奥・低／2・4：奥',['close_v1_昼_fr_0.png','close_v1_昼_deep_0.png','close_v1_昼_lo_0.png','close_v2_昼_deep_0.png','close_v4_昼_deep_0.png']),
      ('ライト 夜','3：正面・奥・低／1・4：奥',['close_v3_夜_fr_0.png','close_v3_夜_deep_0.png','close_v3_夜_lo_0.png','close_v1_夜_deep_0.png','close_v4_夜_deep_0.png'])]
for lab,sub,fs in rows:
    d.text((PAD+4,y+TH//2-34),lab,font=f2,fill='#3b2f25');d.text((PAD+4,y+TH//2-6),sub,font=f4,fill='#7a6650')
    for i,f in enumerate(fs):img.paste(tile(f,CB),(LW+i*(TW+PAD),y))
    y+=TH+PAD
img=img.crop((0,0,W,y+PAD));img.save('/home/user/proposals/tunnel/preview.png',optimize=True);print(img.size)
