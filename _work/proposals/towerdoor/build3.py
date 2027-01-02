#!/usr/bin/env python3
"""Test page for the larger automatic door of the observation tower (towerdoor3): v0 = the app as it is (SRC, with towerbase 案1), v1/v2 = fix_towerdoor3.py --variant 1/2;
the auto-build snippet before </body>; the index from tools/page/template_index.html.   usage: build3.py SRC OUTDIR"""
import json, pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
SRC, D = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SNIP = (H.parent.parent / 'tools' / 'autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, str(H / 'fix_towerdoor3.py'), '--variant', str(k), '--src', str(SRC), '-o', str(D / 'tmp.html')], check=True, capture_output=True)
        t = (D / 'tmp.html').read_text(encoding='utf8'); (D / 'tmp.html').unlink()
    else:
        t = SRC.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "高くした土台に、前のままの小さなガラスのドア"],
     ["v1", "案1 大きい自動ドア（銀）", "ドアを1.5倍に（はば3.6m・高さ1.75m）。銀色のアルミのわく。ひさしを広く高くし、看板を上へ。参考：駅ビルやお店のアルミの自動ドア"],
     ["v2", "案2 大きい自動ドア（こげ茶）", "案1と同じ大きさで、わくがこげ茶（ブロンズ）色"]]
S = [["高町（5月・昼）", "高町", "2000-05-01"], ["夜高町（夜）", "夜高", "2000-05-01"]]
idx = (H.parent.parent / 'tools' / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>展望タワーの大きい自動ドア：比べる</title><meta name="claude:search" content="A comparison page for a 3D town app: the observation tower entrance as it is now and two proposals with a larger automatic sliding door (a silver frame and a dark bronze frame). Pick a proposal and a town with the buttons; the 3D town appears below and can be turned and zoomed.">')
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
