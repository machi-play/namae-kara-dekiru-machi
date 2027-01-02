#!/usr/bin/env python3
"""Build the test page zoolevel/page: v0 = main as it is, v1 = main + fix_zoolevel.py; each with the auto-build snippet before </body>,
plus index.html with the cards (the comparison page of landing/pk, its cards and towns replaced)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(2):
        src = MAIN
        if k:
            subprocess.run([sys.executable, H / 'fix_zoolevel.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            src = T / 'v.html'
        t = pathlib.Path(src).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "動物園が、まわりの地面より一段高いところに立っている"],
     ["v1", "案1 地面と同じ高さ", "動物園を、まわりの地面や歩道と同じ高さに置く。入口の門から段差なしで入れる。参考：まちなかの動物園の入口広場"]]
S = [["虎台（動物園）", "虎市", "2000-05-01"], ["虎が丘（動物園）", "虎", "2000-01-01"], ["虎の里（動物園）", "虎", "2000-02-01"], ["虎港（動物園）", "虎", "2000-03-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>動物園の高さ：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
