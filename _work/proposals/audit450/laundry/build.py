#!/usr/bin/env python3
"""Build the test page laundry/page: v0 = main as it is, v1 = main + fix_laundry.py; each with the auto-build snippet before </body>,
plus index.html with the cards (the same page as /home/user/proposals/landing/pk/page/index.html, with its own cards and towns)."""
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
            subprocess.run([sys.executable, H / 'fix_laundry.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html' if k else pathlib.Path(MAIN)).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "夕方や夜も、家の庭の物干しに洗たく物がかかったまま"],
     ["v1", "案1 午後に取りこむ", "洗たく物は朝と昼だけ干してある。夕方と夜は物干しざおだけが残り、カードも「取りこみました」になる。参考：日本の家では、夜露でしめらないように、洗たく物を午後のうちに取りこむ"]]
S = [["夕子（夕方）", "夕子", "2000-05-01"], ["月子（夜）", "月子", "2000-05-01"], ["旭子（朝）", "旭子", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>夕方と夜の洗たく物：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
