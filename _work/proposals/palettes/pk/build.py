#!/usr/bin/env python3
"""Test page for 街並みの色 (packet 23): v0 = main, v1/v2 = fix_palettes.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H.parent / 'fix_palettes.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "壁はほとんど白に近いうすい色で、屋根も白っぽい。窓わくやドアのまわりはどの町も白"],
     ["v1", "案1 深い色", "町ごとの色で壁をはっきり色づけ、屋根は濃いまま。れんが通りはれんが模様、港の白壁は濃い色の窓わく、黒壁は木の色の窓わく。参考：色で町の名前が分かる絵本の街並み"],
     ["v2", "案2 実在の街並み", "壁と屋根の組み合わせを本物の街並みからとり、れんが・下見板・板壁などの壁の模様もつける。参考：横浜赤レンガ倉庫、函館元町・神戸北野の洋館、長浜黒壁・倉敷"]]
S = [["匠", "匠", "2000-05-01"], ["真", "真", "2000-05-01"], ["黒", "黒", "2000-05-01"], ["美", "美", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>街並みの色：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
