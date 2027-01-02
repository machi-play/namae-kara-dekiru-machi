# sheet: rows of (label, [images]) with captions, IPAGothic
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
O='/tmp/claude-0/s/053378638906/scratchpad/acs/out/'
cols=[('v0','0 現在（main e91d）'),('v1','1 常緑のまま（同じ形・上だけ雪）'),('v2','2 落葉の枝（ニセアカシア）'),('v3','3 段になった傘（推奨）')]
rows=[('wc','冬・近景'),('ww','冬・引き'),('sc','夏・近景\n（変更なし）')]
W=560;
def load(p):
    im=Image.open(p).convert('RGB');h=int(im.height*W/im.width);return im.resize((W,h),Image.LANCZOS)
ims={(v,r):load(O+f'{v}_{r}.png') for v,_ in cols for r,_ in rows}
H={r:max(ims[(v,r)].height for v,_ in cols) for r,_ in rows}
LW=170;TH=110;pad=10
S=Image.new('RGB',(LW+len(cols)*(W+pad)+pad,TH+sum(H[r]+pad for r,_ in rows)+60),'white');d=ImageDraw.Draw(S)
ft=ImageFont.truetype(F,30);fs=ImageFont.truetype(F,24);fb=ImageFont.truetype(F,34)
d.text((pad,12),'#433 動物園のアカシア：冬の姿（キリンの囲い）',font=fb,fill='#222')
for i,(v,t) in enumerate(cols):d.text((LW+pad+i*(W+pad),66),t,font=ft,fill='#222')
y=TH
for r,t in rows:
    d.multiline_text((pad,y+H[r]//2-14),t,font=fs,fill='#222',spacing=8)
    for i,(v,_) in enumerate(cols):S.paste(ims[(v,r)],(LW+pad+i*(W+pad),y))
    y+=H[r]+pad
d.text((pad,y+12),'夏・春・秋は main と同じ。キリン・えさ台は変更なし。冬の芝の房は main 同様に出さない（underCrown 半径 .26 は不変）。',font=fs,fill='#444')
S.save(sys.argv[1]);print(S.size)
