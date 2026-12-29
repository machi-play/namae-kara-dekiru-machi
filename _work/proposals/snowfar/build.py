#!/usr/bin/env python3
"""Build the test page snowfar/page: v0 = main as it is, v1 = fix_snowfar.py --variant 1 (案A), v2 = --variant 2 (案B);
each with the auto-build snippet before </body>, plus index.html with the cards (starts on v0)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    o = pathlib.Path(T) / 'v.html'
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_snowfar.py', '--variant', str(k), '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "近くでは雪が降って見えるが、引いて遠くから見ると、雪のつぶが小さくなりすぎて、ほとんど見えない。空の青のところには雪がない"],
     ["v1", "案A 遠くでも雪が見える", "雪のつぶは遠くでも小さな白い点として残り、島のまわりの空にも雪が降る。遠くの雪ほど細かく、うすく見える。近くで見たときは今とほぼ同じ。空の色はそのまま。参考：遠くから見た雪の降る町"],
     ["v2", "案B 遠くは雪でかすむ", "案Aに加えて、島の向こう側が降る雪で白くうっすらかすむ。空の色はそのまま。参考：雪の降る日に遠くの山や町が白くかすんで見える様子"]]
S = [["雪町（昼・山あい）", "雪町", "2000-02-01"], ["雪夜（夜・川沿い）", "雪夜", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>遠くから見た降る雪：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
