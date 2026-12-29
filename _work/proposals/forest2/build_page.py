#!/usr/bin/env python3
"""Build the private test page in page/: index.html (cards, switch by #v0 …) + one copy of the app per card.
v0 main, v0f main + fix_forest2, v1 fix_forest 1, v1f fix_forest 1 + fix_forest2, v2f / v3f fix_forest 2 / 3 + fix_forest2."""
import subprocess, shutil, pathlib, sys
D = pathlib.Path(__file__).parent; P = D / 'page'; P.mkdir(exist_ok=True)
SRC = D / 'index_orig.html'; FF = '/home/user/proposals/forest/fix_forest.py'; F2 = str(D / 'fix_forest2.py')
def run(*a): subprocess.run([sys.executable, *a], check=True, stdout=subprocess.DEVNULL)
shutil.copy(SRC, P / 'v0.html')
run(F2, '--src', str(SRC), '-o', str(P / 'v0f.html'))
for v in (1, 2, 3):
    tmp = D / f'_ff{v}.html'; run(FF, '--variant', str(v), '--src', str(SRC), '-o', str(tmp))
    if v == 1: shutil.copy(tmp, P / 'v1.html')
    run(F2, '--src', str(tmp), '-o', str(P / f'v{v}f.html')); tmp.unlink()
V = [('v0', '0 現在', '芝生にまばらな木'),
     ('v0f', '0 現在＋すき間とはみ出し直し', '森に囲まれた空き地も木に、道ぎわの木は歩道の手前まで'),
     ('v1', '森案1 雑木林', '里山の雑木林（コナラ・クヌギ）'),
     ('v1f', '森案1＋すき間とはみ出し直し', '里山の雑木林、森の中の空き地をなくし、道の側は縁石の内側まで'),
     ('v2f', '森案2 杉の植林＋直し', '吉野杉のような杉の人工林'),
     ('v3f', '森案3 鎮守の森＋直し', 'クスノキ・シイの社叢（鎮守の森）')]
js = ',\n'.join("['%s','%s','%s']" % v for v in V)
(P / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>深い森：すき間とはみ出し</title>
<meta name="claude:search" content="3Dのまちの「深い森」で、森の中の空き地と道へのはみ出しを直した案を、いまの姿と見比べるテストページ。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#3f7d3a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}}
nav{{display:flex;gap:8px;padding:10px;overflow-x:auto;flex:none}}
button{{flex:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}}
button small{{display:block;font-weight:500;font-size:13px;opacity:.75}}
button[aria-pressed=true]{{border-color:var(--ac)}}
button:focus-visible{{outline:3px solid var(--ac);outline-offset:2px}}
iframe{{flex:1;width:100%;border:0}}
</style></head><body>
<nav id="n"></nav>
<iframe id="f" title="深い森"></iframe>
<script>{{
const V=[{js}];
const n=document.getElementById('n'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s])=>`<button data-k="${{k}}">${{t}}<small>${{s}}</small></button>`).join('');
const cur=()=>{{const a=location.hash.slice(1);return V.some(v=>v[0]===a)?a:'v0'}};
const show=()=>{{const k=cur();f.src=k+'.html';for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k)}};
n.addEventListener('click',e=>{{const b=e.target.closest('button');if(b)location.hash=b.dataset.k}});
addEventListener('hashchange',show);show();
}}</script>
</body></html>
''')
print('built', P)
