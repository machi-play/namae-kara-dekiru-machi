#!/usr/bin/env python3
"""Build the test page evesun/page: v0 = main as it is, v1 = 案1 やわらかいオレンジ (fix_evesun.py --variant 1),
v2 = 案2 こいオレンジ (--variant 2), v3 = 案3 うすいオレンジ, v4 = 案4 ほんのりオレンジ; each with the auto-build snippet before </body>, plus index.html (cards and towns) from landing/pk's page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    o = pathlib.Path(T) / 'v.html'
    for k in range(5):
        if k:
            subprocess.run([sys.executable, H / 'fix_evesun.py', '--variant', str(k), '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "夕方の太陽の丸は、うすいクリーム色でほとんど白く見える。まわりの光もうすい黄色"],
     ["v1", "案1 やわらかいオレンジ", "太陽の丸がやわらかいオレンジ色になる。まん中が少し黄色く、まわりの光もうすいオレンジ。参考：夕方、低い空にうかぶ夕日"],
     ["v2", "案2 こいオレンジ", "太陽の丸がこいオレンジ色になる。まん中が少し黄色く、まわりの光は赤みのあるオレンジ。参考：海に沈む夕日"],
     ["v3", "案3 うすいオレンジ", "太陽の丸がうすいオレンジ色（あんず色）になる。まん中はあたたかいクリーム色、ふちは明るいあんず色。まわりの光はうすいももいろがかったオレンジ。参考：うす雲ごしに見える夕日"],
     ["v4", "案4 ほんのりオレンジ", "太陽の丸はクリーム色のまま、ふちだけがほんのりオレンジになる。まわりの光もほんのりあたたかい色。参考：日がかたむきはじめたころの太陽"]]
S = [["茜（夏の夕方）", "茜", "2000-08-01"], ["茜（冬の夕方）", "茜", "2000-01-01"], ["雪茜（雪の夕方）", "雪茜", "2000-01-01"], ["茜（秋の夕方）", "茜", "2000-10-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>夕方の太陽の色：比べる</title>'), ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
