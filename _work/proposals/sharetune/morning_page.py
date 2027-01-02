# the pictures page: 今 / 1 / 2 side by side for the morning towns, and the day's picture of the current body
import json,base64,io
from PIL import Image
D='/tmp/claude-0/s/639608065090/scratchpad/tunem/'
M=json.load(open(D+'meas.json'))
def img(f):
    im=Image.open(D+f).convert('RGB').resize((720,900),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=88); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def word(v): return '読みやすい' if v>=7 else 'ふつう' if v>=4.5 else '読みにくい'
towns=[('asa','「朝町」 2文字'),('hi','「旭が丘」 3文字'),('mi','「朝美川町」 4文字'),('two','「朝衣川町」 ふたりのまち')]
lab={'now':'今','1':'1 こい朝の青空','2':'2 白い朝もや'}
desc={'now':'紺の文字、うしろに丸い白いぼかし','1':'昼と同じつくり。空を朝の青にして、文字は白','2':'空はあわいまま。上に白い朝もや、文字は紺のまま'}
h=['''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>朝のまちの送る絵</title><style>
*{box-sizing:border-box}body{margin:0;background:#ececec;color:#222;font:500 15px/1.6 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",sans-serif}
main{max-width:1180px;margin:0 auto;padding:14px 10px 40px}h1{font-size:19px;margin:6px 0 4px}h2{font-size:16px;margin:26px 0 8px}p{margin:4px 0 10px}
.row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.one{max-width:380px}
figure{margin:0;background:#fff;border:1px solid #cfcfcf;border-radius:10px;overflow:hidden}figure img{display:block;width:100%;height:auto}
figcaption{padding:6px 8px 8px;font-size:13px;line-height:1.45}figcaption b{display:block;font-size:14px}figcaption span{color:#555;font-size:12px;display:block}
ul{margin:4px 0 10px;padding-left:1.3em}
@media(max-width:560px){.row{grid-template-columns:minmax(0,1fr)}}
</style></head><body><main><h1>朝のまちの送る絵：名前の読みやすさ</h1>
<p>昼の絵は読みやすく直しましたが、朝の絵はまだ前のままです。朝の絵の案を2つ作りました。左が今、まん中が案1、右が案2です。</p>
<ul><li><b>1 こい朝の青空</b>：昼と同じつくり。名前のうしろの空を、昼より少しむらさきよりの朝の青にして、文字は白、うすい紺のかげ。下のほうはあわい空と朝のもも色のまま。</li>
<li><b>2 白い朝もや</b>：空はあわいまま、上に白い朝もやをかけて、文字は紺のまま。黄色のしるしは少しこい黄色。</li>
<li>どちらも：「〜のまち」の行を少し大きく、左右の線を少し太く、雲を少し下に（昼と同じ）。青のなかま・黄色のしるし・ラベルの色は変えていません。</li></ul>
<p>絵の下の数字は、文字とそのうしろの空の色のちがい（大きいほど読みやすい。7以上：読みやすい、4.5以上：ふつう）。白い文字の案1は、かげを入れない数字で、いちばん下の昼の絵と同じ数字です。</p>''']
for tag,t in towns:
    h.append('<h2>%s</h2><div class="row">'%t)
    for k in ('now','1','2'):
        m=M[tag+'_'+k]
        h.append('<figure><img src="%s" alt="%s %s"><figcaption><b>%s</b>%s<span>名前 %.1f（%s）・「〜のまち」 %.1f・しるし %.1f</span></figcaption></figure>'%(img('h_%s_%s_full.png'%(tag,k)),t,lab[k],lab[k],desc[k],m['name'],word(m['name']),m['who'],m['mk']))
    h.append('</div>')
m=M['kumo_now']
h.append('<h2>くらべる用：昼の絵（今のまま）</h2><div class="row one" style="grid-template-columns:minmax(0,1fr)"><figure><img src="%s" alt="昼の絵"><figcaption><b>昼「雲野」</b>もう直してある昼の絵<span>名前 %.1f（%s）・「〜のまち」 %.1f・しるし %.1f</span></figcaption></figure></div></main></body></html>'%(img('h_kumo_now_full.png'),m['name'],word(m['name']),m['who'],m['mk']))
open('/tmp/claude-0/s/639608065090/scratchpad/mornpage/index.html','w',encoding='utf-8').write(''.join(h)); print('ok')
