#!/usr/bin/env python3
"""Build the test page wintersnow/page: v0 = main as it is, v1..v4, v6, v7 = main + fix_wintersnow.py with one part,
v5 = all the parts; each with the auto-build snippet before </body>, plus index.html with the cards (starts on v0)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
V = {0: None, 1: 'roof', 2: 'bamboo', 3: 'lake', 4: 'arcade', 5: 'roof,bamboo,lake,arcade,lines,seams', 6: 'lines', 7: 'seams'}

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, only in V.items():
        if only:
            subprocess.run([sys.executable, H / 'fix_wintersnow.py', '--only', only, '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', only, len(t))

C = [["v0", "0 現在", "冬の屋根がただの白い板、竹に雪がない、凍った湖に雪がない、アーケードの屋根に雪がない"],
     ["v1", "屋根の雪", "家の屋根に厚みのある雪がのる。軒先とけらばから少しはみ出して丸くなり、棟も雪にうまる。屋根の色は雪の下のふちにのぞく。参考：雪国の民家の屋根の雪（雪庇）"],
     ["v2", "竹林の雪", "竹の葉の上に雪のかたまりがのり、半分ほどの竹が雪の重みで弓なりにしなる。参考：雪の竹林（京都・嵯峨野の雪景色）"],
     ["v3", "湖の雪", "凍った湖や池の上にも、まわりと同じように雪が積もる。岸ぞいは少し青く、風で雪が飛んだところだけ氷が見える。桟橋の上にも雪。参考：冬の凍った湖に雪が積もった様子（北海道・阿寒湖）"],
     ["v4", "アーケードの雪", "商店街のガラス屋根に雪がのる。てっぺんと骨組みの上は厚く、ななめのところはガラスが透けて見える。両はしの壁ぎわには吹きだまり。参考：冬の雪国の商店街アーケード"],
     ["v6", "線とすじ", "運動場の白線と、田んぼの稲のあとのすじは、雪の下にかくれて見えない。田んぼはあぜだけがうっすら盛り上がる。参考：雪の積もった校庭と冬の田んぼ"],
     ["v7", "雪の継ぎ目", "地面の雪に、区画ごとの色のちがいや四角い継ぎ目が出ない。昼も夜も、ひと続きの雪の原に見える。参考：雪の積もった広い野原"],
     ["v5", "全部", "屋根・竹林・湖・アーケード・線とすじ・継ぎ目の直しを、ぜんぶ入れた冬のまち。参考：雪国の町の冬景色"]]
S = [["竹商（家・竹林・アーケード）", "竹商", "2000-01-01"], ["湖商（湖・アーケード・運動場）", "湖商", "2000-01-01"],
     ["竹湖（竹林・湖）", "竹湖", "2000-01-01"], ["田雪（田んぼ）", "田雪", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の雪の積もり方：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
