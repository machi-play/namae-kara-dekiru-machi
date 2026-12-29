#!/usr/bin/env python3
"""Build the test page islandcorner/page: v0 = main, v1 = main + fix_islandcorner.py, v2 = main + landing/fix_wallcap.py +
landing/fix_landing.py --variant 1 --fill A --tail earth (踊り場 案6) + fix_islandcorner.py; each with the auto-build snippet
before </body>, plus index.html with the cards (the landing page's towns)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent / 'landing'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
py = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    py(H / 'fix_islandcorner.py', '--src', MAIN, '-o', T / 'v1.html')
    py(L / 'fix_wallcap.py', '--src', MAIN, '-o', T / 'w.html')
    py(L / 'fix_landing.py', '--variant', '1', '--fill', 'A', '--tail', 'earth', '--src', T / 'w.html', '-o', T / 'l.html')
    py(H / 'fix_islandcorner.py', '--src', T / 'l.html', '-o', T / 'v2.html')
    for k, f in enumerate([pathlib.Path(MAIN), T / 'v1.html', T / 'v2.html']):
        t = f.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "土地の段差の縁で、上の白い（夏は緑の）帯が下の茶色い土の壁より3cmほど前に出ていて、角には縦のすじが出る"],
     ["v1", "段差をなくす", "上の帯と下の土の壁を同じ面にそろえ、角もひとつの角にする。参考：庭の土留めの縁で、芝と土の面がそろったところ"],
     ["v2", "段差をなくす＋踊り場案6", "上の直しに、踊り場の先を土手のまま続ける案6を重ねる。土手の面がとなりと一続きになる。参考：土留めのない、なだらかに続く庭の土手"]]
S = [["三真（踊り場の先）", "三真", "2000-12-01"], ["井郎（踊り場の先）", "井郎", "2000-01-01"]]
idx = (L / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>土地の段差の縁：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
