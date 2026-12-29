#!/usr/bin/env python3
"""Build the test page onsenwin2/page: v0 = main as it is (案3 upstairs, back wall plain, 連子格子 downstairs), v1..v3 = fix_onsenwin2.py --variant B/C/D on main; each with the auto-build snippet before </body>,
plus index.html with the cards (the page of onsenwin/pk, with these cards; starts on the first new ground floor)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    for k, v in enumerate([None, 'B', 'C', 'D']):
        o = pathlib.Path(T) / 'v.html'
        if v:
            subprocess.run([sys.executable, H / 'fix_onsenwin2.py', '--variant', v, '--src', MAIN, '-o', o], check=True, capture_output=True)
        t = (o if v else pathlib.Path(MAIN)).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', v, len(t))

U = '2階は白い壁に細いたての格子の窓、裏は窓なし。'
C = [["v0", "0 現在", "1階は木のたての格子の窓。" + U + "参考：渋温泉や奈良井宿の古い町家"],
     ["v1", "格子戸と出格子", "1階は入り口の両がわに、低くて横に長い木の出格子。夕方は格子のすきまから明かりがもれる。" + U + "参考：京都の町家や旅館の1階"],
     ["v2", "腰板と格子のガラス戸", "1階は下に黒っぽい木の板、その上に細い木の格子の大きなガラス戸。夕方はロビーの明かりが見える。" + U + "参考：城崎温泉の旅館の玄関まわり"],
     ["v3", "縁台と簾", "1階は木の格子の窓に、軒からすだれを下げる。入り口のよこに木の縁台。" + U + "参考：温泉街の旅館の軒先"]]
S = [["泉（5月・昼）", "泉", "2000-05-01"], ["夕湯（5月・夕方）", "夕湯", "2000-05-01"]]
idx = (H.parent / 'onsenwin' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>温泉街の旅館の窓：比べる</title>', '<title>温泉街の旅館の1階：比べる</title>')]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
