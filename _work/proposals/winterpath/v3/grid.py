# python3 grid.py out.png : rows = landmark (winter block, then spring block), columns = 0 現在 / 3 / 5 / 6; the 3D view of the test page, camera 'path'
import sys
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/winterpath/v3/img/'
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',30);FB=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',40)
V=[(0,'0 現在'),(3,'3 参道の雪かき（前の案）'),(5,'5 名所ごとの舗装＋雪かき'),(6,'6 寺だけ玉砂利と飛び石（ほかは5）')]
T=[(0,'お寺','5 延段 / 6 玉砂利・飛び石'),(1,'鳥居','小道なし（変化なし）'),(2,'お城','切石敷き'),(3,'温泉','濡れた石畳'),(4,'時計台','赤レンガ'),(9,'スタジアム','インターロッキング')]
s=.34;w,h=Image.open(D+'t0_v0_冬_path.png').size;W,H=int(w*s),int(h*s);LW=300;G=8;HH=60;SH=70
o=Image.new('RGB',(LW+(W+G)*4,HH+2*(SH+len(T)*(H+G))),'#f6f3ec');dr=ImageDraw.Draw(o)
for j,(v,l) in enumerate(V):dr.text((LW+j*(W+G)+10,12),l,font=F,fill='#24231f')
y=HH
for sea in ['冬','春']:
  dr.rectangle([0,y,o.width,y+SH-10],fill='#24231f');dr.text((16,y+8),sea+('（3は冬だけの変更。5・6は全季節）' if sea=='冬' else '（0と3は同じ。5・6は舗装が変わる）'),font=FB,fill='white');y+=SH
  for t,n,m in T:
    dr.text((14,y+H//2-40),n,font=FB,fill='#24231f');dr.text((14,y+H//2+12),m,font=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',22),fill='#4b473f')
    for j,(v,l) in enumerate(V):o.paste(Image.open(f'{D}t{t}_v{v}_{sea}_path.png').convert('RGB').resize((W,H),Image.LANCZOS),(LW+j*(W+G),y))
    y+=H+G
o.save(sys.argv[1]);print(sys.argv[1],o.size)
