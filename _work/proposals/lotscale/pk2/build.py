#!/usr/bin/env python3
"""Test page for 空き地の4つの大きさ (packet 22): v0 = main, v1/v2 = fix_lotscale.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H.parent / 'fix_lotscale.py'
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
C = [["v0", "0 現在", "鳥居は人がくぐれない高さ。公園の遊具は小さく、バックネットは低い。自転車は長い屋根の下にまばら"],
     ["v1", "案1 4つを実物大", "鳥居を人がくぐれる高さに、公園の遊具を実物の大きさに、バックネットを高く、自転車をラックのようにつめてならべる。参考：町なかの小さな神社の鳥居、近所の児童公園、少年野球の広場"],
     ["v2", "案2 公園は数を減らす", "案1と同じだが、公園は砂場をやめて、すべり台とブランコをひとまわり大きくし、ベンチを残す。参考：遊具が2つだけの小さな街区公園"]]
S = [["都子が丘", "都子", "2000-05-01"], ["港（7月）", "港", "2000-07-10"], ["健健（7月）", "健健", "2000-07-10"], ["陽翔", "陽翔", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>空き地の4つの大きさ：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
