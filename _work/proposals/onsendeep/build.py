#!/usr/bin/env python3
"""Build the test page onsendeep/page: v0 = main + fix_parasolsteam.py --only parasol,steam (the decided base), v1/v2 = that + fix_onsendeep.py --variant 1/2;
each with the auto-build snippet before </body>, plus index.html with the cards (starts on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    subprocess.run([sys.executable, H.parent / 'parasolsteam' / 'fix_parasolsteam.py', '--only', 'parasol,steam', '--src', MAIN, '-o', T / 'base.html'], check=True, capture_output=True)
    for v in (0, 1, 2):
        f = T / 'base.html'
        if v:
            f = T / f'v{v}.html'
            subprocess.run([sys.executable, H / 'fix_onsendeep.py', '--variant', str(v), '--src', T / 'base.html', '-o', f], check=True, capture_output=True)
        t = f.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "露天風呂の人は、お湯の上に座っているように見えて、胸やおなかまで出ている"],
     ["v1", "肩まで浸かる", "露天風呂の人は肩までお湯に浸かる。見えるのは頭と肩の上だけで、体は白っぽいお湯にかくれる。足湯の人はそのまま。参考：露天風呂では肩まで浸かって入る"],
     ["v2", "肩まで浸かって、頭に手ぬぐい", "肩までお湯に浸かり、ひとりは頭にたたんだ手ぬぐいをのせる。参考：温泉で、手ぬぐいをお湯に入れずに頭にのせる入り方"]]
S = [["冬の温泉（泉）", "泉", "2000-01-15"], ["冬の夜の温泉（泉夜）", "泉夜", "2000-01-15"], ["夏の温泉（泉）", "泉", "2000-07-15"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>温泉で肩まで浸かる：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
