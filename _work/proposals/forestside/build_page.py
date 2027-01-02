#!/usr/bin/env python3
"""Build the private test page in page/: index.html (cards v0 v1 v2, towns by hash: #v1-mori …) + one copy of the app per card, each opening the town named by its hash.
v0 main, v1 / v2 main + fix_forest2 + fix_forestside variant 1 / 2;
v1c / v2c the same on the 杉の植林 woods the user looked at (fix_forest 2 + fix_forest2 + fix_forestside 1 / 2)."""
import subprocess, pathlib, sys
D = pathlib.Path(__file__).parent; P = D / 'page'; P.mkdir(exist_ok=True)
SRC = D / 'index_orig.html'; FF = '/home/user/proposals/forest/fix_forest.py'; F2 = '/home/user/proposals/forest2/fix_forest2.py'; FS = str(D / 'fix_forestside.py')
TOWNS = [('mori', '森', 5, '山のある町'), ('hayashi', '林', 5, '川の流れる町'), ('morimi', '森海', 5, '海辺の町'), ('itsuki', '樹', 5, '丘の上の町')]
INJ = ("<script>/* [test page] builds the town named by the hash (#mori …), as if typed into the form */{const PL={%s};\n"
       "const run=()=>{const p=PL[location.hash.slice(1)]||PL.mori,$=id=>document.getElementById(id);$('octa')?.click();$('n1').value=p[0];$('b1').value='2000-'+String(p[1]).padStart(2,'0')+'-01';$('b1m').value=String(p[1]);$('go').click()};\n"
       "addEventListener('load',()=>setTimeout(run,300));addEventListener('hashchange',run)}</script></body>"
       % ','.join("%s:['%s',%d]" % (k, n, m) for k, n, m, _ in TOWNS))
def run(*a): subprocess.run([sys.executable, *a], check=True, stdout=subprocess.DEVNULL)
def put(name, html):
    assert html.count('</body>') == 1
    (P / name).write_text(html.replace('</body>', INJ), encoding='utf8')
put('v0.html', SRC.read_text(encoding='utf8'))
cf = D / '_cf.html'; run(FF, '--variant', '2', '--src', str(SRC), '-o', str(cf))
for base, suf in ((SRC, ''), (cf, 'c')):
    tmp = D / '_ff2.html'; run(F2, '--src', str(base), '-o', str(tmp))
    for v in (1, 2):
        o = D / f'_v{v}.html'; run(FS, '--variant', str(v), '--src', str(tmp), '-o', str(o)); put(f'v{v}{suf}.html', o.read_text(encoding='utf8')); o.unlink()
    tmp.unlink()
cf.unlink()
V = [('v0', '0 現在', '森の木が、町のあちこち（四すみにも）に散らばっている', '参考なし（いまのアプリ）'),
     ('v1', '案1 片側の森', '島の一つの方面だけが森。海や山のない側の、外側三分の一ほど。森と町のさかいは、まっすぐでなく出入りがある。ほかは、ふつうの町と同じ木の数', '参考：里山の町のうしろに広がる森（裏山・屋敷林）'),
     ('v2', '案2 片側の森＋町に近いところは林', '案1と同じ森で、町に面したふちだけ木をまばらにして、森から町へだんだん木が少なくなる', '参考：武蔵野の雑木林のはずれ（森から家や畑のほうへ木がまばらになっていく）'),
     ('v1c', '案1 片側の森（杉林で見る）', '案1を、前にお見せした杉の植林の森で見たところ', '参考：吉野や天竜の杉の人工林'),
     ('v2c', '案2 片側の森＋林（杉林で見る）', '案2を、杉の植林の森で見たところ。町に面したふちは、ふつうの木がまばらに立つ', '参考：杉林のふちの、明るい雑木の林')]
js = ',\n '.join("['%s','%s','%s','%s']" % v for v in V)
pl = ','.join("['%s','%s','%s']" % (k, n, s) for k, n, _, s in TOWNS)
(P / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>深い森を片側に：比べる</title>
<meta name="claude:search" content="3Dのまちの「深い森」を、町のあちこちに散らばる今の姿と、島の一つの方面だけを森にする2案（片側の森・町に近いところは林）で見比べるテストページ">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--card:light-dark(#fff,#2a2723);--ac:#3f7d3a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}}
nav{{display:flex;gap:8px;padding:10px 10px 0;overflow-x:auto;flex:none}}
#p{{padding-bottom:10px}}
button{{flex:1 0 220px;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}}
#p button{{flex:0 0 auto}}
button small{{display:block;font-weight:500;font-size:13px;opacity:.8}}
button i{{display:block;font-style:normal;font-weight:500;font-size:12px;opacity:.65;margin-top:2px}}
button[aria-pressed=true]{{border-color:var(--ac)}}
button:focus-visible{{outline:3px solid var(--ac);outline-offset:2px}}
iframe{{flex:1;width:100%;border:0}}
</style></head><body>
<nav id="n" aria-label="案"></nav>
<nav id="p" aria-label="町"></nav>
<iframe id="f" title="深い森"></iframe>
<script>{{
const V=[{js}];
const P=[{pl}];
const n=document.getElementById('n'),p=document.getElementById('p'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s,r])=>`<button data-k="${{k}}">${{t}}<small>${{s}}</small><i>${{r}}</i></button>`).join('');
p.innerHTML=P.map(([k,t,s])=>`<button data-p="${{k}}">${{t}}<small>${{s}}</small></button>`).join('');
const parse=()=>{{const [a,b]=location.hash.slice(1).split('-');return [V.some(v=>v[0]===a)?a:'v1',P.some(q=>q[0]===b)?b:'mori']}};
const show=()=>{{const [k,q]=parse();f.src=k+'.html#'+q;for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k);for(const b of p.children)b.setAttribute('aria-pressed',b.dataset.p===q)}};
n.addEventListener('click',e=>{{const b=e.target.closest('button');if(b)location.hash=b.dataset.k+'-'+parse()[1]}});
p.addEventListener('click',e=>{{const b=e.target.closest('button');if(b)location.hash=parse()[0]+'-'+b.dataset.p}});
addEventListener('hashchange',show);show();
}}</script>
</body></html>
''', encoding='utf8')
print('built', P)
