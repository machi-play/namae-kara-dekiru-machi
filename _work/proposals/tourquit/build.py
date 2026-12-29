#!/usr/bin/env python3
"""Build the test page tourquit/page: v0 = main as it is, v1 = main + fix_tourquit.py; each with the auto-build snippet before </body>,
plus index.html with the cards (built like landing/pk5/build.py, from landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

def put(k, t):
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(f'v{k}', len(t))

put(0, pathlib.Path(MAIN).read_text(encoding='utf8'))
with tempfile.TemporaryDirectory() as T:
    o = pathlib.Path(T) / 'v.html'
    subprocess.run([sys.executable, H / 'fix_tourquit.py', '--src', MAIN, '-o', o], check=True, capture_output=True)
    put(1, o.read_text(encoding='utf8'))

C = [["v0", "0 現在", "町ができたあと、画面にさわっていても案内が始まる"],
     ["v1", "案1 さわったら案内しない", "町を作り始めてから一度でも画面にさわったら、案内は始めない。案内のとちゅうでさわったら、そこで止まる（今と同じ）。"]]
S = [["駅子", "駅子", "2000-05-01"], ["三真", "三真", "2000-12-01"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>さわったら案内しない：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
