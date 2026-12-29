#!/usr/bin/env python3
"""Build the test page for 壁ぞいの階段 (packet 15): v0 = main, v1 = fix_later_ground.py --part footlevel --top a, v2 = --top b;
each with the auto-build snippet before </body>, plus index.html from landing/pk/page."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H.parent / 'fix_later_ground.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
for k, top in enumerate([None, 'a', 'b']):
    if top:
        subprocess.run([sys.executable, FIX, '--part', 'footlevel', '--top', top, '--src', MAIN, '-o', H / 'tmp.html'], check=True, capture_output=True)
        t = (H / 'tmp.html').read_text(encoding='utf8'); (H / 'tmp.html').unlink()
    else:
        t = pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "階段のいちばん下が歩道より一段低い。壁の切れ目の角で笠石が途切れる。上の踊り場だけ階段より幅が広い"],
     ["v1", "案1 段を広げる", "下は歩道と同じ高さから上りはじめ、笠石は角を回る。階段の段を踊り場と同じ幅に広げる。参考：駅前や公園の、壁にそった広い外階段"],
     ["v2", "案2 踊り場を細く", "下と角は案1と同じ。踊り場を階段と同じ幅に細くし、手すりもいっしょに寄せる。参考：住宅地の擁壁にそった細い階段"]]
S = [["都子が丘", "都子", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>壁ぞいの階段：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
