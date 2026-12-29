#!/usr/bin/env python3
"""Test page for towerbottom: v0 = main, v1 = fix_towerbottom.py on main; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
subprocess.run([sys.executable, str(H / 'fix_towerbottom.py'), '--src', MAIN, '-o', str(H / 'tmp.html')], check=True, capture_output=True)
for k, t in enumerate([pathlib.Path(MAIN).read_text(encoding='utf8'), (H / 'tmp.html').read_text(encoding='utf8')]):
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
(H / 'tmp.html').unlink()
C = [["v0", "0 現在", "ガラスのビルの1階は、灰色の石の台と、すじのない大きなガラス1まい"],
     ["v1", "直し 1階も上とおなじ", "石の台と大きなガラスをなくして、上の階とおなじ白い柱と青いガラスを地面までのばす。1階の上にも横の線を1本。参考：東京・丸の内のガラスのオフィスビル（1階まで同じガラスのかべ）"]]
S = [["竣港（5月・昼）", "竣港", "2000-05-01"], ["竣港（冬・雪）", "竣港", "2000-01-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>新しいビルの1階：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
