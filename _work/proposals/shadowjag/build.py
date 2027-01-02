#!/usr/bin/env python3
"""Test page for close-up shadow edges (shadowjag): v0 = main, v1/v2 = fix_shadowjag.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_shadowjag.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "近づいて見ると、ベランダの下のかべなどにおちる影のふちが、ぎざぎざの段になり、ななめのしまもようが出る"],
     ["v1", "案1 くっきりなめらか", "近づいたときは、見えているところの影をこまかくつけなおす。影のふちは、くっきりしたまま、まっすぐなめらかになる。遠くから見たときは今のまま。参考：よく晴れた日のマンションで、ベランダの下のかべにおちる、ふちのはっきりした影"],
     ["v2", "案2 少しやわらか", "案1と同じく、近づくと影がこまかくなる。そのうえで、影のふちを少しだけぼかす。参考：晴れた日のベランダの下の影の、ふちがほんのりにじんで見えるところ"]]
S = [["大都（春・昼）", "大都", "2000-05-10"], ["大都（冬）", "大都", "2000-01-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>近くで見た影のふち：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
