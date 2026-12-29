from PIL import Image,ImageDraw,ImageFont
# preview.png: 0 現在 and 5 観光りんご園 beside the new tree variants 7..9, each season + one tree up close + night + the whole island
D='/home/user/proposals/orchard-apple/shots/'
cols=[('春','春'),('夏','夏'),('秋','秋'),('冬','冬'),('一本の木（秋・寄り）','tree'),('冬の木（寄り）','wtree'),('秋の夜','night'),('島全体（秋）','island')]
rows=[(0,'0 現在'),(5,'5 観光りんご園'),(7,'7 観光園＋開心形の木'),(8,'8 ＋本物の四季'),(9,'9 8の軽量版')]
W,H=330,228;LW=210;TH=36
f=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',19)
img=Image.new('RGB',(LW+W*len(cols),TH+H*len(rows)),'#fbf7f0');d=ImageDraw.Draw(img)
for j,(t,_) in enumerate(cols):d.text((LW+j*W+10,8),t,fill='#3b332b',font=f)
for i,(v,r) in enumerate(rows):
    d.text((10,TH+i*H+H//2-12),r,fill='#3b332b',font=f)
    for j,(_,k) in enumerate(cols):
        im=Image.open(D+f'v{v}_{k}.png').convert('RGB');im.thumbnail((W-6,H-6));img.paste(im,(LW+j*W+3,TH+i*H+3))
img.save('/home/user/proposals/orchard-apple/preview.png');print(img.size)
