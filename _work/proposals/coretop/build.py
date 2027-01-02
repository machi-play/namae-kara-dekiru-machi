#!/usr/bin/env python3
"""Test page for the core top of the tower under construction (新しいビルの工事): v0 = main, v1/v2/v3 = fix_coretop.py --variant 1/2/3;
autogo before </body>; index adapted from estar/pk/build.py (same landing/pk/page/index.html base)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_coretop.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in range(4):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "工事中のビルのいちばん上に、何もない灰色の箱が出ている"],
     ["v1", "案1 工事中らしくする", "箱を、つくりかけのコンクリートの壁にする。中は空洞で、上に鉄筋が出て、外に木の型枠と支えがつく。参考：工事中のビルの、先にのびるコンクリートの芯"],
     ["v2", "案2 箱をなくす", "箱をなくして、いちばん上の床から何も出ないようにする"],
     ["v3", "案3 一段積み上げ中", "箱をなくして、上にもう一階を組み立て中にする。柱とはりが立ち、クレーンが運ぶのと同じ床の板が、奥から並んでいる。一枚分あいたところへ、クレーンが次の板を下ろす。参考：組み立て中のビルで、柱の上にクレーンが床の板をのせていくところ"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>工事中のビルのてっぺん：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
