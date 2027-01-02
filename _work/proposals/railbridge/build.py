#!/usr/bin/env python3
"""Test page for the railway bridge (B18, B19): v0 = the app as it is (SRC), v1/v2 = fix_railbridge.py --variant 1/2 on it (new piers, sleepers one colour, no guard rails);
the auto-build snippet before </body>; the index from tools/page/template_index.html.   usage: build.py SRC OUTDIR"""
import json, pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, str(H / 'fix_railbridge.py'), '--variant', str(k), '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
        t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    else:
        t = SRC.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "川をわたる線路は、今のアプリのまま"],
     ["v1", "案1 板のけたの橋", "線路の下に板のようなけたが通る、低い橋。橋脚は川から立ち上がる壁の形。枕木は全部こげ茶。内がわの補助のレールはなし"],
     ["v2", "案2 低いトラスの橋", "線路の両わきに低いトラス（三角の骨組み）がある橋。橋脚、枕木、補助のレールは案1と同じ"]]
S = [["駅橋の町（5月）", "駅橋", "2000-05-01"], ["駅川の町（5月）", "駅川", "2000-05-01"], ["冬の駅橋の町（1月）", "駅橋", "2000-01-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>線路の橋：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the railway bridge over the river as it is now and two proposals (a plate girder bridge and a low truss bridge) with new piers standing in the water. Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
