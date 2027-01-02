#!/usr/bin/env python3
"""Test page for the crane's shadow (craneshadow): v0 = main, v1 = fix_craneshadow.py; autogo before </body>; index from landing/pk/page (as estar/pk/build.py)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_craneshadow.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in range(2):
    if k:
        subprocess.run([sys.executable, FIX, '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "現在", "工事中のビルのタワークレーン。うでが回ると、地面に落ちる細い影が点々になって、ちらちらする"],
     ["v1", "直し", "クレーンの見た目はそのまま。柱とうでは、すき間のないひとつながりの影になり、うでが回ってもちらつかない。細い棒やロープ、つり具の小さな部品は影を落とさない。参考：晴れた日の工事現場に落ちるクレーンの影"]]
S = [["竣港（5月・昼）", "竣", "2000-05-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>クレーンの影：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
