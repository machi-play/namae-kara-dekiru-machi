#!/usr/bin/env python3
"""Build the test page arcsign/page: v0 = main as it is, v1 = main + fix_arcsign.py (the arcade's red banner up to the feet of the yellow arch,
the park's name board high on its posts); each with the auto-build snippet before </body>, plus index.html with the cards."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, fix in enumerate([False, True]):
        if fix:
            subprocess.run([sys.executable, H / 'fix_arcsign.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
            (H / 'out.html').write_text(t, encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "商店街の入口の赤い幕と、公園の名前の板が、柱の低いところにある"],
     ["v1", "案1 上に上げる", "商店街の赤い幕を、黄色いアーチの足もとまで上げる。公園の名前の板も、柱の上の近くまで上げる。参考：商店街の入口のアーチ看板、公園の入口の名前の板"]]
S = [["虎台（商店街の入口）", "虎市", "2000-05-01"], ["花子町（公園の名前の板）", "花子", "2000-05-01"]]
idx = (L / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>商店街の幕と公園の板の高さ：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
