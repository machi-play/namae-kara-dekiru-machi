#!/usr/bin/env python3
"""Build the test page winterfountain/page: v0 = main as it is, v1..v3 = main + fix_winterfountain.py --variant N; each with the auto-build
snippet before </body>, plus index.html with the cards (the switcher of landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for v in range(4):
        subprocess.run([sys.executable, H / 'fix_winterfountain.py', '--variant', str(v), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "冬も噴水が出ていて、水も夏と同じ青"],
     ["v1", "流れたまま", "冬も水は出しておく。水の色は冬らしく少し落ち着いた青に。下の水盤のふちに雪がつもり、水ぎわに薄い氷がはる。参考：雪の日も水を止めない、ヨーロッパの町の広場の噴水"],
     ["v2", "凍った噴水", "水を止め、水面はうす青く光る氷に。上の水盤のふちから長さのいろいろなつららが下がり、下の水盤の外側には氷がすだれのように流れて固まる。ふちとてっぺんには雪。参考：寒波で凍りついた、エクス・アン・プロヴァンスのロトンドの噴水"],
     ["v3", "水を抜いて休み", "冬のあいだは水を止めて抜いておく。からの水盤に雪が積もり、てっぺんにも雪。参考：冬は水を抜いてお休みする、日本の公園の噴水"]]
S = [["珠（1月・昼）", "珠", "2000-01-01"], ["珠（12月）", "珠", "2000-12-01"], ["井噴（2月）", "井噴", "2000-02-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の噴水：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
