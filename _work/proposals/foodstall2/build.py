#!/usr/bin/env python3
"""Build the test page page/: v0 = the app as it is (main), v1..v3 = fix_foodstall2.py --variant N; each with the auto-build snippet before </body>,
plus index.html with the cards (towns 音浜 昼 / 夕音 夕方 / 三音 夜, as on the old food-stall page)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for v in range(4):
        if v:
            subprocess.run([sys.executable, H / 'fix_foodstall2.py', '--variant', str(v), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "箱のような台に、おもちゃのようなポップコーン機。看板は英語のFOOD"],
     ["v1", "容器を本物らしく", "ケチャップとマスタードは、先の細いふた付きのボトルにして、針金のかごに立てる。ポップコーンは赤白しまの紙カップに山もり。飲み物はふたとストロー付き。ポップコーン機の上の黄色い板に「ポップコーン」と書き、前にさがる電球を少し左にずらして字が見えるようにする。参考：球場の売店のカウンター"],
     ["v2", "紙ナプキンとメニュー", "左の案に、紙ナプキン立てと、「ポップコーン」「ホットドッグ」と書いた小さな立て看板を足す。参考：キッチンカーのカウンター"],
     ["v3", "台の上をぜんぶ整える", "左の案に加えて、ホットドッグのトレーをふちのある金属のトレーと紙にし、ホットドッグは手の大きさに合わせて小さめにして、上にマスタードをかける。どれも台の上にきちんと置く。参考：遊園地のホットドッグとポップコーンのワゴン"]]
S = [["音浜（昼）", "音", "2000-05-01"], ["夕音（夕方）", "夕音", "2000-05-01"], ["三音（夜）", "三音", "2000-05-01"]]
idx = pathlib.Path('/home/user/proposals/landing/pk/page/index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>野外ステージの屋台の小物：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
