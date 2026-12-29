#!/usr/bin/env python3
"""Build the test page monkhand/page: v0 = the monk as the user sees him now (main + fix_lmpeople.py + fix_personcards.py), v1/v2 = that + fix_monkhand.py
--variant 1/2, each with the auto-build snippet before </body>, plus index.html with the cards (opens on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = H / 'page'
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    subprocess.run([sys.executable, P / 'lmpeople' / 'fix_lmpeople.py', '--src', MAIN, '-o', T / 'lm.html'], check=True, capture_output=True)
    subprocess.run([sys.executable, P / 'personcards' / 'fix_personcards.py', '--src', T / 'lm.html', '-o', T / 'v0.html'], check=True, capture_output=True)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_monkhand.py', '--variant', str(k), '--src', T / 'v0.html', '-o', T / f'v{k}.html'], check=True, capture_output=True)
        t = (T / f'v{k}.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "鐘つき堂のそばのお坊さんは、むねの前で金色の細い棒を両手ではさんでいるように見える。棒は体の横からはみ出している。"],
     ["v1", "案1 合掌と数珠", "お坊さんは、むねの前で両手を合わせて手のひらをぴったりつけ、手から茶色の数珠の輪が下にたれる。輪の下にはむらさきのふさ。金色の棒はなくなり、黒い衣だけになる。鐘の綱は合わせた手につながっていて、ときどき鐘をつくのはいままでどおり。参考：お寺で手を合わせて数珠をかけたお坊さん"],
     ["v2", "案2 ほうきではく", "お坊さんは、鐘つき堂のそばで竹ぼうきを両手でにぎり、左前の地面をゆっくり左右にはく。ほうきの先はいつも地面にふれていて、地面にささらない。手がふさがっているので、鐘の綱は下にたれ、鐘はさわったときだけ鳴る。お坊さんのカードは「ほうきでお寺の庭をはいています。」になる。参考：朝のお寺の境内を竹ぼうきではくお坊さん"]]
S = [["悟（お寺・春）", "悟", "2000-04-01"], ["禅（お寺・夏）", "禅", "2000-07-01"], ["悟（お寺・冬）", "悟", "2000-01-01"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>お坊さんの手：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok', D)
