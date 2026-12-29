#!/usr/bin/env python3
"""Build the test page conifersnow/page: v0 = the app unchanged, v1 = 案1, v2 = 案2, each with the auto-build snippet before </body>,
plus index.html with the cards (opens on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = H / 'page'
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_conifersnow.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "冬の針葉樹をタップすると、雪のかたまりが木の中から出てきて、下の枝をすりぬけて落ちることがある。"],
     ["v1", "案1 枝先からすべり落ちる", "いちばん下の枝の先に積もった雪が、外へすべって木の外に落ちる。落ちた所で白くふわっと散る。参考：杉やモミの下枝の先から雪がすべり落ちるところ"],
     ["v2", "案2 下の段に当たってもう一度はねる", "木の中ほどに積もった雪がすべり落ち、下の枝に当たって小さくはね、枝先から外へ落ちる。参考：杉の上の枝から落ちた雪が、下の枝に当たってからこぼれ落ちるところ"]]
S = [["杉山（冬・針葉樹が多い）", "杉山", "2000-01-15"], ["峰子（冬）", "峰子", "2000-01-20"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の針葉樹から落ちる雪：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok', D)
