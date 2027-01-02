#!/usr/bin/env python3
"""Build the test page fwburst2/page: v0 = main as it is, v1/v2/v3 = fix_fwburst2.py --variant 1/2/3; each with the auto-build snippet
before </body>, plus index.html with the cards (starts on 火港 7月・夜)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent.resolve()
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

def put(k, t):
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(f'v{k}', len(t))

put(0, pathlib.Path(MAIN).read_text(encoding='utf8'))
with tempfile.TemporaryDirectory() as T:
    for v in (1, 2, 3):
        o = pathlib.Path(T) / f'v{v}.html'
        subprocess.run([sys.executable, H / 'fix_fwburst2.py', '--variant', str(v), '--src', MAIN, '-o', o], check=True, capture_output=True)
        put(v, o.read_text(encoding='utf8'))

C = [["v0", "0 現在", "開いた花火の粒が、立体の玉のように見える"],
     ["v1", "案 菊（尾を引く）", "ひとつひとつの星が光の尾を引いて、まん中から放射状にのびる。ひろがりながら尾が長くなり、終わりは重さで垂れ、とちゅうで色が変わり、先から消えていく。まん中の玉は芯入り。参考：長岡花火・大曲の割物の菊"],
     ["v2", "案 菊と牡丹と冠菊のまぜ", "上がるたびに、尾を引く菊、光る点の牡丹、金色の長い尾がしだれてきらめく冠菊がかわる。芯の入る玉もある。同時に開く三つはいつもちがう種類。参考：隅田川花火大会"],
     ["v3", "案 菊と冠菊のまぜ", "上がるたびに、尾を引く菊と、金色の長い尾がしだれてきらめく冠菊がかわる。芯の入る菊もある。同時に開く三つが全部同じ種類になることはない。参考：長岡花火・大曲の菊と冠菊（錦冠菊）"]]
S = [["火港（7月・夜）", "火港", "2000-07-10"], ["炎（8月・夜）", "炎", "2000-08-10"]]
idx = (H.parent / 'fwburst' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
