#!/usr/bin/env python3
"""Build the test page hillcard/page: v0 = main as it is, v1 = main + fix_hillcard.py; each with the auto-build snippet before </body>,
plus index.html with the cards (starts on 0 現在 in 悠が丘, and a 山あい town to check the mountain's card)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(2):
        if k:
            subprocess.run([sys.executable, H / 'fix_hillcard.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html' if k else pathlib.Path(MAIN)).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "丘の町では、一番下の平らな地面をタップしても「丘」のカードが出る"],
     ["v1", "案1 段の上だけ「丘」", "「丘」のカードは、一段でも上がった段の上の芝生だけ。一番下の平らな地面は、ふつうの町と同じ「空き地」になる。運動場や児童公園などは、どの段でもそれぞれのカードが出る"]]
S = [["悠が丘（丘の上）", "悠太", "2000-06-01"], ["悠の里（山あい）", "悠太", "2000-07-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>丘の町の地面のカード：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
