#!/usr/bin/env python3
"""Build the test page capflicker/page: v0 = main as it is, v1 = main + fix_capflicker.py, each with the auto-build snippet before </body>,
plus index.html with the cards (template: landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile, shutil
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(2):
        if k:
            subprocess.run([sys.executable, H / 'fix_capflicker.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        else:
            shutil.copy(MAIN, T / 'v.html')
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "家の階段の横で、低いとなりの土地に面した石の壁の端と、その上の笠石の端が同じ面にそろっていて、見る向きを変えるとちらつく。壁の端は土手の芝のふちより内側で止まり、笠石の端が小さな箱のように見える"],
     ["v1", "案1 ちらつきなし", "壁と笠石を土手の芝のふちの外まで少しのばし、壁の端を土手のふちにそろえる。笠石は壁の端の上に少しはり出す。芝のふちは壁のうしろに入り、二つの面が重ならない。参考：石垣や塀の上の笠石は、壁の面より少し外へ出して置く"]]
S = [["蘭畑（家の階段の横の壁の端）", "蘭畑", "2000-11-01"], ["葵彩（家の階段の横の壁の端）", "葵彩", "2000-09-01"], ["健健（家の階段の横の壁の端）", "健健", "2000-07-10"]]
idx = pathlib.Path('/home/user/proposals/landing/pk/page/index.html').read_text(encoding='utf8')
for o, n in [(idx[idx.index('const C='):idx.index(';\nconst v=')], 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False)),
             ('<title>家の前の踊り場 案1：比べる</title>', '<title>階段の横の笠石のちらつき：比べる</title>'),
             ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o[:60])
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
