#!/usr/bin/env python3
"""Builds the private test page page/ (index.html, v0.html, v1.html) for issue 492 (umbrellas too small; walkers go to the very end at the sea),
from main (index_3486.html, md5 checked) + fix_walkers.py, on the comparison template /home/user/proposals/landing/pk/page/index.html.
  v0  0 現在: main as it is;  v1: fix_walkers.py.  Each card page is the app with the autogo snippet before </body> (it builds the town of the #hash name|date).
(The earlier walkers pages and their builder are kept in work/before492/.)"""
import hashlib, json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = D + 'index_3486.html'
assert hashlib.md5(open(SRC, 'rb').read()).hexdigest() == '3486402fa2f80081e8dd4966133ddde5'
TPL = '/home/user/proposals/landing/pk/page/index.html'
AUTOGO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read().strip()
P = D + 'page/'
os.makedirs(P, exist_ok=True)

C = [
    ['v0', '0 現在', '傘が人にくらべて小さい。海で行き止まりになる道では、人が海ぎわのいちばん端まで歩いていく'],
    ['v1', '案1 大きな傘・海の手前で引き返す',
     '傘を肩はばの倍ほどに広げ、すれちがう時は傘を外へ傾けてよける。海で行き止まりの道では、車止めのあたりで足をゆるめ、少し海をながめてから引き返す。'
     '参考：雨の日の長傘、江戸しぐさの「傘かしげ」、岸壁で海を見てから戻る散歩の人'],
]
S = [['港（夏・日傘）', '港', '2000-07-01'], ['雪（雪の日の傘）', '雪', '2000-01-01'], ['冬（雪の坂の町）', '冬', '2000-02-01']]


def card(h):
    assert h.count('</body>') == 1
    return h.replace('</body>', AUTOGO + '\n</body>')


main = open(SRC, encoding='utf-8').read()
tmp = P + '.v1.tmp.html'
r = subprocess.run([sys.executable, D + 'fix_walkers.py', '--src', SRC, '-o', tmp], capture_output=True, text=True)
assert r.returncode == 0, r.stdout + r.stderr
fixed = open(tmp, encoding='utf-8').read()
os.remove(tmp)
open(P + 'v0.html', 'w', encoding='utf-8').write(card(main))
open(P + 'v1.html', 'w', encoding='utf-8').write(card(fixed))

t = open(TPL, encoding='utf-8').read()
i = t.index('const C=')
j = t.index(';\nconst v=', i)
t = t[:i] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + t[j:]
for a, b in [('<title>家の前の踊り場 案1：比べる</title>', '<title>傘の大きさと海の行き止まり：比べる</title>'),
             ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(P + 'index.html', 'w', encoding='utf-8').write(t)
print('ok', P, [c[0] for c in C], [s[0] for s in S])
