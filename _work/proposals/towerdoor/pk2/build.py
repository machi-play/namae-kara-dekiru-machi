#!/usr/bin/env python3
"""Test page for the observation tower door (towerdoor2): v0 = main, v1/v2 = fix_towerdoor2.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H.parent / 'fix_towerdoor2.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k in range(3):
    if k:
        subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "展望タワーの入口は、こい色のわくに、水色のガラスが2まいのドア"],
     ["v1", "案1 銀色の自動ドア", "銀色のアルミのわくの自動ドアにする。上に開け閉めの箱、両わきに動かないガラス、まん中に丸い「自動ドア」のシール、前にマット。参考：駅ビルやお店の自動ドア"],
     ["v2", "案2 こげ茶の自動ドア", "案1と同じ形で、わくをこげ茶色にする。参考：駅ビルやお店の自動ドア"]]
S = [["高町（5月）", "高町", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>展望タワーのドア：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
