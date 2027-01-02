#!/usr/bin/env python3
"""Build the test page cabglow/page from main: v0 main as it is, v1/v2 + fix_cabglow variant 1/2; v3 + 前の特急 (fix_traintypes --nightface --types ltd), v4/v5 that + variant 1/2.
Each with the auto-build snippet before </body>, plus index.html with the cards (night and dusk towns with a station)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
TT = '/home/user/proposals/traintypes/fix_traintypes.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
PAGES = [(False, 0), (False, 1), (False, 2), (True, 0), (True, 1), (True, 2)]
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, (ltd, v) in enumerate(PAGES):
        src = MAIN
        if ltd:
            subprocess.run([sys.executable, TT, '--nightface', '--types', 'ltd', '--src', src, '-o', T / 'a.html'], check=True, capture_output=True)
            src = T / 'a.html'
        if v:
            subprocess.run([sys.executable, H / 'fix_cabglow.py', '--variant', str(v), '--src', src, '-o', T / 'b.html'], check=True, capture_output=True)
            src = T / 'b.html'
        t = pathlib.Path(src).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', ltd, v, len(t))

A1 = '運転席の窓が、夕方と夜にうっすら光る。客室の窓よりずっと暗く、少し青白い。昼は今と同じ。参考：夜の電車を前から見ると、運転席はうす暗くしてあって、ほんのり明るく見える'
A2 = '運転席の窓が、夕方と夜に客室の窓と同じあたたかい色で光る。前の明かりが目立つように、少しだけひかえめ。昼は今と同じ。参考：夜のローカル線で、前の窓から明るい車内が見える様子'
LTD = 'このページでは、前の特急が先に来て、そのあとは今の電車とかわるがわるやってくる。'
C = [["v0", "0 現在", "夜も夕方も、運転席の窓はまっ暗。客室の窓だけが光っている。"],
     ["v1", "案1 運転席のうすあかり", A1],
     ["v2", "案2 客室と同じあかり", A2],
     ["v3", "前の特急 今のまま", LTD + "運転席の窓はまっ暗のまま。"],
     ["v4", "前の特急で 案1", LTD + A1],
     ["v5", "前の特急で 案2", LTD + A2]]
S = [["駅夜（夜）", "駅夜", "2000-05-01"], ["駅星（夜）", "駅星", "2000-05-01"], ["駅月（夜）", "駅月", "2000-05-01"], ["駅一（夕方）", "駅一", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>運転席の窓のあかり：比べる</title>'), ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
