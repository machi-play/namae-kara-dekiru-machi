#!/usr/bin/env python3
"""Build the test page backnet/page: v0 = main as it is (merge48: lotscale v1 already in), v1..v3 = main + fix_backnet.py --variant 1..3; each with the auto-build snippet before </body>,
plus index.html with the cards (the page layout of landing/pk5)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    base, o = pathlib.Path(MAIN), pathlib.Path(T) / 'v.html'
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_backnet.py', '--variant', str(k), '--src', base, '-o', o], check=True, capture_output=True)
        t = (o if k else base).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "バックネットが1つの角だけで、ほかはコートの線。何の運動場かわかりにくい"],
     ["v1", "野球のグラウンド", "すみのバックネットの前にホームベース。そこから白いファウルラインが2本のび、内野は土の色がこいおうぎ形で、ベースとピッチャーのマウンドがある。参考：町の少年野球のグラウンド（河川敷の野球場）"],
     ["v2", "校庭のような広場", "バックネットはなくす。白いだ円の走るトラックの線と、両はしにネットのついたサッカーの小さなゴール。参考：小学校の校庭"],
     ["v3", "テニスコート", "バックネットはなくす。テニスコートの線、まん中にネット、まわりは緑の高いフェンスでかこむ。参考：市営テニスコート"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk5' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>踊り場の先の終わり方：比べる</title>', '<title>運動場のかたち：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
