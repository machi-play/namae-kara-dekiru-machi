#!/usr/bin/env python3
"""Builds the private test page in page/ from the frozen copy index_orig.html of the main app (never touched): index.html (one card per page, the two
two-person towns, as bridge3/pk/page) and v0.html (the app unchanged), v1.html (+ fix_twonames.py), v5..v8.html (fix_bridge3.py --variant N, then
fix_twonames.py). Each app gets, before </body>, the two-name hook of bridge3/pk/page (switch to ふたりのまち and fill the second name from the #hash)
and the scratchpad's autogo.html (fills the first name and sends the form)."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC, OUT, W = D + 'index_orig.html', D + 'page/', D + 'work/'
B3 = '/home/user/proposals/bridge3/fix_bridge3.py'
TWO = """<script>/* test page: a town for two from the #hash (name|birth|name2|birth2): switch to ふたりのまち and fill the second name; the auto-build below fills the first and sends the form */addEventListener('load',()=>{const [,,n2,b2]=decodeURIComponent(location.hash.slice(1)).split('|');if(!n2)return;let k=0;const t=setInterval(()=>{const m=document.getElementById('m2'),i=document.getElementById('n2');if(!m||!i||!document.querySelector('#stage canvas')){if(++k>240)clearInterval(t);return}clearInterval(t);m.click();i.value=n2;document.getElementById('b2').value=b2||''},250)})</script>"""
AUTO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read().strip()


def page(t):
    assert t.count('</body>') == 1
    return t.replace('</body>', TWO + AUTO + '</body>')


def run(*a):
    subprocess.run([sys.executable, *a], check=True, stdout=subprocess.DEVNULL)


os.makedirs(OUT, exist_ok=True); os.makedirs(W, exist_ok=True)
open(OUT + 'v0.html', 'w', encoding='utf-8').write(page(open(SRC, encoding='utf-8').read()))
run(D + 'fix_twonames.py', '--src', SRC, '-o', W + 'v1.html')
for v in (5, 6, 7, 8):
    run(B3, '--variant', str(v), '--src', SRC, '-o', W + 'b%d.html' % v)
    run(D + 'fix_twonames.py', '--src', W + 'b%d.html' % v, '-o', W + 'v%d.html' % v)
    os.remove(W + 'b%d.html' % v)
for v in (1, 5, 6, 7, 8):
    open(OUT + 'v%d.html' % v, 'w', encoding='utf-8').write(page(open(W + 'v%d.html' % v, encoding='utf-8').read()))
INDEX = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ふたりのまち：名前の出し方と橋のかけ方</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px 10px 0;overflow-x:auto;flex:none}nav+nav{padding-bottom:10px}
button{flex:none;font:inherit;font-weight:700;min-height:44px;max-width:22em;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}
button small{display:block;font-weight:500;font-size:13px;opacity:.75}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
iframe{flex:1;width:100%;border:0}
.foot{flex:none;margin:0;padding:6px 12px;font-size:12px;opacity:.75}
.foot a{color:inherit}
</style></head><body>
<nav id="v"></nav><nav id="s"></nav>
<iframe id="f" title="まち"></iframe>
<p class="foot">漢字データ：<a href="https://www.edrdg.org/wiki/index.php/KANJIDIC_Project" target="_blank" rel="noopener">KANJIDIC2</a>（EDRDG、CC BY-SA 4.0）</p>
<script>{
const C=[["v0","0 現在","上の名前は「○○ と ○○ のまち」。橋は最初からかかっている"],
 ["v1","名前だけ（橋は最初から）","上の名前が「○○＆○○ のまち」になり、まちができたら「○○のまちと○○のまちがつながりました」と出る"],
 ["v5","案5 クレーン船","川からアーチが立ち、クレーン船が橋の板を一枚ずつつり下ろして、両岸から真ん中へつないでいく。かけ終わると、つながったことを知らせる。参考：起重機船で橋桁をかける工事"],
 ["v6","案6 はね橋","両岸の橋の板が立ったところから倒れてきて、真ん中でぴたりと合う。かけ終わると、つながったことを知らせる。参考：東京の勝鬨橋"],
 ["v7","案7 船が運ぶ","クレーン船が川をのぼって、できあがった橋をまるごと運び、アーチの上に下ろす。リボンが切れて紙ふぶき。かけ終わると、つながったことを知らせる。参考：大きな橋をまるごと船で運んでかける工事"],
 ["v8","案8 空から落ちてくる","できあがった橋が、まちの建物と同じように空から落ちてきて、ぽよんと着く。かけ終わると、つながったことを知らせる。参考：まちができるときの、ものが落ちてくる動き"]],
 S=[["陽翔5月＋結愛8月","陽翔|2000-05-01|結愛","2000-08-01"],["凪正8月＋希正7月","凪正|2000-08-01|希正","2000-07-01"]];
const v=document.getElementById('v'),s=document.getElementById('s'),f=document.getElementById('f');
v.innerHTML=C.map(([k,t,n])=>`<button data-v="${k}">${t}<small>${n}</small></button>`).join('');
s.innerHTML=S.map(([t],i)=>`<button data-s="${i}">${t}</button>`).join('');
const parse=()=>{const [a,b]=location.hash.slice(1).split('-'),k=C.some(c=>c[0]===a)?a:C[1][0],d=S[+b]?b:'0';return [k,d]};
let last='';const show=()=>{const [k,d]=parse(),src=k+'.html#'+encodeURIComponent(S[+d][1]+'|'+S[+d][2]);if(src!==last){f.src=src;last=src}
  for(const b of v.children)b.setAttribute('aria-pressed',b.dataset.v===k);for(const b of s.children)b.setAttribute('aria-pressed',b.dataset.s===d)};
v.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.v+'-'+parse()[1]});
s.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=parse()[0]+'-'+b.dataset.s});
addEventListener('hashchange',show);show();
}</script>
</body></html>
"""
open(OUT + 'index.html', 'w', encoding='utf-8').write(INDEX)
print('ok', sorted(os.listdir(OUT)))
