#!/usr/bin/env python3
"""builds the comparison page tourcam/page/ (v0: main as it is, v1: fix_tourcam.py) from the landing template"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, 'page')
MAIN = '/home/user/name-town/index.html'
AUTOGO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
TPL = open('/home/user/proposals/landing/pk/page/index.html', encoding='utf-8').read()
C = [["v0", "0 現在", "案内でカメラが動くとき、コマごとに進み方が少しずつちがい、がたがたと細かくゆれて見える"],
     ["v1", "案1 なめらかな案内", "案内のカメラが、画面のコマに合わせて同じ調子で進む。止まる場所、動く時間、映し方は同じ。参考：ドローンのなめらかな空撮"]]
S = [["彩虹台", "彩虹", "2000-07-01"], ["嵯峨村", "嵯峨", "2000-11-01"], ["駅子台", "駅子", "2000-03-01"], ["台斗が丘", "台斗", "2000-06-01"]]
def rep(t, a, b):
    if t.count(a) != 1: sys.exit('template anchor x%d: %s' % (t.count(a), a[:60]))
    return t.replace(a, b)
os.makedirs(P, exist_ok=True)
v1 = os.path.join(P, 'v1.html')
subprocess.run([sys.executable, os.path.join(H, 'fix_tourcam.py'), '-o', v1], check=True)
for name, src in (('v0.html', MAIN), ('v1.html', v1)):
    t = open(src, encoding='utf-8').read()
    t = rep(t, '</body>', AUTOGO + '</body>')
    open(os.path.join(P, name), 'w', encoding='utf-8').write(t)
i = TPL.index('const C='); j = TPL.index('\nconst v=', i)
t = TPL[:i] + 'const C=' + json.dumps(C, ensure_ascii=False) + ';const S=' + json.dumps(S, ensure_ascii=False) + ';' + TPL[j:]
t = rep(t, 'k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')
t = t.replace(TPL[TPL.index('<title>'):TPL.index('</title>') + 8], '<title>なめらかな案内：比べる</title>')
open(os.path.join(P, 'index.html'), 'w', encoding='utf-8').write(t)
print('built', P)
