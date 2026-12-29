# python3 grid.py : preview.png — rows are the variants (現在, 案1-4), columns ゴンドラ近景（昼・夜）, 正面（昼・夜）, 斜め3/4（冬）, かすめ角（昼） (shots/*.png from shoot.js, town 輪)
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/wheelglass/';FN='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';F=ImageFont.truetype(FN,24);S=ImageFont.truetype(FN,19);X=ImageFont.truetype(FN,15)
rows=[('現在','全部ガラス'),('案1','平らな面のガラスなし'),('案2','まわりのガラスなし'),('案3','ガラスなし（枠だけ）'),('案4','平らな面は車体色＋小窓'),('案5','車体色を上まで（腰を高く）'),('案6','腰を高く＋平らな面は小窓'),('案7','腰を少し高く')]
cols=[('hiru_close','近景・昼'),('yoru_close','近景・夜'),('hiru_face','正面・昼'),('yoru_face','正面・夜'),('fuyu_q34','斜め3/4・冬'),('hiru_graze','かすめ角・昼')]
w,h=400,190;L=220;T=44
W=Image.new('RGB',(L+(w+8)*len(cols),T+(h+8)*len(rows)+6),'#f6f1e9');d=ImageDraw.Draw(W)
for j,(k,t) in enumerate(cols):d.text((L+j*(w+8)+8,10),t,font=F,fill='#3a2f28')
for i,(a,b) in enumerate(rows):
    y=T+i*(h+8);d.text((14,y+h//2-26),a,font=F,fill='#9a4526');d.text((14,y+h//2+6),b,font=S if len(b)<10 else X,fill='#3a2f28')
    for j,(k,t) in enumerate(cols):
        im=Image.open(f'{D}shots/v{i}_{k}.png').convert('RGB');im=im.crop((0,int(im.height*.12),im.width,int(im.height*.9)))
        W.paste(im.resize((w,h),Image.LANCZOS),(L+j*(w+8),y))
W.save(D+'preview.png');print(W.size)
