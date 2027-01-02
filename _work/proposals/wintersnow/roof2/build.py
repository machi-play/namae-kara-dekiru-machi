#!/usr/bin/env python3
"""Build the test page roof2/page: v0 = main as it is, v1 = main + fix_wintersnow.py's earlier 'roof', va / vb = main + fix_roofsnow.py
variant a / b; each with the auto-build snippet before </body>, plus index.html with the cards (starts on v0)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
V = {'v0': None, 'v1': [H.parent / 'fix_wintersnow.py', '--only', 'roof'],
     'va': [H / 'fix_roofsnow.py', '--variant', 'a'], 'vb': [H / 'fix_roofsnow.py', '--variant', 'b']}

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
        (D / f'{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(k, len(t))

C = [["v0", "0 現在", "冬の家の屋根は、白い屋根の上に雪がうすくのっているだけで、雪の厚みが見えない。参考：雪国の民家の屋根の雪"],
     ["v1", "前の案（屋根の雪）", "屋根に厚みのある雪がのるが、屋根の色のまま残る三角のところがあり、そこだけ雪がないように見える。参考：雪国の民家の屋根の雪"],
     ["va", "案A ぜんぶ雪", "屋根ぜんたいが雪におおわれる。雪は軒先とけらばから少しはみ出して丸くたれ、ふちは少しでこぼこ。屋根の色は見えない。参考：雪国の民家の屋根の雪（雪庇）"],
     ["vb", "案B 軒先だけのぞく", "案Aと同じように屋根ぜんたいが雪におおわれ、軒先の雪の下にだけ、屋根の色がほそく、ところどころのぞく。参考：雪の積もった民家の軒先"]]
S = [["竹商（家・竹林・アーケード）", "竹商", "2000-01-01"], ["湖商（湖・アーケード・運動場）", "湖商", "2000-01-01"],
     ["竹湖（竹林・湖）", "竹湖", "2000-01-01"], ["田雪（田んぼ）", "田雪", "2000-01-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の屋根の雪：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
