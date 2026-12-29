# python3 grid335.py out.png : the 335 sheet: rows = landmarks where a path meets steps (and the zoo's notch flight), columns: winter before (v7) / after (v8), spring before / after
import sys
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/winterpath/v8/img/';FN='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
F=ImageFont.truetype(FN,30);FB=ImageFont.truetype(FN,38);FS=ImageFont.truetype(FN,22)
C=[('7','冬','冬・前（7）'),('8','冬','冬・後（8）'),('7','春','春・前（7）'),('8','春','春・後（8）')]
T=[('stad','スタジアム','広場の段に縁石・雪の土手が重なっていた（334）→ 段の手前で止まる'),('tower','展望タワー','台座の段'),('temple','お寺','山門前の段'),('castle','お城','門前の段'),
   ('clock','時計台','正面の階段'),('fountain','噴水','広場の縁の段'),('library','図書館','正面の段'),('onsen','温泉','入口の段'),('park','公園','入口の縁'),
   ('zoo','動物園の階段','階段の下に床がなかった（336）→ 下に約11cmの床（「前」は今の本番と同じ）')]
s=.34;w,h=Image.open(D+'stad_v7_冬.png').size;W,H=int(w*s),int(h*s);LW=250;G=8;HH=60;NH=40
o=Image.new('RGB',(LW+(W+G)*4,HH+len(T)*(H+G+NH)),'#f6f3ec');dr=ImageDraw.Draw(o)
for j,(v,sea,l) in enumerate(C):dr.text((LW+j*(W+G)+10,12),l,font=F,fill='#24231f')
y=HH
for k,n,m in T:
  dr.rectangle([0,y,o.width,y+NH-6],fill='#24231f');dr.text((14,y+4),n+'　'+m,font=FS,fill='white');y+=NH
  dr.text((14,y+H//2-24),n,font=FB if len(n)<6 else F,fill='#24231f')
  for j,(v,sea,l) in enumerate(C):o.paste(Image.open(f'{D}{k}_v{v}_{sea}.png').convert('RGB').resize((W,H),Image.LANCZOS),(LW+j*(W+G),y))
  y+=H+G
o.save(sys.argv[1]);print(sys.argv[1],o.size)
