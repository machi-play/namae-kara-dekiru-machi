#!/usr/bin/env python3
"""builds the private comparison page in page/: index.html (cards 0 現在 + 1..3, chosen by #v0..#v3) showing the app in a frame,
v0.html..v3.html = index_orig.html + fix_demoout.py --variant N, and the before/after GIFs. The app itself is never touched."""
import hashlib, os, shutil, sys
D = '/home/user/proposals/demoout/'
sys.path.insert(0, D)
import fix_demoout as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode()).hexdigest())
P = D + 'page/'
os.makedirs(P, exist_ok=True)
for v in range(4):
    open(P + f'v{v}.html', 'w', encoding='utf-8').write(F.apply(ORIG, v))
    g = '/home/user/review/issues/407_demo_vanish_now.gif' if v == 0 else f'/home/user/review/issues/407_demo_vanish_v{v}.gif'
    if os.path.exists(g):
        shutil.copy(g, P + f'g{v}.gif')
CARDS = [(0, '現在', 'まちの絵・名前・月・チップが 5em の幅に縮みながら消え、下の手順が上下にずれる', ''),
         (1, 'そっと溶ける', '絵も文字もその場の大きさのまま、.35 秒で薄くなって消える', 'スライドショーのクロスディゾルブ'),
         (2, '少し沈んで消える', '文字は溶けるように消え、まちの絵は 14px 下へ沈みながら薄くなる', '舞台の場面転換で迫りが下がる'),
         (3, '空の色になって消える', '文字は溶けるように消え、まちの絵はまず空の色に覆われてから消える', '映画の場面転換のフェード・トゥ・カラー')]
cards = ''.join(f'<div><a class="c" href="#v{v}" data-v="{v}"><b>{v} {n}</b><span>{d}</span>' + (f'<i>参考: {r}</i>' if r else '') + '</a></div>' for v, n, d, r in CARDS)
html = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>説明画面のまちの消え方</title>
<meta name="claude:search" content="A private test page comparing ways the small 3D demo town on a name-to-town toy's how-to card leaves the screen at the end of each round. Pick a card to load that version in a phone-sized or desktop-sized frame and watch the demo loop; a short before and after animation sits on each card.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fbf6ee,#1d1a16);--ink:light-dark(#2d2a24,#f3ece0);--card:light-dark(#fff,#2b2722);--acc:#d9573b}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 "Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif}}
h1{{font-size:22px;margin:14px 16px 4px}}
.cs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:10px;padding:8px 16px}}
details{{font-size:13px;padding:0 4px}}summary{{cursor:pointer;min-height:32px}}.cs>div{{display:grid;gap:4px}}.c{{display:grid;gap:4px;align-content:start;padding:10px 12px;border-radius:14px;background:var(--card);color:inherit;text-decoration:none;border:2px solid transparent;min-height:44px}}
.c b{{font-size:16px}}.c span{{font-size:13px}}.c i{{font-style:normal;font-size:13px;opacity:.75}}details img{{width:100%;max-height:260px;object-fit:contain;border-radius:10px;margin-top:4px}}
.c[aria-current=true]{{border-color:var(--acc)}}.c:focus-visible{{outline:3px solid #e9a23b}}
.bar{{display:flex;gap:8px;padding:4px 16px;flex-wrap:wrap}}.bar button{{font:inherit;font-weight:700;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:var(--card);color:var(--ink);cursor:pointer}}.bar button[aria-pressed=true]{{background:var(--acc);color:#fff}}
.fw{{display:flex;justify-content:center;padding:8px 16px 24px}}iframe{{border:0;border-radius:14px;background:#fff;width:390px;height:760px;max-width:100%}}iframe.d{{width:1000px;height:577px}}
</style></head><body>
<h1>説明画面のまちの消え方</h1>
<div class="cs">{cards}</div>
<div class="bar"><button id="ph" aria-pressed="true">スマホ 390×760</button><button id="dk" aria-pressed="false">パソコン 1000×577</button></div>
<div class="fw"><iframe id="f" title="まちのアプリ"></iframe></div>
<script>{{
const f=document.getElementById('f'),cs=[...document.querySelectorAll('.c')];
cs.forEach(c=>{{const v=c.dataset.v,im=new Image();im.src='g'+v+'.gif';im.alt='';im.onload=()=>{{const d=document.createElement('details'),m=document.createElement('summary');m.textContent='消え方の見本';d.append(m,im);d.addEventListener('click',e=>e.stopPropagation());c.after(d)}}}});
const show=()=>{{const v=(/^#v([0-3])$/.exec(location.hash)||[0,'1'])[1];cs.forEach(c=>c.setAttribute('aria-current',c.dataset.v===v));if(f.dataset.v!==v){{f.dataset.v=v;f.src='v'+v+'.html'}}}};
const sz=d=>{{f.classList.toggle('d',d);document.getElementById('ph').setAttribute('aria-pressed',!d);document.getElementById('dk').setAttribute('aria-pressed',d)}};
document.getElementById('ph').addEventListener('click',()=>sz(false));document.getElementById('dk').addEventListener('click',()=>sz(true));
addEventListener('hashchange',show);show();
}}</script></body></html>'''
open(P + 'index.html', 'w', encoding='utf-8').write(html)
print('ok', sorted(os.listdir(P)))
