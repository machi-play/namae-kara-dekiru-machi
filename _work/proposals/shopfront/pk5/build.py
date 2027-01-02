#!/usr/bin/env python3
"""Test page for the shop's side windows and each shop's own light: v0 = main + fix_shop3d.py L, v1/v2 = that + fix_shopside.py --variant 1/2;
autogo before </body>; index from landing/pk/page. If main already has [shop3d] (案L merged), fix_shop3d.py is not applied again."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
S3D = H.parent / 'fix_shop3d.py'
FIX = H.parent / 'fix_shopside.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
base = D / 'base.tmp.html'
if '[shop3d]' in pathlib.Path(MAIN).read_text(encoding='utf8'):
    base.write_text(pathlib.Path(MAIN).read_text(encoding='utf8'), encoding='utf8')
else:
    subprocess.run([sys.executable, S3D, '--variant', 'L', '--src', MAIN, '-o', base], check=True, capture_output=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', base, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = base.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
base.unlink()
C = [["v0", "0 現在", "夕方、お店の中は明るいのに、同じ1階の横の窓が暗いことがある"],
     ["v1", "案1 横の窓", "お店の1階の窓は、どの面もお店のもの。夕方はお店といっしょに明るく、夜はシャッターといっしょに暗くなる。2階から上は今までどおり"],
     ["v2", "案2 店ごとの明かり", "案1に加えて、お店ごとに明かりの色と照明器具がちがう。パン屋はあたたかい電球色と籐のかさのペンダント、花屋はすこし白い明かりと細い白い照明、本屋は落ちついた昼白色の長い照明、雑貨屋ははだか電球。参考：夜の商店街の、店ごとにちがう明かり"]]
S = SLIST = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>お店の横の窓と明かり：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
