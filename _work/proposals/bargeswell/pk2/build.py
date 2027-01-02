#!/usr/bin/env python3
"""Build the test page pk2/page: v0 = main + fix_bargeswell.py (calm water round the barges, proposed), v1 = the same + fix_boatgap.py
(boats too close to the beach slid a little out to sea); each with the auto-build snippet before </body>, plus index.html with the cards
(S: 火港 and 炎浜 at night)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    subprocess.run([sys.executable, L / 'fix_bargeswell.py', '--src', MAIN, '-o', T / 'b.html'], check=True, capture_output=True)
    subprocess.run([sys.executable, L / 'fix_boatgap.py', '--src', T / 'b.html', '-o', T / 'g.html'], check=True, capture_output=True)
    for k, f in enumerate(['b.html', 'g.html']):
        t = (T / f).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 いま", "岸に近い船がある"],
     ["v1", "案1 少し沖へ", "浜に近すぎる船だけ、少し沖へ寄せる。花火も一緒に動く"]]
S = [["火港（7月・夜）", "火港", "2000-07-10"], ["炎浜（8月・夜）", "炎浜", "2000-08-10"]]
idx = (L / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>花火の台船とうねり：比べる</title>', '<title>花火の船と浜のあいだ：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
