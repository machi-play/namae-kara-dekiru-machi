from PIL import Image,ImageDraw,ImageFont
import os
D='/home/user/proposals/orchard/shots/'
cols=[('春','_春_close'),('夏','_夏_close'),('秋','_秋_close'),('冬','_冬_close'),('夜（秋）','_night'),('遠景（秋）','_far')]
rows=['0 現在','1 りんご園','2 梨棚','3 みかんの段々畑','4 桃園','5 ぶどう棚']
W,H=330,228;LW=150;TH=34
f=None
for p in ['/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc']:
    if os.path.exists(p): f=ImageFont.truetype(p,18);break
if f is None:
    import glob;c=glob.glob('/usr/share/fonts/**/*CJK*',recursive=True)+glob.glob('/usr/share/fonts/**/*Gothic*',recursive=True);f=ImageFont.truetype(c[0],18) if c else ImageFont.load_default()
img=Image.new('RGB',(LW+W*len(cols),TH+H*len(rows)),'#fbf7f0');d=ImageDraw.Draw(img)
for j,(t,_) in enumerate(cols):d.text((LW+j*W+10,7),t,fill='#3b332b',font=f)
for i,r in enumerate(rows):
    d.text((10,TH+i*H+H//2-12),r,fill='#3b332b',font=f)
    for j,(_,suf) in enumerate(cols):
        im=Image.open(D+f'v{i}{suf}.png').convert('RGB');im.thumbnail((W-6,H-6));img.paste(im,(LW+j*W+3,TH+i*H+3))
img.save('/home/user/proposals/orchard/preview.png');print(img.size)
