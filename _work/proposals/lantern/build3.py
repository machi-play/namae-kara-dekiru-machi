#!/usr/bin/env python3
"""Test page comparing three frame colours of the simple lighthouse (案3, roof #b42a2a, glass #7fc3e6): v1..v3 = fix_lantern.py --variant 3 with each frame colour, as the app
would be (no test hooks); the auto-build snippet before </body>; the index from tools/page/template_index.html.   usage: build3.py SRC OUTDIR"""
import json, pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
V = [["v1", "1 青みの濃い灰", "#3d4552", "わくと手すりが青みの濃い灰色。いちばんくっきり"], ["v2", "2 茶色みの濃い灰", "#3e3832", "わくと手すりが少しあたたかい濃い灰色"], ["v3", "3 明るい灰", "#e0e0e0", "わくと手すりが明るい灰色。やさしく軽い感じ"]]
for k, _, fr, _ in V:
    subprocess.run([sys.executable, str(H / 'fix_lantern.py'), '--variant', '3', '--frame', fr, '--roof', '#b42a2a', '--lens', '#7fc3e6', '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
    t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [[k, n, d + '（' + fr + '）。ぼうしは深い赤、灯室は水色のガラス風'] for k, n, fr, d in V]
S = [["灯の町（5月・昼）", "灯", "2000-05-01"], ["夕灯の町（夕方）", "夕灯", "2000-05-01"], ["夜灯の町（夜）", "夜灯", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>灯台のわくの色：3つを比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the same lighthouse with three colours of its lantern frame and railing (a blue dark grey, a warm dark grey, a light grey). Pick one and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
o = "k=C.some(c=>c[0]===a)?a:C[1][0]"
if idx.count(o) != 1:
    sys.exit('anchor')
(D / 'index.html').write_text(idx.replace(o, "k=C.some(c=>c[0]===a)?a:C[0][0]"), encoding='utf8')
print('ok')
