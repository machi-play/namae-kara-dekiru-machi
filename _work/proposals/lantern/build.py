#!/usr/bin/env python3
"""Test page for the lighthouse's lantern room (lantern): v0 = the app as it is (SRC), v1 = fix_lantern.py --variant 3 on it (the simple one, after the user's picture); the auto-build snippet before </body>;
the index from tools/page/template_index.html.   usage: build.py SRC OUTDIR"""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
for k in range(2):
    if k:
        subprocess.run([sys.executable, str(H / 'fix_lantern.py'), '--variant', '3', '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
        t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    else:
        t = SRC.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "てっぺんは水色のつつ。手すりは柱だけ。塔に窓はない"],
     ["v1", "案 シンプル（送ってもらった絵）", "灯室は、昼はうすい水色のガラス、夕方と夜はあたたかく光るつつ。黒いわく。黒い手すり、少し広い赤いとんがり屋根と小さな先っぽ。塔に青い小さな窓が2つ。タップすると灯室が2回光る。参考：送ってもらった灯台の絵"]]
S = [["灯の町（5月・昼）", "灯", "2000-05-01"], ["夕灯の町（夕方）", "夕灯", "2000-05-01"], ["夜灯の町（夜）", "夜灯", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
import re
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>灯台のガラスの中：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the lighthouse as it is now and two proposals with a glazed lantern room showing the lamp inside. Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
