#!/usr/bin/env python3
"""builds the tuning page for 案6's picture: pk6/tune/index.html (one file; the app is only read).

  pk6/tune/work/out_v6.html   the app + fix_share6.py --variant 6 (as the app will be)
  pk6/tune/work/v6.html       the same + the test pages' auto-start (for the shots, dkchk and the gate)
  pk6/tune/index.html         the same app with, for this test page only: the island kept between redraws, a handle on SH6L / shCard,
                              and a panel over the app (the picture big on the left, the layout's sliders on the right; under it on a phone)
"""
import json, os, subprocess, sys
D = '/home/user/proposals/share/'
P = D + 'pk6/tune/'
SRC = '/home/user/name-town/index.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
os.makedirs(P + 'work', exist_ok=True)
subprocess.run([sys.executable, D + 'fix_share6.py', '--src', SRC, '-o', P + 'work/out_v6.html', '--variant', '6'], check=True)
app = open(P + 'work/out_v6.html', encoding='utf-8').read()
assert app.count('</body>') == 1
open(P + 'work/v6.html', 'w', encoding='utf-8').write(app.replace('</body>', GO + '</body>'))
sys.path.insert(0, D)
import fix_share6
LAY = fix_share6.LAYOUT

# ---- test-page-only hooks inside the app's module
def sub(t, old, new):
    assert t.count(old) == 1, old[:60]
    return t.replace(old, new)
t = sub(app, 'const I=shIsle(1200,1100)', 'const I=shIsleC(1200,1100)')
TEXT = "const shText=S=>`${shOpen(S)}わたしの名前からできたまちは「${S.T.name}」。${shWhyTxt(S)}。 #名前からできるまち`;"
t = sub(t, TEXT, TEXT + """
/* [tune] test page only: the island kept while the town and its size stay the same (so a slider only redraws the 2D layout), and a handle for the panel */
let shIC=null;const shIsleC=(W,H)=>{if(!shIC||shIC.T!==town||shIC.W!==W||shIC.H!==H)shIC={T:town,W,H,I:shIsle(W,H)};return shIC.I};
window.SH6TUNE={L:SH6L,size:SHZ.tall,fontText:SH6T,card:shCard,about:shAbout,lm:sh6Lm,town:()=>town,isle:()=>shIC&&shIC.I};""")
# the town's 3D is built: say so (SH6BUILT, the panel's start signal), and skip the rest of the making-of at once by the app's own skip (as a tap on it would)
t = sub(t, "render3D(T,()=>tok===mkTok,()=>{ready=true;open();", "render3D(T,()=>tok===mkTok,()=>{ready=true;open();/* [tune] */window.SH6BUILT=T;fin();")

# ---- the panel
TOWNS = [('翔', '翔|2000-05-01', '1文字'), ('結愛と陽翔', '結愛|2000-07-01|陽翔|2000-05-01', 'ふたり'),
         ('美空翔太郎', '美空翔太郎|2001-10-12', '長い名前'), ('アレクサンドラ', 'アレクサンドラ|1999-12-24', 'カタカナ')]
