#!/usr/bin/env python3
"""Test page for the shop's light by day: v0 = main + fix_shopside.py 2 (the page 「お店の明かり」 案2, what the user was looking at),
v1/v2 = that + fix_shopday.py --variant 1/2; autogo before </body>; index from landing/pk/page. towns.json: noon towns first, then the shopside page's towns (dusk, by their names)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SIDE = H.parent / 'fix_shopside.py'
FIX = H.parent / 'fix_shopday.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
base = D / 'base.tmp.html'
subprocess.run([sys.executable, SIDE, '--variant', '2', '--src', MAIN, '-o', base], check=True, capture_output=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', base, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = base.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
base.unlink()
C = [["v0", "0 現在", "昼は、お店の中がうす暗く、ガラスごしに青っぽくくもって見える。明かりが消えているように見える"],
     ["v1", "案1 昼もあかりをつける", "昼もお店の明かりがついている。ガラスごしに、中が明るく見える。外が明るいので、夕方ほど目立たない。夕方と夜は今までどおり。参考：昼間も明かりをつけている町のパン屋や本屋"],
     ["v2", "案2 案1＋ガラスの映りこみをへらす", "案1に加えて、昼のガラスの色と映りこみをうすくして、中がもっとよく見えるようにする。参考：昼に通りから見た、明るいお店のショーウィンドウ"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>昼のお店の明かり：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
