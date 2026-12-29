#!/usr/bin/env python3
"""Test page cobble/page: v0 = main, v1/v2 = main + fix_cobble.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(3):
        if k:
            subprocess.run([sys.executable, H / 'fix_cobble.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body>')
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "家の色は石畳の町らしいが、道はふつうのアスファルトで、白い線が引いてある。歩道はうすい灰色のコンクリート"],
     ["v1", "案1 すべて石畳", "町の道をみな、大きな四角い石をしきつめた道にする。石は道を横切る向きに一列ずつ半分ずらしてならべ、明るい灰色から少しこい灰色まで一つずつ色がちがい、目地は細くこい色。道のはしには少しこい石を一列。中央の線や止まれの線はなく、横断歩道は白っぽい石をうめこんだ形。歩道は石の板。冬は雪の下に石がうっすら見える。参考：大きな石を敷きつめた城下町の通り（名古屋城の近くの石畳の道）"],
     ["v2", "案2 大通りは舗装、路地は石畳", "町のまん中を通る大通りはアスファルトのまま。横の道や裏の路地、広場の前は大きな石をしきつめた道にして、アスファルトとのさかいには石のふちどりをつける。歩道はどこも石の板。家のカードは「石畳の路地に、古い家々がならんでいます。」になる。参考：大きな石を敷きつめた城下町の通りと、日本の古い町の石畳の小路"]]
S = [["石町（春の昼）", "石", "2000-05-01"], ["岩の里（夏の夜）", "岩三", "2000-08-01"], ["石町（冬）", "石", "2000-01-15"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>石畳の道：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
