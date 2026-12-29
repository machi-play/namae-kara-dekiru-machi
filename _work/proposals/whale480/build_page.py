#!/usr/bin/env python3
"""Test page for 鯨 travel: page/index.html (cards + iframe) and page/v0..v2.html (the catalog page built from main, or main + fix_whale.py --variant N).
usage: build_page.py   (reads index_orig.html; the catalog builder lives in work/cat/)"""
import pathlib,shutil,subprocess
D=pathlib.Path(__file__).parent;W=D/'work';C=W/'cat';P=D/'page'
PICK='''<script>{const go=()=>{if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}const k=CAT_ITEMS_ALL.findIndex(i=>i.n==="鯨");if(location.hash==="#all")CAT_ITEMS_ALL[k].f=null;if(k>=0)__catShow(k)};go()}</script></body>'''
for v in (0,1,2):
    src=D/'index_orig.html'
    if v: subprocess.run(['python3',str(D/'fix_whale.py'),'--variant',str(v),'--src',str(src),'-o',str(W/f'v{v}.html')],check=True);src=W/f'v{v}.html'
    shutil.copy(src,C/'index_orig.html');subprocess.run(['python3','build_page.py'],cwd=C,check=True)
    h=(C/'index.html').read_text()
    assert h.count('</body>')==1
    (P/f'v{v}.html').write_text(h.replace('</body>',PICK))
(P/'index.html').write_text('''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>鯨の泳ぐ海：比べる</title>
<meta name="claude:search" content="3Dのまちの鯨が、同じ場所でジャンプするだけでなく海を泳いで移動するように、案ごとに切り替えて見比べるテストページ。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px 10px 0;overflow-x:auto;flex:none}nav+nav{padding-bottom:10px}
button{flex:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}
button small{display:block;font-weight:500;font-size:13px;opacity:.75}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
iframe{flex:1;width:100%;border:0}
</style></head><body>
<nav id="p"></nav><nav id="n"></nav>
<iframe id="f" title="鯨の泳ぐ海"></iframe>
<script>{
const V=[['v0','0 現在','同じ場所でジャンプをくり返す'],['v1','案1 岸ぞいを行き来','小笠原の岸から見る鯨のように、岸と平行に泳いで往復'],['v2','案2 気ままに回遊','座間味・奄美の鯨のように、潜るたびに向きを変える']];
const P=[['sea','海の近く','鯨のいる海'],['all','まち全体','いつもの視点']];
const n=document.getElementById('n'),p=document.getElementById('p'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s])=>`<button data-k="${k}">${t}<small>${s}</small></button>`).join('');
p.innerHTML=P.map(([k,t,s])=>`<button data-p="${k}">${t}<small>${s}</small></button>`).join('');
const parse=()=>{const [a,b]=location.hash.slice(1).split('-');return [V.some(v=>v[0]===a)?a:'v0',P.some(q=>q[0]===b)?b:'sea']};
const show=()=>{const [k,q]=parse();f.src=k+'.html#'+q;for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k);for(const b of p.children)b.setAttribute('aria-pressed',b.dataset.p===q)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k+'-'+parse()[1]});
p.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=parse()[0]+'-'+b.dataset.p});
addEventListener('hashchange',show);show();
}</script>
</body></html>
''')
print('ok')
