#!/usr/bin/env python3
"""Test page for 街並みの色 (palettes2): v0 = main, vA/vB/vC = fix_palettes2.py --variant A/B/C; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in ('0', 'A', 'B', 'C'):
    if k == '0':
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    else:
        tmp = D / 'tmp.html'
        subprocess.run([sys.executable, H / 'fix_palettes2.py', '--variant', k, '--src', MAIN, '-o', tmp], check=True, capture_output=True)
        t = tmp.read_text(encoding='utf8'); tmp.unlink()
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "現在", "今のアプリの色。壁は白に近いうすい色、屋根はあざやかな赤・青など。れんがの町にれんがはなく、黒壁の町に白い家がある"],
     ["vA", "一本の通りだけ", "町はふつうの町と同じ色で、大通りに面した家だけがその町の色になる。匠なられんがの通り、真なら白い板張りの通り、黒なら黒壁の通り。参考：銀座煉瓦街、横浜の山手本通り、川越の一番街（蔵造りの通りは一本だけ）、ニューハウン（岸の一列だけ）"],
     ["vB", "町ぜんぶを落ち着いた色に", "町ぜんぶをその町の色にするが、壁は一つの色の濃い・うすいだけ、屋根も一つの色だけにして、黒くしない。屋根は壁より少し濃い色（黒壁の町だけは屋根のほうが明るい灰色）。窓わくとドアまわりは壁に近い色で目立たせない。参考：門司港レトロ、函館元町、川越の蔵造り"],
     ["vC", "今の色の気になる所だけ直す", "今の色のまま、言われた所だけ直す。れんがの町の壁にれんが模様をつけて青い屋根をやめる。白壁の町のピンクの壁とオレンジの屋根をやめる。パステルの町は屋根を壁と同じ色の濃い色に。黒壁の町は白い家をなくし、屋根を壁より明るい灰色に。ふつうの町の4分の1も同じように変わる"]]
S = [["匠", "匠", "2000-05-01"], ["真", "真", "2000-05-01"], ["黒", "黒", "2000-05-01"], ["美", "美", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>街並みの色 考え直し：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
