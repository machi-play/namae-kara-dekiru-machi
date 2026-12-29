#!/usr/bin/env python3
"""Build the test page parkjoin/page: v0 = main as it is, v1 = main + fix_parkjoin.py; each with the auto-build snippet
before </body>, plus index.html with the cards (from the landing/pk page template). usage: build.py 'name|birth|label' ..."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    v1 = pathlib.Path(T) / 'v1.html'
    subprocess.run([sys.executable, H / 'fix_parkjoin.py', '--src', MAIN, '-o', v1], check=True, capture_output=True)
    for k, src in enumerate([pathlib.Path(MAIN), v1]):
        t = src.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "駐車場の黒いところが、歩道の手前で止まっている。あいだに芝生があって、車が入れない"],
     ["v1", "案1 歩道までつなぐ", "黒いところを歩道までのばす。入り口の歩道の段を下げて、車が道から入れるようにする。看板は入り口の角に立てる。参考：町なかの月極駐車場の入り口"]]
S = [[l, n, b] for n, b, l in (a.split('|') for a in sys.argv[1:])]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>月極駐車場を歩道につなぐ：比べる</title>'),
             ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    if idx.count(o) != 1:
        sys.exit('template anchor x%d: %s' % (idx.count(o), o))
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('built', D)
