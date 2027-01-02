#!/usr/bin/env python3
"""Build the private test page in page/: index.html (a row for the woods' look, a row for the reveal, a row of towns; hash #s1-v0-hayashi …) + one copy of the app
per look and reveal, each building the town named by its hash through the app's own form, so its reveal 「ぽよん」 plays (a town button again builds it again).
s1 / s2 / s3: main + fix_forest --variant 1 / 2 / 3 (雑木林・杉の植林・鎮守の森) + fix_forest2 + fix_forestside --variant 2 (片側の森＋林, decided);
v0 that as it is, v1 … v3 + fix_forestspot --variant 1 … 3."""
import subprocess, pathlib, sys
D = pathlib.Path(__file__).parent; P = D / 'page'; P.mkdir(exist_ok=True)
SRC = D / 'index_orig.html'; FF = '/home/user/proposals/forest/fix_forest.py'; F2 = '/home/user/proposals/forest2/fix_forest2.py'
FS = '/home/user/proposals/forestside/fix_forestside.py'; FP = str(D / 'fix_forestspot.py')
TOWNS = [('hayashi', '林', 5, '川の流れる町'), ('mori', '森', 5, '山のある町'), ('morimi', '森海', 5, '海辺の町'), ('itsuki', '樹', 5, '丘の上の町')]
INJ = ("<script>/* [test page] builds the town named by the hash (#mori …), as if typed into the form */{const PL={%s};\n"
       "const run=()=>{const p=PL[location.hash.slice(1)]||PL.hayashi,$=id=>document.getElementById(id);$('octa')?.click();$('n1').value=p[0];$('b1').value='2000-'+String(p[1]).padStart(2,'0')+'-01';$('b1m').value=String(p[1]);$('go').click()};\n"
       "addEventListener('load',()=>setTimeout(run,300));addEventListener('hashchange',run)}</script></body>"
       % ','.join("%s:['%s',%d]" % (k, n, m) for k, n, m, _ in TOWNS))
def run(*a): subprocess.run([sys.executable, *a], check=True, stdout=subprocess.DEVNULL)
def put(name, html):
    assert html.count('</body>') == 1
    (P / name).write_text(html.replace('</body>', INJ), encoding='utf8')
for s in (1, 2, 3):
    a, b, c = D / '_a.html', D / '_b.html', D / '_c.html'
    run(FF, '--variant', str(s), '--src', str(SRC), '-o', str(a)); run(F2, '--src', str(a), '-o', str(b)); run(FS, '--variant', '2', '--src', str(b), '-o', str(c))
    put(f's{s}v0.html', c.read_text(encoding='utf8'))
    for v in (1, 2, 3):
        run(FP, '--variant', str(v), '--src', str(c), '-o', str(a)); put(f's{s}v{v}.html', a.read_text(encoding='utf8'))
    for f in (a, b, c): f.unlink()
S = [('s1', '雑木林', '高さのちがうコナラやクヌギがまじり、下にササや低い木。足もとは落ち葉', '参考：里山の雑木林'),
     ('s2', '杉の植林', 'まっすぐな杉が列にならぶ。足もとは茶色い杉の落ち葉', '参考：吉野や天竜の杉の人工林'),
     ('s3', '鎮守の森', 'クスノキやシイの大きな木の下に、低い木。足もとは苔', '参考：神社をかこむ鎮守の森')]
V = [('v0', '0 現在', '町が建ちおわってから森の木が生える。それまで森の場所は、木のない地面のまま', '参考なし（いまのアプリ）'),
     ('v1', '案1 森が先に', '家がおりてくるあいだに、森が先に生えそろう', '参考：しかけ絵本（ひらくと、うしろの森が先に立ち上がり、手前の家があとから起きる）'),
     ('v2', '案2 町といっしょに', '近くの家がおりてくるのと同じころに、森の木も生える。森も町といっしょにうまっていく', '参考：ジオラマづくり（建物を置いたら、そのまわりにすぐ木を植えていく）'),
     ('v3', '案3 苗木から', 'はじめから小さな苗木がならんでいて、町ができるのといっしょに大きく育つ。下の低い木ははじめからある', '参考：明治神宮の森（人が植えた苗木が、長い年月で深い森になった）')]
row = lambda L: ',\n '.join("['%s','%s','%s','%s']" % e for e in L)
pl = ','.join("['%s','%s','%s']" % (k, n, s) for k, n, _, s in TOWNS)
(P / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>森の立ち上がり：比べる</title>
<meta name="claude:search" content="3Dのまちの「深い森」が、町のできあがる動きの中でいつ生えるか（いまは町が建ちおわるまで森の場所が空き地に見える）を、森が先に・町といっしょに・苗木からの3案と、雑木林・杉の植林・鎮守の森の3つの森で見比べるテストページ">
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
<nav id="s" aria-label="森のすがた"></nav>
<nav id="n" aria-label="案"></nav>
<nav id="p" aria-label="町"></nav>
<iframe id="f" title="深い森"></iframe>
<script>{{
const S=[{row(S)}];
const V=[{row(V)}];
const P=[{pl}];
const $=id=>document.getElementById(id),s=$('s'),n=$('n'),p=$('p'),f=$('f');
const card=(k,[c,t,a,r])=>`<button data-${{k}}="${{c}}">${{t}}<small>${{a}}</small><i>${{r}}</i></button>`;
s.innerHTML=S.map(e=>card('s',e)).join('');n.innerHTML=V.map(e=>card('k',e)).join('');
p.innerHTML=P.map(([k,t,a])=>`<button data-p="${{k}}">${{t}}<small>${{a}}</small></button>`).join('');
const parse=()=>{{const [a,b,c]=location.hash.slice(1).split('-');return [S.some(e=>e[0]===a)?a:'s1',V.some(e=>e[0]===b)?b:'v0',P.some(e=>e[0]===c)?c:'hayashi']}};
const go=(a,b,c)=>{{const h=a+'-'+b+'-'+c;if(location.hash.slice(1)===h){{/* the same again: build it again, to watch it come up once more */const u=f.src;f.src='about:blank';requestAnimationFrame(()=>{{f.src=u}})}}else location.hash=h}};
const show=()=>{{const [a,b,c]=parse();f.src=a+b+'.html#'+c;for(const e of s.children)e.setAttribute('aria-pressed',e.dataset.s===a);for(const e of n.children)e.setAttribute('aria-pressed',e.dataset.k===b);for(const e of p.children)e.setAttribute('aria-pressed',e.dataset.p===c)}};
s.addEventListener('click',e=>{{const x=e.target.closest('button');if(x){{const [,b,c]=parse();go(x.dataset.s,b,c)}}}});
n.addEventListener('click',e=>{{const x=e.target.closest('button');if(x){{const [a,,c]=parse();go(a,x.dataset.k,c)}}}});
p.addEventListener('click',e=>{{const x=e.target.closest('button');if(x){{const [a,b]=parse();go(a,b,x.dataset.p)}}}});
addEventListener('hashchange',show);show();
}}</script>
</body></html>
''', encoding='utf8')
print('built', P)
