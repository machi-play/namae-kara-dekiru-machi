#!/usr/bin/env python3
"""Builds the private test page in page/: index.html (cards + 「もう一度」 + an iframe) and v0.html (the app unchanged), v1.html, v2.html
(the app with fix_bridgefit.py --variant N). Each vN.html is the whole app with one page-only hook: the opening is skipped, the town for two
(陽翔 5月 + 結愛 8月: 結翔町, two districts and the 陽結橋 over the river) is built at once, the curtain is let go as soon as it can be, and
a message 'again' from index.html (「もう一度」) builds it again. Source: the frozen copy index_orig.html (the app itself is never touched)."""
import hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = D + 'index_orig.html'
OUT = D + 'page/'
NAMES = ('陽翔', '2000-05-01', '結愛', '2000-08-01')
orig = open(SRC, encoding='utf-8').read()
print('source md5', hashlib.md5(orig.encode('utf-8')).hexdigest())
HOOK = """renderSaved();setMode('one');
/* test page only: the opening is skipped and the town for two is built at once; the curtain is let go as soon as it can be; a message 'again' from the page around it builds it again */
{const op=$('op');if(op){op.click();op.click()}
  new MutationObserver(()=>{const mk=$('mk');if(mk.classList.contains('can'))mk.dispatchEvent(new PointerEvent('pointerdown',{cancelable:true}))}).observe($('mk'),{attributes:true,attributeFilter:['class']});
  const again=()=>{$('m2').click();$('n1').value='%s';$('b1').value='%s';$('n2').value='%s';$('b2').value='%s';syncMD();update();go()};addEventListener('message',e=>{if(e.data==='again')again()});again()}""" % NAMES
def page(t):
    a = "renderSaved();setMode('one');"
    assert t.count(a) == 1
    return t.replace(a, HOOK)
os.makedirs(OUT, exist_ok=True)
open(OUT + 'v0.html', 'w', encoding='utf-8').write(page(orig))
for v in (1, 2):
    tmp = D + 'work/_v%d.html' % v
    subprocess.run([sys.executable, D + 'fix_bridgefit.py', '--variant', str(v), '--src', SRC, '-o', tmp], check=True)
    open(OUT + 'v%d.html' % v, 'w', encoding='utf-8').write(page(open(tmp, encoding='utf-8').read()))
    os.remove(tmp)
INDEX = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ふたりのまちの橋：比べる</title>
<meta name="claude:search" content="3Dのまちで、ふたりの名前からできたまちの川に、まちができたあと橋がはまる動きを、案ごとに切り替えて見比べるテストページ。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px;overflow-x:auto;flex:none}
button{flex:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}
button small{display:block;font-weight:500;font-size:13px;opacity:.75}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
#again{margin-left:auto;align-self:center;background:var(--ac);color:#fff}
iframe{flex:1;width:100%;border:0}
</style></head><body>
<nav><span id="n" style="display:contents"></span><button id="again" type="button">もう一度</button></nav>
<iframe id="f" title="ふたりのまち"></iframe>
<script>{
const V=[['v0','0 現在','橋は最初からかかっている'],['v1','1 橋桁の架設','クレーンで吊り下ろし、橋台にはめ込む'],['v2','2 張り出し架設の閉合','両岸からのびて、真ん中でつながる']];
const n=document.getElementById('n'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s])=>`<button type="button" data-k="${k}">${t}<small>${s}</small></button>`).join('');
const cur=()=>{const k=location.hash.slice(1);return V.some(v=>v[0]===k)?k:'v1'};
const show=()=>{const k=cur();f.src=k+'.html';for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k});
document.getElementById('again').addEventListener('click',()=>f.contentWindow.postMessage('again','*'));
addEventListener('hashchange',show);show();
}</script>
</body></html>
"""
open(OUT + 'index.html', 'w', encoding='utf-8').write(INDEX)
print('ok', sorted(os.listdir(OUT)))
