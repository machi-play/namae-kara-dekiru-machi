#!/usr/bin/env python3
"""Builds the private test page /home/user/proposals/templesnow/page/: index.html (cards) and v0.html (the app as it is) .. v3.html (fix_templesnow.py --variant 1..3),
each the element catalog page (the catalog harness's build_page.py) opening on お寺と五重塔 in winter. Reads the main app, never writes it."""
import hashlib, os, shutil, subprocess, sys
D = '/home/user/proposals/templesnow/'
MAIN = '/home/user/name-town/index.html'
CAT = '/tmp/claude-0/s/053378638906/scratchpad/mw/before'
print('main md5', hashlib.md5(open(MAIN, 'rb').read()).hexdigest())
FIRST = "const first=()=>{if(R3.ready&&R3.cat)show(0);else setTimeout(first,50)};first()}"
FIRST2 = ("const first=()=>{if(R3.ready&&R3.cat){/* [templesnow page] open on the temple in winter */bar.querySelector('button[data-s=\"冬\"]').click();"
          "show(Math.max(0,IT.findIndex(i=>i.n==='お寺と五重塔')))}else setTimeout(first,50)};first()}")
for v in range(4):
    w = D + 'work/c%d' % v
    shutil.rmtree(w, ignore_errors=True)
    shutil.copytree(CAT, w)
    if v:
        subprocess.run([sys.executable, D + 'fix_templesnow.py', '--variant', str(v), '--src', MAIN, '-o', w + '/index_orig.html'], check=True)
    else:
        shutil.copy(MAIN, w + '/index_orig.html')
    subprocess.run([sys.executable, 'build_page.py'], cwd=w, check=True, stdout=subprocess.DEVNULL)
    t = open(w + '/index.html', encoding='utf-8').read()
    assert t.count(FIRST) == 1 and t.count('KANJIDIC2</a>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(t.replace(FIRST, FIRST2))
V = [('v0', '0 現在', '屋根がどれも一面まっ白なかたまりで、軒先まで白く、屋根の形が消える。参道も石段も石灯籠も雪に埋もれる', '参考なし（いまのアプリ）'),
     ('v1', '案1 軒と棟の線', '屋根は白く、軒先の瓦・棟・隅棟が細い黒い線で残る。反りあがった軒の先と軒の裏は暗いまま。上の急なところは雪がうすく、瓦の筋がすける。五重塔は白い屋根と暗い軒が交互に重なる',
      '参考：雪の金閣寺（白い屋根に、軒先と棟の黒い線がくっきり残る）、雪の醍醐寺五重塔'),
     ('v2', '案2 雪かきした参道', '案1に加えて、山門から本堂までの石畳と石段を朝のうちに雪かき。両わきに低い雪の土手。石灯籠は笠の上にだけ丸い雪',
      '参考：雪の朝の清水寺や浅草寺（参道と石段を雪かきし、両わきに雪を寄せる）'),
     ('v3', '案3 雪国の寺', '案2を深い雪にしたもの。屋根は棟まで厚く白く、軒先から雪が丸くせり出す（雪庇）。土手も灯籠の雪も高い',
      '参考：冬の永平寺（福井の雪深い禅寺。軒から雪がせり出す）')]
cards = ',\n '.join("['%s','%s','%s','%s']" % c for c in V)
open(D + 'page/index.html', 'w', encoding='utf-8').write("""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>冬のお寺：比べる</title>
<meta name="claude:search" content="3Dのまちのお寺と五重塔の冬の見え方を、今の見え方と三つの案（軒と棟の黒い線が残る屋根、雪かきした参道と石段、雪国の深い雪と雪庇）とで切り替えて見比べるテストページ。どの案も冬のお寺から開く。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px;overflow-x:auto;flex:none}
button{flex:1 0 220px;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}
button small{display:block;font-weight:500;font-size:13px;opacity:.8}
button i{display:block;font-style:normal;font-weight:500;font-size:12px;opacity:.65;margin-top:2px}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
iframe{flex:1;width:100%;border:0}
</style></head><body>
<nav id="n" aria-label="案"></nav>
<iframe id="f" title="冬のお寺と五重塔"></iframe>
<script>{
const V=[""" + cards + """];
const n=document.getElementById('n'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s,r])=>`<button data-k="${k}">${t}<small>${s}</small><i>${r}</i></button>`).join('');
const cur=()=>V.some(v=>v[0]===location.hash.slice(1))?location.hash.slice(1):'v0';
const show=()=>{const k=cur();f.src=k+'.html';for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k});
addEventListener('hashchange',show);show();
}</script>
</body></html>
""")
print('ok')
