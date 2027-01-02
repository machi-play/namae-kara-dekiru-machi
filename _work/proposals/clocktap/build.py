#!/usr/bin/env python3
"""Build the test page clocktap/page: v0 = main as it is, v1 = main + fix_clocktap.py --variant 1; each with the auto-build snippet before </body>,
plus index.html with the cards (starts on 0 現在 in 悠浜, a town with the clock tower)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(2):
        if k:
            subprocess.run([sys.executable, H / 'fix_clocktap.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html' if k else pathlib.Path(MAIN)).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "タップすると針が一周して、元の時刻にもどる"],
     ["v1", "案1 鳩が出てくる", "タップすると文字盤の上の小さな扉が開いて、鳩が出てきておじぎをし、もどって扉が閉まる。針は動かさない。参考：鳩時計、からくり時計"]]
S = [["悠浜（時計台）", "悠太", "2000-10-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>時計台をタップしたとき：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
