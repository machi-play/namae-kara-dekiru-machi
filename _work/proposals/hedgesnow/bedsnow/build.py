#!/usr/bin/env python3
"""Build the test page bedsnow/page: v0 = the app as it is (main), v1/v2 = main + fix_bedsnow.py --variant 1/2, each with the auto-build snippet
before </body>, plus index.html with the cards (starts on 勝浜 in January: the stadium plaza's planters)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_bedsnow.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "現在", "スタジアム前の花壇が、冬は白い箱のよう。ふちの石も中の土も見えず、白いかたまりが段になって積んであるように見える"],
     ["v1", "雪の下で休む花壇", "石のふちは石の色のまま、上に細く丸い雪のすじ。中は土が少し低く、その上にふんわり丸い雪がのり、ふちのほうで土がのぞく。枯れた茎や低い常緑の株が雪から少し顔を出す。参考：冬の公園の、雪をかぶった立ち上がり花壇"],
     ["v2", "冬の葉ボタン", "ふちと雪ののり方は雪の下で休む花壇と同じ。花壇に葉ボタンが一列に並び、そのまわりの雪は少し低い。参考：駅前や広場の、冬の葉ボタンの花壇"]]
S = [["勝浜（スタジアム前の花壇）", "勝", "2000-01-01"], ["克町（スタジアム前の花壇）", "克", "2000-01-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o = '<title>家の前の踊り場 案1：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, '<title>冬の花壇の雪：比べる</title>'), encoding='utf8')
print('index ok')
