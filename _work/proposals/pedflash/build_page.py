#!/usr/bin/env python3
"""Builds the private test page (page/index.html + v0/v1/v2.html) for the pedestrian signal flash.
Each vN.html is the element catalog (built by the catalog's own build_page.py from main + fix_pedflash.py --variant N), opening a crossroads
signal close up. index.html switches variants and 昼/夜 by URL hash (#v1-夜)."""
import pathlib, shutil, subprocess, sys
D = pathlib.Path(__file__).parent
CAT = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/mw/before')
W, P = D / 'work', D / 'page'
P.mkdir(exist_ok=True)
# the catalog's 「車がたくさん走る道」 card re-aimed at a pedestrian head: the camera faces the first green-man lamp it finds, 25 deg off its front
GO = r'''<script>{const go=()=>{if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}const k=CAT_ITEMS_ALL.findIndex(i=>i.n==='車がたくさん走る道');const it=CAT_ITEMS_ALL[k];
it.n='交差点の信号';it.c='歩行者信号の青と赤';const cb=document.querySelector('#secs button[data-i="'+k+'"]');cb.querySelector('b').textContent=it.n;cb.querySelector('span').textContent=it.c;
it.f={obj:"o.isMesh&&o.geometry.parameters&&o.geometry.parameters.width===.03&&o.geometry.parameters.height===.034&&o.material.emissive.getHexString()==='00c9a7'&&(window.__hit=o,true)",d:2,el:20,abs:1,
 get az(){const h=window.__hit,v=new h.position.constructor();h.getWorldDirection(v);return Math.atan2(v.x,v.z)*180/Math.PI+25}};
const tod=()=>{const b=document.querySelector('#stbar button[data-t="'+(decodeURIComponent(location.hash.slice(1))||'昼')+'"]');if(b)b.click()};window.__catK=null;/* only sets the time: the card is shown once, below */tod();__catShow(k);addEventListener('hashchange',tod)};go()}</script></body>'''
for v in (0, 1, 2):
    c = W / f'page_c{v}'
    if c.exists(): shutil.rmtree(c)
    shutil.copytree(CAT, c)
    (c / 'index.html').unlink()
    if v: subprocess.run([sys.executable, str(D / 'fix_pedflash.py'), '--variant', str(v), '--src', str(D / 'index_orig.html'), '-o', str(c / 'index_orig.html')], check=True)
    else: shutil.copy(D / 'index_orig.html', c / 'index_orig.html')
    subprocess.run([sys.executable, str(c / 'build_page.py')], check=True)
    h = (c / 'index.html').read_text()
    assert h.count('</body>') == 1
    (P / f'v{v}.html').write_text(h.replace('</body>', GO))
IDX = '''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>歩行者信号の青点滅：比べる</title>
<meta name="claude:search" content="3Dのまちの交差点にある歩行者信号の青点滅を、案ごとに昼と夜で切り替えて見比べるテストページ。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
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
<iframe id="f" title="交差点の信号"></iframe>
<script>{
const V=[['v0','0 現在','青のあと、すぐ赤'],['v1','案1 青点滅 2秒','車の黄色より先に赤（日本の交差点のふつうの順番）'],['v2','案2 青点滅 4秒','車の黄色の間も点滅、横の道の青の0.5秒前に赤']];
const P=[['昼','昼'],['夜','夜']];
const n=document.getElementById('n'),p=document.getElementById('p'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s])=>`<button data-k="${k}">${t}<small>${s}</small></button>`).join('');
p.innerHTML=P.map(([k,t])=>`<button data-p="${k}">${t}</button>`).join('');
const parse=()=>{const [a,b]=decodeURIComponent(location.hash.slice(1)).split('-');return [V.some(v=>v[0]===a)?a:'v0',P.some(q=>q[0]===b)?b:'昼']};
const show=()=>{const [k,q]=parse();f.src=k+'.html#'+encodeURIComponent(q);for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k);for(const b of p.children)b.setAttribute('aria-pressed',b.dataset.p===q)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k+'-'+parse()[1]});
p.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=parse()[0]+'-'+b.dataset.p});
addEventListener('hashchange',show);show();
}</script>
</body></html>
'''
(P / 'index.html').write_text(IDX)
print('ok')
