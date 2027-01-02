#!/usr/bin/env python3
"""Build the test page bellmat/page: v0 = main as it is, v1..v4 = main + fix_bellmat.py --variant N; each with the auto-build snippet before </body>,
plus index.html with the cards (the index frame of landing/pk/page). Reads the main app, never writes it."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
N = 4


def put(k, t):
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(f'v{k}', len(t))


put(0, pathlib.Path(MAIN).read_text(encoding='utf8'))
with tempfile.TemporaryDirectory() as T:
    for k in range(1, N + 1):
        o = pathlib.Path(T) / 'v.html'
        subprocess.run([sys.executable, H / 'fix_bellmat.py', '--variant', str(k), '--src', MAIN, '-o', o], check=True, capture_output=True)
        put(k, o.read_text(encoding='utf8'))

C = [["v0", "0 現在", "いまの鐘。つやのある濃い緑で、光が白く強く映りこむ"],
     ["v1", "案1 つや消し", "形も色あいもそのままに、まわりの建物と同じつや消しにする。白い光の映りこみがなくなる。参考：雨ざらしの寺の梵鐘（光らず、しっとりした青銅色）"],
     ["v2", "案2 古い青銅", "こげ茶の青銅に、下のほうと肩のまわりへ、うすい緑青がしみ出たように広がる。つや消し。参考：東大寺の梵鐘（黒ずんだ青銅に緑青が浮く）"],
     ["v3", "案3 梵鐘のもよう", "案1の色で、本物の梵鐘のつくりを小さく浮き出させる。上の帯・中の帯・下の帯、たての帯、上のほうに並ぶ乳（いぼ）、撞木が当たる丸い撞座。参考：平等院の梵鐘、知恩院の大鐘のつくり"],
     ["v4", "案4 角ばった鐘", "まわりの木や屋根と同じ、面で色の変わる角ばったつくりにして、色は落ち着いたこげ茶の青銅にする。参考：知恩院の大鐘（こげ茶の重い青銅）"]]
S = [["悟（お寺・春）", "悟", "2000-04-01"], ["悟（お寺・冬）", "悟", "2000-01-01"], ["慧（お寺・秋）", "慧", "2000-10-01"], ["禅（お寺・夏）", "禅", "2000-07-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>お寺の鐘の質感：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