# [group, [(key, label, min, max, step)]]
GROUPS = [
    ('上の札（位置・大きさ）', [('labelY', '上からの位置', 0, 140, 1), ('labelH', '高さ（文字も一緒に変わります）', 40, 130, 1)]),
    ('名前（位置・最大の大きさ）', [('nameY', '位置（大きいほど下）', 140, 340, 1), ('nameMax', '最大の大きさ', 80, 220, 1)]),
    ('「〜のまち」の行（位置）', [('whoY', '位置（大きいほど下）', 260, 520, 1)]),
    ('まちの絵', [('isleTop', '上のすき間（「〜のまち」から）', -60, 160, 1), ('isleBottom', '下のすき間（マイナスだとカードに重なる）', -140, 100, 1),
               ('isleSide', '左右のすき間', 0, 240, 1), ('isleMax', '最大の大きさ（倍）', .5, 2, .01), ('isleDY', '上下のずらし（マイナスで上へ）', -160, 160, 1)]),
    ('下のカード', [('cardSide', '左右のすき間', 0, 180, 1), ('cardBottom', '下のすき間', 0, 200, 1), ('cardH', '高さ', 280, 600, 1), ('cardR', '角の丸み', 0, 140, 1)]),
    ('カードの中', [('pillY', '札の行の位置（カードの上から）', 0, 100, 1), ('tableY', '表の位置（カードの上から）', 70, 220, 1),
               ('rowH', '表の行の間かく', 56, 130, 1), ('cardPad', '左右の余白', 10, 120, 1)]),
    ('雲（位置・大きさ）', [('cloudY', '位置（大きいほど下）', 250, 900, 1), ('cloudS', '大きさ（倍）', .3, 2, .01)]),
]
assert sorted(k for _, g in GROUPS for k, *_ in g) == sorted(LAY), 'every layout key has one slider'
rows = ''
for g, items in GROUPS:
    rows += '<fieldset><legend>%s</legend>' % g
    for k, lab, lo, hi, st in items:
        rows += ('<div class="tr" data-k="%s"><label for="r_%s">%s</label><input type="range" id="r_%s" min="%s" max="%s" step="%s">'
                 '<input type="number" step="%s" aria-label="%s（数字）"></div>') % (k, k, lab, k, lo, hi, st, st, lab)
    rows += '</fieldset>'
towns = ''.join('<button type="button" data-h="%s">%s<small>%s</small></button>' % (h, n, s) for n, h, s in TOWNS)

