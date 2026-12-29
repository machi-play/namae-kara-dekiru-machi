#!/usr/bin/env python3
"""Test page for the 児童公園 (park/page): v0 = main, v1 = fix_lotscale.py --variant 1 (案1 実物大; main itself once that is merged), v2/v3 = that + fix_park.py --variant 1/2;
each with the auto-build snippet before </body>; index.html with plain cards (from landing/pk/page, as landing/pk5/build.py)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    # main has had 案1 実物大 merged since 2026-12-23: fix_lotscale.py's anchors are gone, and main itself is the base
    r = subprocess.run([sys.executable, L / 'fix_lotscale.py', '--variant', '1', '--src', MAIN, '-o', T / 'ls1.html'], capture_output=True)
    if r.returncode:
        (T / 'ls1.html').write_text(pathlib.Path(MAIN).read_text(encoding='utf8'), encoding='utf8'); print('main already has lotscale v1')
    for k in range(4):
        if k == 0:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        elif k == 1:
            t = (T / 'ls1.html').read_text(encoding='utf8')
        else:
            subprocess.run([sys.executable, H / 'fix_park.py', '--variant', str(k - 1), '--src', T / 'ls1.html', '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "いまの町そのまま"],
     ["v1", "案1 実物大（いま）", "遊具を実物の大きさにしたもの（いまの町）。すべり台のすべる所が長く、台に手すりがなく、ベンチがすべり台の出口の前にある"],
     ["v2", "公園案1 ブランコの前にベンチ", "砂場をなくす。すべり台は台のまわりに手すり、はしごに手すり、すべる所を短く（平らな出だし、坂、平らな出口）。出口の前はあけておく。すべり台の台とすべる所はすき間なくつなぎ、手すりや柵の横棒は柱の中で終わるようにする。ブランコのまわりに低い柵をつけ、ベンチは入口の近く（入口の敷石のとなり）に置いてブランコの方を向く。参考：近所の児童公園のすべり台とブランコ（遊具の安全領域）"],
     ["v3", "公園案2 まん中にベンチ", "公園案1と同じ遊具で、ベンチを入口寄りのまん中に置き、ブランコとすべり台の両方が見えるようにする。参考：入口から全体を見わたせる小さな街区公園"]]
S = [["都子", "都子", "2000-05-01"], ["港（7月）", "港", "2000-07-10"], ["健健（7月）", "健健", "2000-07-10"], ["陽翔", "陽翔", "2000-05-01"], ["鯨（冬）", "鯨", "2000-01-01"]]
idx = (L.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>児童公園のすべり台とブランコ：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[2][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
