from PIL import Image, ImageDraw
import numpy as np, base64, io
def cut(path):
    im=Image.open(path).convert('RGB');W,H=im.size;a=np.asarray(im).astype(int);nw=(np.abs(a-a[2,2]).sum(2)>10)
    def runs(v):
        r=[];s=None
        for i,x in enumerate(v):
            if x and s is None:s=i
            if not x and s is not None:
                if i-s>50:r.append((s,i))
                s=None
        if s is not None:r.append((s,len(v)))
        return r
    cx,ry=runs(nw.sum(0)>H*.03),runs(nw.sum(1)>W*.03);out=[]
    for (y0,y1) in ry:
        for (x0,x1) in cx:
            s=max(x1-x0,y1-y0);mx=(x0+x1)//2;my=(y0+y1)//2;c=im.crop((mx-s//2,my-s//2,mx-s//2+s,my-s//2+s)).convert('RGBA')
            m=Image.new('L',(s*4,s*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,s*4-1,s*4-1),radius=int(s*4*.235),fill=255);c.putalpha(m.resize((s,s),Image.LANCZOS));d={}
            for z in (32,64,96,180,360):
                b=io.BytesIO();c.resize((z,z),Image.LANCZOS).save(b,'PNG');d[z]=base64.b64encode(b.getvalue()).decode()
            out.append(d)
    return out
R='/home/user/namae-kara-dekiru-machi/_work/review/next_week_img/'
A=cut(R+'532_icon_na.webp');B=cut(R+'531_icon_ideas.webp');C=cut(R+'533_icon_na2.webp')
names=['1 名（空）','2 名（わく）','3 名（山）','4 名（水べ）','5 名（道）','6 名（夕やけ）','7 町（夕やけ）','8 名（家と窓）','9 ま']
D=list(zip(names,A+[B[5],C[1],B[0]]))
u=lambda b:'data:image/png;base64,'+b
def tab(d,dark):
    return f'<div class="bar {"dk" if dark else ""}"><div class="tab other"><span class="dot"></span><span class="t">べつのページ</span><span class="x">×</span></div><div class="tab on"><img src="{u(d[32])}" width="16" height="16" alt=""><span class="t">名前からできるまち</span><span class="x">×</span></div><div class="tab other"><span class="dot"></span><span class="t">設定</span><span class="x">×</span></div></div>'
rows=''
for n,d in D:
    rows+=f'''<section><h2>{n}</h2>
<div class="grid"><div><p class="lab">タブ（明るい）</p>{tab(d,False)}</div><div><p class="lab">タブ（暗い）</p>{tab(d,True)}</div></div>
<div class="sizes"><figure><img src="{u(d[32])}" width="16" height="16" alt=""><figcaption>タブ</figcaption></figure><figure><img src="{u(d[64])}" width="32" height="32" alt=""><figcaption>お気に入り</figcaption></figure><figure><img src="{u(d[96])}" width="48" height="48" alt=""><figcaption>ショートカット</figcaption></figure><figure><img src="{u(d[180])}" width="60" height="60" alt=""><figcaption>スマホのホーム画面</figcaption></figure><figure><img src="{u(d[360])}" width="180" height="180" alt=""><figcaption>大きく</figcaption></figure></div></section>'''
side=''.join(f'<figure><img src="{u(d[32])}" width="16" height="16" alt=""><figcaption>{n.split(" ")[0]}</figcaption></figure>' for n,d in D)
side2=''.join(f'<figure><img src="{u(d[64])}" width="32" height="32" alt=""><figcaption>{n.split(" ")[0]}</figcaption></figure>' for n,d in D)
t=open('index.html',encoding='utf-8').read();head=t[:t.index('<main>')]
html=head+f'''<main>
<h1>アイコン：小さくした時の見くらべ</h1>
<p>「名」の6つ、残した「町（夕やけ）」、あとから足した「名（家と窓）」、残した「ま」を、もとの画像からそのまま切り出しました。タブに出る大きさ（とても小さい）で、どれが見分けやすいかを見てください。</p>
<section><h2>9つをならべる（タブの大きさ）</h2><div class="strip"><div class="all">{side}</div></div><div class="strip dk"><div class="all">{side}</div></div>
<h2 style="margin-top:14px">9つをならべる（お気に入りの大きさ）</h2><div class="strip"><div class="all">{side2}</div></div><div class="strip dk"><div class="all">{side2}</div></div></section>
{rows}
<p>タブの絵は、ブラウザの見た目をまねたものです。ページの拡大率が100%の時に、本物のタブと同じ大きさになります。</p>
</main></body></html>'''
open('index2.html','w',encoding='utf-8').write(html.replace('<title>アイコン6つ：小さくした時の見くらべ</title>','<title>アイコン：小さくした時の見くらべ</title>'));print(len(html),len(A))