PANEL = r"""<style>
#tu{position:fixed;inset:0;z-index:2147483000;color-scheme:light;background:#f6efe4;color:#26231e;font:500 15px/1.55 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;
  display:grid;grid-template-columns:minmax(0,1fr) 400px;overflow:hidden}
#tu *{box-sizing:border-box}
/* the app's own form styles (fieldset as flex, label as grid, tall inputs) put back to plain for the panel */
#tu fieldset{display:block}#tu legend{margin:0}#tu label{display:block;gap:0;color:inherit}#tu input{min-height:0;padding:0;border:0;border-radius:0;width:auto;font-size:15px}
#tu input[type=checkbox]{width:20px;height:20px;margin:0;flex:none}
#tu .pv{position:relative;display:grid;place-items:center;padding:16px;min-height:0}
#tu .pv canvas{height:calc(100dvh - 32px);width:auto;max-width:100%;aspect-ratio:4/5;object-fit:contain;border-radius:10px;box-shadow:0 6px 24px rgba(80,50,20,.22);background:#efe3d2}
#tu .st{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#fffaf2;border:1px solid #ead9c6;border-radius:12px;padding:12px 18px;font-weight:700;box-shadow:0 4px 14px rgba(80,50,20,.15);text-align:center}
#tu .st:empty{display:none}
#tu .sd{overflow:auto;border-left:1px solid #ead9c6;background:#fffaf2;padding:16px 16px 40px}
#tu h1{font-size:17px;margin:0 0 4px}#tu .hp{font-size:13px;color:#6b6459;margin:0 0 12px}
#tu .bt{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px;align-items:center}
#tu button{font:inherit;font-weight:700;font-size:14px;min-height:40px;padding:0 14px;border-radius:999px;border:1.5px solid #e6c9b6;background:#fff;color:#26231e;cursor:pointer}
#tu button:hover{border-color:#cf3b1f}#tu button.m{background:#d65f1c;border-color:#d65f1c;color:#fff}
#tu button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}
#tu button small{font-weight:500;font-size:11px;margin-left:5px;opacity:.8}
#tu .gd{display:inline-flex;white-space:nowrap;align-items:center;gap:6px;font-weight:700;font-size:14px;cursor:pointer}
#tu input[type=checkbox],#tu input[type=range]{accent-color:#d65f1c}
#tu fieldset{border:1px solid #ead9c6;border-radius:12px;margin:0 0 12px;padding:8px 12px 10px;background:#fff}
#tu legend{font-weight:800;font-size:14px;padding:0 6px;color:#9a3a14}
#tu .tr{display:grid;grid-template-columns:minmax(0,1fr) 76px;gap:2px 8px;align-items:center;padding:5px 0 5px 8px;border-left:3px solid transparent}
#tu .tr.ch{border-left-color:#d65f1c}
#tu .tr label{grid-column:1/3;font-size:13px;color:#4a4339}
#tu .tr input[type=range]{width:100%;margin:0;height:26px;background:none}
#tu .tr input[type=number],#tu .fr input{font:inherit;font-size:15px;width:100%;min-height:34px;padding:2px 6px;border:1px solid #dcc8b6;border-radius:8px;background:#fff;color:#26231e}
#tu .fr{display:grid;grid-template-columns:1fr 1fr;gap:6px 8px;margin:6px 0 8px}#tu .fr label{font-size:12px;color:#6b6459;display:grid;gap:2px;align-content:end}
#tu textarea{width:100%;height:88px;font:12px/1.4 ui-monospace,monospace;border:1px solid #dcc8b6;border-radius:8px;padding:6px;background:#fff;color:#26231e;resize:vertical}
#tu .nt{font-size:12px;color:#6b6459;margin:4px 0 0}
@media (max-width:860px){
  #tu{display:block;overflow:auto}
  #tu .pv{position:sticky;top:0;z-index:1;background:#f6efe4;padding:8px;border-bottom:1px solid #ead9c6}
  #tu .pv canvas{height:44dvh}
  #tu .sd{border-left:0;overflow:visible}
}
</style>
<div id="tu" role="main" aria-label="画像の余白の調整">
 <div class="pv"><canvas id="tuc" width="1080" height="1350" aria-label="送る画像の見本"></canvas><p class="st" id="tust"></p></div>
 <div class="sd">
  <h1>「まちを送る」の画像：余白の調整（ためし用）</h1>
  <p class="hp">つまみや数字を変えると、画像がすぐに変わります。ちょうどよくなったら「値をコピー」を押して、コピーした文字をそのまま送ってください。値はこのブラウザに残ります。</p>
  <div class="bt"><button type="button" id="tusv" class="m">画像を保存</button><button type="button" id="tucp">値をコピー</button><button type="button" id="turs">元にもどす</button>
   <label class="gd"><input type="checkbox" id="tugd">ガイドを表示</label></div>
  <fieldset><legend>まちを選ぶ</legend>
   <div class="bt" id="tutw">@TOWNS@</div>
   <div class="fr"><label>名前<input id="tun1" maxlength="24"></label><label>誕生日<input id="tub1" type="date"></label>
    <label>もう1人の名前（ふたりのとき）<input id="tun2" maxlength="24"></label><label>誕生日<input id="tub2" type="date"></label></div>
   <button type="button" id="tugo">このまちにする</button>
   <p class="nt">まちを変えると、ページを読みこみ直します（調整した値はそのまま残ります）。</p></fieldset>
  @ROWS@
  <fieldset><legend>コピーする値</legend><textarea id="tujs" readonly aria-label="コピーする値"></textarea>
   <p class="nt">「値をコピー」がうまくいかないときは、ここの文字を全部選んでコピーしてください。</p></fieldset>
 </div>
</div>
<script>/* tuning panel for 案6's picture (this test page only) */(()=>{
const $=id=>document.getElementById(id),K='sh6tune.',DEF=@DEF@,SHF='"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif';
const get=k=>{try{return localStorage.getItem(K+k)}catch(e){return null}},put=(k,v)=>{try{v===null?localStorage.removeItem(K+k):localStorage.setItem(K+k,v)}catch(e){}};
/* the town: the hash the app reads once at the start (name|birth, or two of them); the chosen one is kept, and a switch reloads the page */
const town0=get('town')||'翔|2000-05-01';if(!location.hash)history.replaceState(null,'',location.pathname+location.search+'#'+encodeURIComponent(town0));
let V={...DEF};try{const s=JSON.parse(get('v')||'{}');for(const k in DEF)if(typeof s[k]==='number'&&isFinite(s[k]))V[k]=s[k]}catch(e){}
const st=s=>{$('tust').textContent=s},json=()=>JSON.stringify(V,null,1);
const rows=[...document.querySelectorAll('#tu .tr')];
const show=()=>{rows.forEach(r=>{const k=r.dataset.k,[rg,nb]=r.querySelectorAll('input');rg.value=V[k];if(document.activeElement!==nb)nb.value=V[k];r.classList.toggle('ch',V[k]!==DEF[k])});$('tujs').value=json()};
let H6=null,ready=false,fk='',last=null,qd=0,busy=false,again=false;
const apply=()=>{if(H6)Object.assign(H6.L,V)};
const queue=()=>{if(!qd)qd=requestAnimationFrame(()=>{qd=0;draw()})};
const set=(k,v)=>{if(!isFinite(v))return;V[k]=v;put('v',JSON.stringify(V));show();apply();queue()};
rows.forEach(r=>{const k=r.dataset.k,[rg,nb]=r.querySelectorAll('input');rg.addEventListener('input',()=>set(k,+rg.value));nb.addEventListener('input',()=>{if(nb.value!=='')set(k,+nb.value)});nb.addEventListener('change',show)});
show();
/* the guides: thin lines where each part's room starts and ends */
const guides=(c,W,H,S)=>{const L=V,cy=H-L.cardBottom-L.cardH,cx=L.cardSide,cw=W-2*cx,I=H6.isle();
  c.save();c.lineWidth=2;c.font='700 22px '+SHF;c.textBaseline='bottom';
  const hl=(y,col,tag,x0=0,x1=W,r)=>{c.strokeStyle=col;c.setLineDash([10,7]);c.beginPath();c.moveTo(x0,y+.5);c.lineTo(x1,y+.5);c.stroke();if(tag){c.setLineDash([]);c.fillStyle=col;c.textAlign=r?'right':'left';c.fillText(tag,r?x1-6:x0+6,y-2)}};
  const vl=(x,y0,y1,col)=>{c.strokeStyle=col;c.setLineDash([10,7]);c.beginPath();c.moveTo(x+.5,y0);c.lineTo(x+.5,y1);c.stroke()};
  const R='#e0461c',G='#2e8a4e',B='#8a5a12';
  hl(L.labelY,R,'札');hl(L.labelY+L.labelH,R);
  c.font=`900 ${L.nameMax}px ${SHF}`;c.letterSpacing='0px';const nt=`「${S.T.name}」`,m=c.measureText(nt).width,nf=m>W-260?Math.floor(L.nameMax*(W-260)/m):L.nameMax;c.font='700 22px '+SHF;
  hl(L.nameY+nf*.36,R,'名前の下');hl(L.whoY,R,'「〜のまち」の下');
  const y0=L.whoY+L.isleTop,y1=cy-L.isleBottom;hl(y0,G,'まちの絵の上',L.isleSide,W-L.isleSide,1);hl(y1,G,'まちの絵の下',L.isleSide,W-L.isleSide,1);vl(L.isleSide,y0,y1,G);vl(W-L.isleSide,y0,y1,G);
  if(I){const s=Math.min((W-2*L.isleSide)/I.w,(y1-y0)/I.h,L.isleMax),iw=I.w*s,ih=I.h*s;c.strokeStyle=B;c.setLineDash([3,5]);c.strokeRect((W-iw)/2,y1-ih+L.isleDY,iw,ih)}
  hl(L.cloudY,'#b07a3a','雲',0,260);
  vl(cx,cy,H,R);vl(cx+cw,cy,H,R);hl(H-L.cardBottom,R,'',0,W);hl(cy,R,'カード',0,W);
  const px=cx+L.cardPad,pw=cw-2*L.cardPad;vl(px,cy,cy+L.cardH,G);vl(px+pw,cy,cy+L.cardH,G);hl(cy+L.pillY,G,'',px,px+pw);hl(cy+L.pillY+76,G,'',px,px+pw);
  for(let i=0;i<=3;i++)hl(cy+L.tableY+i*L.rowH,B,'',px,px+pw);
  c.restore()};
const draw=async()=>{if(!ready)return;if(busy){again=true;return}busy=true;try{
  const S=H6.about(),[W,H]=H6.size;
  if(fk!==S.T.name&&document.fonts){fk=S.T.name;await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,H6.fontText+S.who+S.T.name+H6.lm(S).join('')))).catch(()=>{})}
  if(!H6.isle()){st('まちの絵を作っています…');await new Promise(r=>setTimeout(r,60))}
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;H6.card(cv.getContext('2d'),W,H,S);last=cv;st('');
  const c=$('tuc').getContext('2d');c.clearRect(0,0,W,H);c.drawImage(cv,0,0);if($('tugd').checked)guides(c,W,H,S);
 }catch(e){st('画像を作れませんでした：'+e.message);console.error(e)}finally{busy=false;if(again){again=false;queue()}}};
/* wait for the town: start as soon as its 3D is built (the making-of is skipped then) */
st('まちを作っています…');
{const w=setInterval(()=>{H6=window.SH6TUNE||null;if(!H6||!H6.town()||window.SH6BUILT!==H6.town())return;clearInterval(w);ready=true;apply();queue()},50)}
/* buttons */
$('tugd').checked=get('guide')==='1';$('tugd').addEventListener('change',()=>{put('guide',$('tugd').checked?'1':'0');queue()});
const flash=(b,s,t)=>{b.textContent=s;clearTimeout(b._t);b._t=setTimeout(()=>b.textContent=t,2200)};
$('tucp').addEventListener('click',async()=>{const b=$('tucp'),s=json();let ok=false;try{await navigator.clipboard.writeText(s);ok=true}catch(e){}
  if(!ok){const ta=$('tujs');ta.focus();ta.select();try{ok=document.execCommand('copy')}catch(e){}}flash(b,ok?'コピーしました':'下の値を選んでコピーしてください','値をコピー')});
let rs=0;$('turs').addEventListener('click',()=>{const b=$('turs');if(!rs){rs=1;b.textContent='もう一度押すと元にもどります';setTimeout(()=>{rs=0;b.textContent='元にもどす'},3000);return}
  rs=0;V={...DEF};put('v',null);show();apply();queue();flash(b,'元にもどしました','元にもどす')});
$('tusv').addEventListener('click',()=>{if(!last)return;last.toBlob(bl=>{if(!bl)return;const a=document.createElement('a'),u=URL.createObjectURL(bl);a.href=u;a.download=`${H6.about().T.name}_空にうかぶまち.png`;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000)},'image/png')});
/* the towns */
const go=h=>{put('town',h);history.replaceState(null,'',location.pathname+location.search+'#'+encodeURIComponent(h));location.reload()};
$('tutw').querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.h===town0);b.addEventListener('click',()=>go(b.dataset.h))});
{const p=town0.split('|');$('tun1').value=p[0]||'';$('tub1').value=p[1]||'';$('tun2').value=p[2]||'';$('tub2').value=p[3]||''}
$('tugo').addEventListener('click',()=>{const n1=$('tun1').value.trim(),b1=$('tub1').value,n2=$('tun2').value.trim(),b2=$('tub2').value;
  if(!n1||!b1){flash($('tugo'),'名前と誕生日を入れてください','このまちにする');return}if(n2&&!b2){flash($('tugo'),'もう1人の誕生日も入れてください','このまちにする');return}
  go([n1,b1].concat(n2?[n2,b2]:[]).join('|'))});
})()</script>
"""
panel = PANEL.replace('@TOWNS@', towns).replace('@ROWS@', rows).replace('@DEF@', json.dumps(LAY, separators=(',', ':')))
t = sub(t, '</body>', panel + '</body>')
t = sub(t, '<title>', '<title>（ためし用）余白の調整 ')
open(P + 'index.html', 'w', encoding='utf-8').write(t)
print('ok', P + 'index.html', len(t))
