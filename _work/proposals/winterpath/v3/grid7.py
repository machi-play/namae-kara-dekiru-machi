# python3 grid7.py out.png : the 316 sheet: close views (rows = landmark, columns 0 / 5 / 7) in a winter block and a spring block, then v7 in the default whole-town view (winter | spring)
import sys
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/winterpath/v3/img7/';FN='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
F=ImageFont.truetype(FN,30);FB=ImageFont.truetype(FN,40);FS=ImageFont.truetype(FN,22)
V=[(0,'0 現在'),(5,'5 名所ごとの舗装（前の案）'),(7,'7 5を町の作りで（今回）')]
T=[(0,'お寺','延段'),(2,'お城','切石敷き'),(3,'温泉','石畳（setts）'),(4,'時計台','赤レンガ'),(8,'公園','真砂土＋木の縁'),(9,'スタジアム','コンクリート平板')]
s=.4;w,h=Image.open(D+'t0_v0_冬_path.png').size;W,H=int(w*s),int(h*s);LW=260;G=8;HH=60;SH=70
o=Image.new('RGB',(LW+(W+G)*3,HH+3*SH+3*len(T)*(H+G)),'#f6f3ec');dr=ImageDraw.Draw(o)
for j,(v,l) in enumerate(V):dr.text((LW+j*(W+G)+10,12),l,font=F,fill='#24231f')
y=HH
def band(t):
  global y;dr.rectangle([0,y,o.width,y+SH-10],fill='#24231f');dr.text((16,y+8),t,font=FB,fill='white');y+=SH
def lab(n,m):dr.text((14,y+H//2-40),n,font=FB,fill='#24231f');dr.text((14,y+H//2+12),m,font=FS,fill='#4b473f')
for sea,t in [('冬','冬・小道の近く'),('春','春・小道の近く（5・7は全季節の変更）')]:
  band(t)
  for k,n,m in T:
    lab(n,m)
    for j,(v,l) in enumerate(V):o.paste(Image.open(f'{D}t{k}_v{v}_{sea}_path.png').convert('RGB').resize((W,H),Image.LANCZOS),(LW+j*(W+G),y))
    y+=H+G
band('7 まわりの風景と（少し引いたカメラ）　左：冬　右：春')
for k,n,m in T:
  lab(n,m)
  for j,sea in enumerate(['冬','春']):o.paste(Image.open(f'{D}t{k}_v7_{sea}_wide.png').convert('RGB').resize((W,H),Image.LANCZOS),(LW+j*(W+G),y))
  y+=H+G
o.save(sys.argv[1]);print(sys.argv[1],o.size)
