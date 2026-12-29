#!/usr/bin/env python3
"""Test page for the lighthouse's lantern room (lantern): v0 = the app as it is (SRC), v1/v2 = fix_lantern.py --variant 1/2 on it; the auto-build snippet before </body>;
the index from tools/page/template_index.html.   usage: build.py SRC OUTDIR"""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, str(H / 'fix_lantern.py'), '--variant', str(k), '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
        t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    else:
        t = SRC.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "てっぺんは水色のつつ。中は見えない。手すりは柱だけ"],
     ["v1", "案1 ガラスの中にレンズ", "てっぺんをガラスばりの灯室にして、中に金色のレンズ（ランプ）が見える。黒いわくと手すり、屋根の先に赤い玉。タップするとレンズが2回光る。参考：送ってもらった灯台の絵の「灯室と手すり」"],
     ["v2", "案2 案1＋塔の窓", "案1に、塔の入口がわの小さな四角い窓を2つ足す（夜は窓にあかり）。参考：送ってもらった絵の「基本強化型」"]]
S = [["灯の町（5月・昼）", "灯", "2000-05-01"], ["夕灯の町（夕方）", "夕灯", "2000-05-01"], ["夜灯の町（夜）", "夜灯", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
import re
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>灯台のガラスの中：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the lighthouse as it is now and two proposals with a glazed lantern room showing the lamp inside. Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
