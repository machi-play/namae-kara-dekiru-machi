#!/usr/bin/env python3
"""Build the test page pk2/page: v0 = the app as it is (main), v1/v2 = main + fix_hedgesnow2.py --variant 1/2,
each with the auto-build snippet before </body>, plus index.html with the cards (starts on 府野, January: the city hall's clipped hedges)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, L / 'fix_hedgesnow2.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "現在", "生垣や植えこみの上半分に、青みがかった灰色の雪が箱のふたのように厚くのり、下のふちがまっすぐで、横に棚のように張り出している"],
     ["v1", "上にふんわり", "雪は上の面にだけ、まん中が厚い丸いふとんのようにのる。ふちは丸く少し垂れ、横はほぼ緑のまま、上のほうに少しだけ雪がつく。町の雪と同じ白。参考：雪が積もった刈りこみの植えこみ、ツツジの玉散らし"],
     ["v2", "雪の多い日", "上にふんわりと同じのり方で、上の雪が少し厚く、横にも雪のかたまりが多めにつく。下のふちはでこぼこにとぎれる。参考：大雪のあとの生垣と刈りこみの植えこみ"]]
S = [["府野（市役所の植えこみ）", "府", "2000-01-10"], ["冬浜（公園の生垣）", "冬樹", "1985-12-03"], ["雪菜が丘（ハート広場の丸い植えこみ）", "雪菜", "1990-01-15"]]
idx = (L.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の生垣の雪：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[1][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
