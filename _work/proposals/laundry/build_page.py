#!/usr/bin/env python3
"""build_page.py: the private test page page/ (not published): index.html with the three cards (0 現在, 案1, 案2) and a row of towns with house yards,
and v0.html / v1.html / v2.html, the app (main, main + fix_laundry.py --variant 1 / 2) plus a few lines that build the town of the #hash (name|birth date) on opening and build it again on 「もう一度」."""
import os, json, html, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'page')
SRC = os.path.join(D, 'index_orig.html')
os.makedirs(OUT, exist_ok=True)
AUTO = ("<script>/* test page: build the town for the #hash (name|birth date) once the app is up; the page above asks for it again with 'replay' */(()=>{"
        "const go=()=>{const [n,b]=decodeURIComponent(location.hash.slice(1)).split('|');if(!n)return;let k=0;const t=setInterval(()=>{const f=document.getElementById('f'),i=document.getElementById('n1');"
        "if(!f||!i||!document.querySelector('#stage canvas')){if(++k>240)clearInterval(t);return}clearInterval(t);i.value=n;document.getElementById('b1').value=b||'';f.requestSubmit()},250)};"
        "addEventListener('load',go);addEventListener('message',e=>{if(e.data==='replay')go()})})()</script>")
t0 = open(SRC, encoding='utf-8').read()
T = {'v0': t0}
for n in (1, 2):
    tmp = os.path.join(OUT, '_v%d.tmp' % n)
    subprocess.run([sys.executable, os.path.join(D, 'fix_laundry.py'), '--variant', str(n), '--src', SRC, '-o', tmp], check=True)
    T['v%d' % n] = open(tmp, encoding='utf-8').read(); os.remove(tmp)
for v, t in T.items():
    assert t.count('</body>') == 1
    open(os.path.join(OUT, v + '.html'), 'w', encoding='utf-8').write(t.replace('</body>', AUTO + '</body>'))
C = [["v0", "0 現在", "家の庭の物干しは、コンクリートの台だけが先に地面にあり、柱と竿と洗濯物がひとかたまりで空から落ちてきて、その上に乗ります。"],
     ["v1", "案1 物干しごと、その場にぽんと", "台も柱も竿も洗濯物も、ひとつのまま、その場にぽんと出ます。空からは何も落ちてきません。まわりの人が出てくるのと同じ出かたです。参考：コマ撮り（ストップモーション）の絵本アニメで、物がぽんと現れるところ"],
     ["v2", "案2 物干しが立って、洗濯物がぽん", "物干しが、その場で地面からすっと立ち上がり、立ち終わったところで洗濯物がぽんと竿にかかります。空からは何も落ちてきません。参考：庭に物干しを組み立てて洗濯物を干すまでを、早回しで撮ったタイムラプス映像"]]
S = [["夕子", "夕子", "2000-05-01"], ["城太郎", "城太郎", "2000-03-03"], ["田中稔", "田中稔", "2000-09-20"], ["花子", "花子", "2000-05-01"], ["響", "響", "2000-05-01"]]
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>町ができるときの物干しと洗濯物：比べる</title>
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 sans-serif;display:flex;flex-direction:column;height:100vh}}
nav{{display:flex;gap:8px;padding:10px 10px 0;overflow-x:auto;flex:none}}nav+nav{{padding-bottom:10px}}
button{{flex:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}}
#v button{{flex:1 1 0;max-width:34em}}
button small{{display:block;font-weight:500;font-size:13px;opacity:.75}}
button[aria-pressed=true]{{border-color:var(--ac)}}
#r{{background:var(--ac);color:#fff}}
button:focus-visible{{outline:3px solid var(--ac);outline-offset:2px}}
iframe{{flex:1;width:100%;border:0}}
</style></head><body>
<nav id="v"></nav><nav id="s"></nav>
<iframe id="f" title="まち"></iframe>
<script>{{
const C={json.dumps(C, ensure_ascii=False)},S={json.dumps(S, ensure_ascii=False)};
const v=document.getElementById('v'),s=document.getElementById('s'),f=document.getElementById('f');
v.innerHTML=C.map(([k,t,n])=>`<button data-v="${{k}}">${{t}}<small>${{n}}</small></button>`).join('');
s.innerHTML=S.map(([t],i)=>`<button data-s="${{i}}">${{t}}</button>`).join('')+'<button id="r">もう一度</button>';
const parse=()=>{{const [a,b]=location.hash.slice(1).split('-'),k=C.some(c=>c[0]===a)?a:C[1][0],d=S[+b]?b:'0';return [k,d]}};
let last='';const show=()=>{{const [k,d]=parse(),src=k+'.html#'+encodeURIComponent(S[+d][1]+'|'+S[+d][2]);if(src!==last){{f.src=src;last=src}}
  for(const b of v.children)b.setAttribute('aria-pressed',b.dataset.v===k);for(const b of s.children)if(b.dataset.s)b.setAttribute('aria-pressed',b.dataset.s===d)}};
v.addEventListener('click',e=>{{const b=e.target.closest('button');if(b)location.hash=b.dataset.v+'-'+parse()[1]}});
s.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;if(b.id==='r'){{f.contentWindow.postMessage('replay','*');return}}location.hash=parse()[0]+'-'+b.dataset.s}});
addEventListener('hashchange',show);show();
}}</script>
</body></html>
''')
print('wrote', OUT)
