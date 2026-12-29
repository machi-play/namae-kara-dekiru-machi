#!/usr/bin/env python3
"""Build the test page wintermorning/page: v0 = main as it is, v1..v3 = main + fix_wintermorning.py --variant 1..3; each with the auto-build
snippet before </body>, plus index.html with the cards (the same page as /home/user/proposals/landing/pk/page/index.html, with its own cards and towns)."""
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
            subprocess.run([sys.executable, H / 'fix_wintermorning.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html' if k else pathlib.Path(MAIN)).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "冬の朝の町。時計は5時から7時（日の出の前）なのに、太陽が高くて昼のように明るい"],
     ["v1", "案1 日がのぼったあと", "冬の朝は時計を8時から9時にする。太陽は南東の低い空に見え、光はあたたかく、影が長い。参考：冬至の東京の朝8時半、太陽は南東の空の低いところ（国立天文台の暦）"],
     ["v2", "案2 夜明け前", "時計は5時から6時のまま。太陽はまだ地平線の下で、空はうすいピンクと青。街灯や窓のあかりはまだついていて、光はやわらかい。参考：日の出前の明るくなりはじめた空（市民薄明）"],
     ["v3", "案3 日の出すぐ", "冬の朝は時計を7時台にする。太陽が地平線から顔を出したところで、空のすそが赤く、光はオレンジ色、影がとても長い。参考：冬の東京の日の出（6時50分ごろ）のすぐあとの朝焼け"]]
S = [["朝子（1月）", "朝子", "2000-01-01"], ["旭（12月）", "旭", "2000-12-01"], ["朝雪（雪の朝）", "朝雪", "2000-02-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>冬の朝の太陽と時計：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
