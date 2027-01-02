#!/usr/bin/env python3
"""Build the test page snowroad/page: v0 = main as it is, v1..v3 = main + fix_snowroad.py --variant N; each with the auto-build snippet before </body>,
plus index.html with the cards (towns in winter)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_snowroad.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "冬も道はきれいなまま、白線がくっきり"],
     ["v1", "路肩の雪の山", "除雪車が寄せた雪が、車道のはしの縁石ぎわに、低いでこぼこの山になってつづく。交差点や横断歩道の前、家や建物の入口、駐車場やバス停の前はあけてあり、歩道と車の通るところには出ない。参考：札幌の冬の道路（除雪車が寄せた路肩の雪山）"],
     ["v2", "雪の山とわだち", "路肩の雪の山に加えて、車道の雪に、タイヤのあとが車線ごとに二本ずつうっすら暗く残る。道のはしは、とけかけた雪で灰色がかった白。参考：雪国の生活道路"],
     ["v3", "うっすら残る雪", "雪の山はなし。車道に踏みかためられた雪がまだらに薄く残り、タイヤの通るところだけ、ぬれた路面が黒く見える。白線はところどころ見える。参考：東京で雪が降った翌朝の道路"]]
S = [["珠（冬の町）", "珠", "2000-01-01"], ["陽翔（冬の町）", "陽翔", "2000-02-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>冬の道路：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
