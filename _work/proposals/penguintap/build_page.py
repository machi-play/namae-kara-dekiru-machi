#!/usr/bin/env python3
"""Test page for the emperor penguin family's tap reaction: v0 = main as it is, v1/v2 = main + fix_penguintap.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_penguintap.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(3):
        if k:
            subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "タップすると、親子がそろって体をこきざみにゆらし、両方の羽を何度もパタパタさせる"],
     ["v1", "案1 ゆっくり見上げる", "タップすると、親子がゆっくりこちらへ顔を向ける。親は下げていた頭を上げて見上げ、一度だけ小さく左右にゆれて、羽を少しだけ広げる。そのあと、もとのすがたにもどる。参考：コウテイペンギンのゆったりした動き"],
     ["v2", "案2 親子でよりそう", "タップすると、親が頭をさらに下げてひなに寄せ、そっと頭をこすりつける。ひなは親を見上げて、親のほうへ体をあずけ、小さな羽をゆっくり一度上げる。小さいひなは二羽のほうを見る。参考：コウテイペンギンの親がひなの羽づくろいをするようす"]]
S = [["動物園のまち（夏）", "虎", "2000-07-01"],
     ["動物園のまち（冬）", "虎", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>ペンギンの親子をタップしたとき：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
