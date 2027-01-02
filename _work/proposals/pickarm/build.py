#!/usr/bin/env python3
"""Build the pickarm test page: v0 = 現在 (the merge49 chain: main + ... + fix_appletree2 --variant C), v1/v2 = fix_pickarm.py --variant 1/2 on it;
each written to page/ with the auto-build snippet before </body>, and page/index.html from the landing template (starts on 0 現在)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
BASE = pathlib.Path('/home/user/proposals/merge49/index.html')
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
TPL = pathlib.Path('/home/user/proposals/landing/pk/page/index.html')
D.mkdir(exist_ok=True)
VS = {'v0': BASE.read_text(encoding='utf8')}
for v in (1, 2):
    o = H / 'work' / f'v{v}.html'
    subprocess.run([sys.executable, H / 'fix_pickarm.py', '--variant', str(v), '--src', BASE, '-o', o], check=True, capture_output=True)
    VS[f'v{v}'] = o.read_text(encoding='utf8')
for k, t in VS.items():
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(k, len(t))
C = [["v0", "0 現在", "りんご園で実をつむ人の片方の手がずっと上にあがったまま止まっていて、笠のつばを通りぬけている。もう片方の手は実とかごの間を行き来するたびに長くなったり短くなったりする。かごは手で持たずに腰の横にうかんでいる"],
     ["v1", "案1 つんでかごへ", "腕を肩からひじと、ひじから手の二つに分け、長さは変えずに肩とひじだけで曲げる。片手で木の実に手をのばし、ひねってもぎとり、もう片方の手で前に持ちあげたかごへ入れて、腕を下ろす。少し休んで木を見上げ、次の実をさがす。届かない実はとらない。笠や頭や体に腕が入らない。かごはいつも手にさげている。参考：りんご狩りで、かごを片手にさげて実をもぐ人"],
     ["v2", "案2 ときどき持ちかえ", "「つんでかごへ」と同じ動きに、ときどきかごを体の前で反対の手に持ちかえて、もう片方の手で実をとる動きを加える。休むときの長さはその時どきでちがい、長く休むときは木のまわりを大きく見まわす。参考：果樹園で長い時間実をとる人が、手を休めるために持ちかえるようす"]]
S = [["林檎（秋）", "林檎", "2000-10-10"], ["果歩（秋）", "果歩", "2000-09-20"]]
idx = TPL.read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"),):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
import re
if len(re.findall(r'<title>[^<]*</title>', idx)) != 1:
    sys.exit('title')
idx = re.sub(r'<title>[^<]*</title>', '<title>りんご園の実をつむ人の腕：比べる</title>', idx)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
