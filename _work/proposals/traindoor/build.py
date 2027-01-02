#!/usr/bin/env python3
"""Build the test page traindoor/page: v0 = main as it is, v1..v3 = main + fix_traindoor.py --variant N; each with the auto-build snippet before </body>,
plus index.html with the cards (towns with a station)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_traindoor.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "電車は駅に止まっても、ドアは閉まったまま。少しのあいだ止まって、また走りだす"],
     ["v1", "案1 片開きドア", "駅に止まって、ひと息おいてから、ホームの側のドアが一枚ずつ車体の中へすっと引きこまれて開く。止まっている時間を少しのばし、走りだす少し前にドアが閉まる。開いたドアの奥はデッキで、夕方と夜は明るい。参考：国鉄165系電車の片開きドア"],
     ["v2", "案2 赤いランプ", "案1に加えて、車体の横の高いところに赤いランプがあり、ドアが開いているあいだだけ光る。参考：国鉄の電車の車側灯（しゃそくとう）"],
     ["v3", "案3 両開きドア", "案2のドアを、まん中から左右に分かれて開く両開きにする。参考：JR東日本E235系（山手線）の両開きドア"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>電車のドアが開く：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
