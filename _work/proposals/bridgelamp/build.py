#!/usr/bin/env python3
"""Build the test page bridgelamp/page: v0 = the app as it is (main), v1/v2 = main + fix_bridgelamp.py --variant 1/2, each with the auto-build snippet
before </body>, plus index.html with the cards (starts on 冬川 in January: a river town whose bridge has the newel lamps, in snow)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_bridgelamp.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "現在", "橋のはしの柱の上の明かり。細い黒い棒の上に白っぽい箱と小さな屋根。冬は屋根も雪で白くなり、白いかたまりが棒にのっているように見える"],
     ["v1", "和風の灯具", "四角い黒い柱の上に、黒いわくでかこんだ四角い灯り。ガラスはあたたかい黄色で、まん中にも横のわく。ひさしの広い低い屋根と、てっぺんに小さな玉。冬は屋根の上のほうにだけ雪がうすくのり、黒いひさしとわくは見えたまま。参考：昔の石の橋の親柱にのる、四角い行灯の形の灯り"],
     ["v2", "洋風の灯具", "丸い黒みどりの柱に、台と飾りの輪。上に向かって広がるガラスを、ななめの黒いわくがかこむ。とがった屋根の上に玉ととがった飾り。冬の雪ののり方は和風の灯具と同じ。参考：ヨーロッパの古い石の橋の灯りや、横浜・神戸のガス灯の形の街灯"]]
S = [["冬川野（冬の昼）", "冬川", "1990-01-10"], ["川野（夏の昼）", "川", "1990-07-10"], ["夜川町（冬の夜）", "夜川", "1990-01-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>橋の上の明かり：比べる</title>'), ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
