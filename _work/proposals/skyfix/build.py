#!/usr/bin/env python3
"""Build the test page skyfix/page: v0 = main as it is, v1 = 雪の日は曇り空 (fix_skyfix.py --only snowsky),
v2 = 月の直し (--only stars,crescent), v3 = both; each with the auto-build snippet before </body>,
plus index.html with the cards and the towns to look at (from landing/pk5's page)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
ONLY = [None, 'snowsky', 'stars,crescent', 'snowsky,stars,crescent']

with tempfile.TemporaryDirectory() as T:
    o = pathlib.Path(T) / 'v.html'
    for k, only in enumerate(ONLY):
        if only:
            subprocess.run([sys.executable, H / 'fix_skyfix.py', '--only', only, '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', only, len(t))

C = [["v0", "0 現在", "青空から雪が降る。夜中に三日月が空の高いところに出る。満天の星の夜にも明るい月"],
     ["v1", "雪の日は曇り空", "雪が降る日は、空が灰色の雲におおわれる。雲は低く平たく広がり、光は弱くやわらかく、影もうすい。夕方はほんのり暖かい灰色、夜は暗い灰色で、星も月も見えない。参考：雪の日の曇り空"],
     ["v2", "月の直し", "満天の星の夜は月が出ない（名前に月や三があれば出る）。三日月は西の低い空、島のきわのすぐ上に出て、明るい側が沈んだ太陽のほう（右下）を向く。参考：月のない夜の星空、日の入りのあと西の低い空に見える三日月"],
     ["v3", "両方", "雪の日は曇り空と、月の直しの両方。参考：雪の日の曇り空、日の入りのあと西の低い空に見える三日月"]]
S = [["雪（雪の昼）", "雪", "2000-01-01"], ["雪茜（雪の夕方）", "雪茜", "2000-01-01"], ["雪朝（雪の朝）", "雪朝", "2000-01-01"], ["雪宵（雪の夜）", "雪宵", "2000-01-01"],
     ["星（満天の星）", "星", "2000-08-01"], ["星月（満天の星と月）", "星月", "2000-08-01"], ["三（三日月の夜）", "三", "2000-01-01"],
     ["月（月の夜）", "月", "2000-01-01"], ["彗（ほうき星の夜）", "彗", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk5' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>踊り場の先の終わり方：比べる</title>', '<title>雪の日の空と月：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
