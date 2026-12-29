#!/usr/bin/env python3
"""Test page for the gondolas' shadows (wheelshadow2): v0 = main, v1/v2 = fix_wheelshadow2.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_wheelshadow2.py'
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
C = [["v0", "0 現在", "観覧車が回ると、地面に落ちるゴンドラの影のふちや窓わくの細い線が、ちらちらする"],
     ["v1", "案1 なめらかな影", "ゴンドラの見た目はそのまま。影はゴンドラの丸い形のまま、ひとかたまりになって、なめらかに回る。参考：晴れた日の遊園地で、地面をすべっていく観覧車のゴンドラの影"],
     ["v2", "案2 太い部分だけ影", "ゴンドラの見た目はそのまま。影は色のついた下の部分と屋根だけ。そのあいだの窓のところは、日がとおって明るくぬける。参考：ガラスの多いゴンドラの影（窓のところだけ地面が明るい）"]]
S = [["笑子港（春・昼）", "笑子", "2000-05-10"], ["笑子（冬）", "笑子", "2000-01-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>観覧車のゴンドラの影：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
