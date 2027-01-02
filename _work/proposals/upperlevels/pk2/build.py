#!/usr/bin/env python3
"""Build the test page pk2/page: v0 = main as it is, v1 = fix_upper.py --variant 1 (案A), v2 = --variant 2 (中間: 案A's houses, about half of them);
each with the auto-build snippet before </body>, plus index.html with the cards (starts on 都子が丘; second town 彩虹台, 案A 10 houses / 中間 5)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
TPL = pathlib.Path('/home/user/proposals/landing/pk5/page/index.html')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(3):
        if k:
            subprocess.run([sys.executable, L / 'fix_upper.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "丘の上の段には木と草だけ"],
     ["v1", "案A 段々の住宅地", "上の段のふちに、ところどころ家が建つ。参考：坂の多い住宅地のひな壇の家なみ"],
     ["v2", "案B 半分ぐらい", "案Aと同じ場所の家を、半分ぐらいにする"]]
S = [["都子が丘", "都子", "2000-05-01"], ["彩虹台", "彩虹", "2000-07-01"]]
idx = TPL.read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>踊り場の先の終わり方：比べる</title>', '<title>丘の上の段の家：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok', S)
