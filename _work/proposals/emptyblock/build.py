#!/usr/bin/env python3
"""Test page for 空き地を分け合う (emptyblock): v0 = main, v1/v2 = fix_emptyblock.py --variant 1/2; autogo before </body>; index from landing/pk/page (as estar/pk/build.py)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_emptyblock.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    for k in range(3):
        if k:
            o = pathlib.Path(T) / 'v.html'
            subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body>')
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "家は道に面したところだけ。空き地の使い道が先に見つかった空き地にかたまり、奥の広い空き地は芝生だけのまま"],
     ["v1", "案1 使い道を分ける", "何もない広い空き地に、ほかの空き地から運動場や公園を移したり、公園・祠・家庭菜園を置いたりする。名所のある区画は、名所のほかに運動場や公園を一つだけにして、あとは芝生と木にする。参考：住宅地の街区ごとに置かれる街区公園と、空き地を使った家庭菜園"],
     ["v2", "案2 奥にも家を建てる", "道から奥へ細い路地を通し、その両側と突き当たりに家を建てる。どの家も路地から玄関に行ける。残りの空き地には案1と同じように使い道を置く。名所のある区画には路地を通さず、使い道も一つだけ。参考：分譲地の行き止まりの路地（位置指定道路）"]]
S = [["山（6月）", "山", "2000-06-01"], ["正直（11月）", "正直", "2000-11-01"], ["健健（7月）", "健健", "2000-07-10"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>空き地を分け合う：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
