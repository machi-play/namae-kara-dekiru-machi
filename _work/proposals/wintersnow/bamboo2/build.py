#!/usr/bin/env python3
"""Build the test page wintersnow/bamboo2/page: v0 = main as it is, v1 = main + fix_wintersnow.py part 'bamboo' (the earlier proposal),
v2 / v3 = main + fix_bamboosnow.py variant a / b; each with the auto-build snippet before </body>, plus index.html with the cards (starts on v0)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
V = {0: None, 1: [H.parent / 'fix_wintersnow.py', '--only', 'bamboo'], 2: [H / 'fix_bamboosnow.py', '--variant', 'a'], 3: [H / 'fix_bamboosnow.py', '--variant', 'b']}

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, cmd in V.items():
        if cmd:
            subprocess.run([sys.executable, *cmd, '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在（雪なし）", "冬の竹林の竹と葉に、雪がついていない"],
     ["v1", "前の案（竹林の雪）", "竹の葉の上に雪のかたまりがのり、半分ほどの竹が雪の重みで弓なりにしなる"],
     ["v2", "案A 片側に雪", "竹はまっすぐ立ったまま。どの竹にも、風上の同じ側に白い雪のすじがつき、節のところで切れる。根もとは太く、上のほうはとぎれとぎれ。葉には細かい雪がうっすらつき、緑が見える。地面の雪にたけのこは出ない。参考：雪の嵯峨野の竹林"],
     ["v3", "案B 片側に雪と重い葉", "案Aに加えて、まわりに場所のある竹のいくつかで、てっぺんの葉が雪の重みで下にたれ、葉の上にやわらかく雪が積もる。竹はまっすぐのまま。参考：雪の嵯峨野の竹林"]]
S = [["竹商（家・竹林・アーケード）", "竹商", "2000-01-01"], ["湖商（湖・アーケード・運動場）", "湖商", "2000-01-01"],
     ["竹湖（竹林・湖）", "竹湖", "2000-01-01"], ["田雪（田んぼ）", "田雪", "2000-01-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>雪の竹林：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
