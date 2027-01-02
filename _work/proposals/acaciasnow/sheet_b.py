import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';O='/tmp/claude-0/s/053378638906/scratchpad/acs/out/'
ft=ImageFont.truetype(F,30);fs=ImageFont.truetype(F,24);fb=ImageFont.truetype(F,36)
W=820;pad=14
def fit(im,w):return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
a=Image.open(O+'v3a_wc.png').convert('RGB');b=Image.open(O+'v3b_wc.png').convert('RGB');s=Image.open(O+'v3b_sc.png').convert('RGB')
box=(60,600,600,1000)  # the hut roof just left of the trunk
A,B=fit(a,W),fit(b,W);ca,cb=fit(a.crop(box),W),fit(b.crop(box),W);S=fit(s,W)
Wt=pad+3*(W+pad);H=80+50+A.height+50+ca.height+60
img=Image.new('RGB',(Wt,H),'white');d=ImageDraw.Draw(img)
d.text((pad,18),'動物園のアカシア（冬）：えさ台の屋根の雪ぬけを直す',font=fb,fill='#222')
y=90
for i,(t,im) in enumerate([('いま（段になった傘）',A),('直した後',B),('夏（変わらない）',S)]):
    x=pad+i*(W+pad);d.text((x,y),t,font=ft,fill='#222');img.paste(im,(x,y+44))
    if i<2:
        sx=W/a.width;d.rectangle([x+box[0]*sx,y+44+box[1]*sx,x+box[2]*sx,y+44+box[3]*sx],outline='#e0503c',width=4)
y2=y+44+A.height+20
for i,(t,im) in enumerate([('屋根の拡大：いま',ca),('屋根の拡大：直した後',cb)]):
    x=pad+i*(W+pad);d.text((x,y2),t,font=ft,fill='#222');img.paste(im,(x,y2+44));d.rectangle([x,y2+44,x+W-1,y2+44+im.height-1],outline='#e0503c',width=4)
x=pad+2*(W+pad);d.multiline_text((x,y2+50),'まん中の段の葉を幹の方へ少し寄せ、\nえさ台の屋根の上に張り出さないようにした。\n屋根は全面に雪がのり、夏の色がのぞかない。\n木の形・キリン・えさ台・ほかの季節はそのまま。',font=fs,fill='#333',spacing=14)
img.save(sys.argv[1]);print(img.size)
