#!/usr/bin/env python3
"""Build the test page stairrule/page: v0 = main as it is, v1 = main + fix_stairrule.py --variant 1, v2 = --variant 2,
each with the auto-build snippet before </body>, plus index.html with the cards (template: landing/pk5/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile, shutil
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(3):
        if k:
            subprocess.run([sys.executable, H / 'fix_stairrule.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        else:
            shutil.copy(MAIN, T / 'v.html')
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "家につながらない細い階段や、階段で行けない上の段の家がある"],
     ["v1", "案1 階段を家につなげる", "細い階段は家の玄関の下にだけつける。上の段の家で玄関まで行けないものは、下の道のほうに玄関を向けて階段をつける。下に道がなければ、となりの低い芝生へ広い階段をつける。どれもできないときだけ家をつくらない。山の斜面は道とみなさない。参考：坂の町の、玄関へ上がる外階段"],
     ["v2", "案2 つながらないものはつくらない", "細い階段は家の玄関の下にだけつける。上の段の家で、道から階段や平らな道で玄関まで行けないものはつくらず、芝生のままにする。山の斜面は道とみなさない。参考：道のない崖の上には家を建てない宅地のきまり"]]
S = json.loads((H / 'spots.json').read_text(encoding='utf8'))
idx = pathlib.Path('/home/user/proposals/landing/pk5/page/index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>踊り場の先の終わり方：比べる</title>', '<title>上の段の家と細い階段：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
