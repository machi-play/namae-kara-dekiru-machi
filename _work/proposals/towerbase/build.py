#!/usr/bin/env python3
"""Test page for the observation tower's base (towerbase): v0 = main, v1/v2 = fix_towerbase.py --variant 1/2 on main; autogo before </body>; index from landing/pk/page.
Also writes work/s{v}d{d}.html: towerbase v on top of fix_towerdoor2.py --variant d (for the stacking check; not on the page)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_towerbase.py'
DOOR = H.parent / 'towerdoor' / 'fix_towerdoor2.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
def run(fix, v, src, out):
    subprocess.run([sys.executable, str(fix), '--variant', str(v), '--src', str(src), '-o', str(out)], check=True, capture_output=True)
for k in range(3):
    if k:
        run(FIX, k, MAIN, H / 'tmp.html'); t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
W = H / 'work'; W.mkdir(exist_ok=True)
for v in (1, 2):
    for d in (1, 2):
        run(DOOR, d, MAIN, W / 'tmp.html'); run(FIX, v, W / 'tmp.html', W / f's{v}d{d}.html'); (W / 'tmp.html').unlink()
C = [["v0", "0 現在", "展望タワーの土台は、人より少し高いだけの灰色の箱。ドアのすぐ上に赤い看板"],
     ["v1", "案1 天井の高い1階建て", "土台を高くして、天井の高いホールにする。ドアの上に小さなひさし、その上にかべをあけて看板。タワーは土台といっしょに上がる。参考：通天閣の足もと"],
     ["v2", "案2 3階建てのビル", "土台を3階建てのビルにする。1階はドアとひさしと看板、2階と3階は横長の窓がぐるりと並び、夜は窓に明かり。タワーは土台といっしょに上がる。参考：東京タワーの下のビル、京都タワーの下のビル"]]
S = [["高町（5月）", "高町", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>展望タワーの土台：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
