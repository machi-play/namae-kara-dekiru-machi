#!/usr/bin/env python3
"""Build the test page heartflick/page: v0 = main as it is, v1 = main + fix_heartflick.py; each with the auto-build snippet before </body>,
plus index.html with the cards (S = towns with the heart garden)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    subprocess.run([sys.executable, H / 'fix_heartflick.py', '--src', MAIN, '-o', T / 'v1.html'], check=True, capture_output=True)
    for k, f in enumerate([pathlib.Path(MAIN), T / 'v1.html']):
        t = f.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "ハートの広場の丸い植え込みで、となりの植え込みと接するところの花がつぶれて、葉と重なってちらつく"],
     ["v1", "案1 ちらつきなし", "植え込みの列を花壇の長さにぴったり合わせ、となりと接する端には花をつけない。花の数と色はそのまま"]]
S = [["愛（ハートの広場）", "愛", "2000-05-01"], ["心（ハートの広場）", "心", "2000-08-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>ハートの広場の花のちらつき：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
