#!/usr/bin/env python3
"""Test page for 街並みの色 (一軒に一つの色 / 町で色をそろえる): v0 = main, v2/v3/v4 = fix_palettes.py --variant 2/3/4; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H.parent / 'fix_palettes.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in (0, 2, 3, 4):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "現在", "壁はほとんど白に近いうすい色で、屋根も白っぽい。窓わくやドアのまわりはどの町も白"],
     ["v2", "実在の街並み", "壁と屋根の組み合わせを本物の街並みからとり、れんが・下見板・板壁の模様をつける。白壁の町では屋根が青でも窓わくは緑、ドアの色はばらばら。参考：横浜赤レンガ倉庫、函館元町・神戸北野の洋館、長浜黒壁・倉敷"],
     ["v3", "一軒に一つの色", "一軒ごとに色を屋根の色ひとつにそろえる。ドアは屋根の色を少し濃くした色、白壁の町は窓わくとドアまわりも屋根の色。れんが通りは白い家をなくしてみなれんがにし、屋根は緑をやめて茶黒・灰色・茶色の瓦、窓わくはこげ茶か白。パステルの町とピンクの町は屋根を壁と同じ色の濃い色に。黒壁の町は白い家をなくして黒っぽい板か黒しっくいにし、窓わくは濃い灰色。参考：函館元町の洋館（緑の屋根に緑の窓わく）、赤レンガの洋館・レンガタイルの家、長浜の黒壁スクエア"],
     ["v4", "町で色をそろえる", "一軒に一つの色にしたうえで、町の屋根を一つの色の濃い・うすいだけにする。白壁の町は屋根も窓わくもドアも緑、れんが通りは茶黒の屋根にこげ茶の窓わく、瓦の町は灰色、赤い屋根の町は赤茶、パステルの町は黄色と青の家だけ。参考：函館元町や神戸北野の洋館（白い下見板と緑の窓わく）、ニューイングランドの白い家、倉敷美観地区"]]
S = [["匠", "匠", "2000-05-01"], ["真", "真", "2000-05-01"], ["黒", "黒", "2000-05-01"], ["美", "美", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>街並みの色 一軒に一つの色：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
