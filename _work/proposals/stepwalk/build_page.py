#!/usr/bin/env python3
"""Builds the private test page page/ (index.html, v0.html, v1.html, v2.html) for 「人が段差を上り下りする時の感じをもう少し滑らかに」,
from main (index_orig.html, md5 checked) + fix_stepwalk.py, on the comparison template /home/user/proposals/landing/pk/page/index.html.
  v0  0 現在: main as it is;  v1, v2: fix_stepwalk.py --variant 1, 2.  Each card page is the app with the autogo snippet before </body> (it builds the town of the #hash name|date)."""
import hashlib, json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = D + 'index_orig.html'
assert hashlib.md5(open(SRC, 'rb').read()).hexdigest() == '3486402fa2f80081e8dd4966133ddde5'
TPL = '/home/user/proposals/landing/pk/page/index.html'
AUTOGO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read().strip()
P = D + 'page/'
os.makedirs(P, exist_ok=True)

C = [
    ['v0', '0 現在', '歩道のふちや家の入口の段で、人の高さが一瞬でぽんと変わる。そのあいだ、片足が宙に浮いたり、段にめりこんだりする'],
    ['v1', '案1 なめらかに上り下り',
     '体の高さを一歩ぶんかけて、なめらかに上げ下げする。段が続く所では、一段ごとにかすかに上下しながら同じ調子でのぼる。'
     '足はそれぞれ自分の立つ面にとどき、前に出す足は段のふちを越えるときに持ち上がる。参考：歩道のふちに足をかけて上がる人'],
    ['v2', '案2 案1＋足どり',
     '案1に加えて、段の手前で歩はばを少し合わせ、段のふちのすぐ先に足をつく。上りは足をついてから体が上がり、少し前かがみ。'
     '下りは体を沈めながら足をおろし、やわらかく着地して、少しうしろに体を引く。段が続く所では歩はばを短く、少しゆっくり歩く。参考：駅の階段をのぼりおりする人'],
]
S = json.load(open(D + 'towns.json', encoding='utf-8'))


def card(h):
    assert h.count('</body>') == 1
    return h.replace('</body>', AUTOGO + '\n</body>')


main = open(SRC, encoding='utf-8').read()
open(P + 'v0.html', 'w', encoding='utf-8').write(card(main))
for v in (1, 2):
    tmp = P + '.v%d.tmp.html' % v
    r = subprocess.run([sys.executable, D + 'fix_stepwalk.py', '--variant', str(v), '--src', SRC, '-o', tmp], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    fixed = open(tmp, encoding='utf-8').read()
    os.remove(tmp)
    open(P + 'v%d.html' % v, 'w', encoding='utf-8').write(card(fixed))

t = open(TPL, encoding='utf-8').read()
i = t.index('const C=')
j = t.index(';\nconst v=', i)
t = t[:i] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + t[j:]
for a, b in [('<title>家の前の踊り場 案1：比べる</title>', '<title>段差の上り下り：比べる</title>'),
             ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(P + 'index.html', 'w', encoding='utf-8').write(t)
print('ok', P, [c[0] for c in C], [s[0] for s in S])
