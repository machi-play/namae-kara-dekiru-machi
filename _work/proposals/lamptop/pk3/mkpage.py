#!/usr/bin/env python3
# build the test page: index.html from the landing/pk template, v0 (merge49 candidate) and v1-v3 (fix_lamptop3 3/5/6), each with the autogo snippet
import json, shutil
P = '/home/user/proposals/lamptop/pk3/'
T = open('/home/user/proposals/landing/pk/page/index.html', encoding='utf-8').read()
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
C = [["v0", "0 現在", "夕方と夜、街灯の頭のよこに丸い光の玉がうかび、頭の上まで明るく見える。車のライトも、車の外に丸い光の玉が出ている"],
     ["v1", "向きのある光", "街灯は頭の下からだけ光が出て、上から見ると頭は暗いまま。足もとの地面に丸く光がおちる。車の前のライトは前から見たときだけまぶしく、赤いライトは後ろから見たときだけ小さく光る。車の前の道路を、ライトの光が照らす。参考：夜の住宅街で、下だけを照らす街灯と、車のヘッドライトが前の道路を照らすようす"],
     ["v2", "少し弱く", "向きのある光と同じ形で、光を少し弱くする。街灯の足もとの光は小さくして、柱の立つ歩道の上だけにおとし、車道には広げない。車の前の光は、車のすぐ前が一番明るく、先のほうはぼんやり消える。参考：歩道だけを照らす住宅街の街灯と、夜道で見る車のロービーム"],
     ["v3", "はっきり弱く", "「少し弱く」と同じ形で、明るさをはっきり弱くする。街灯の下のまぶしさ、足もとの光、車の前の光が、どれもおだやかになる。参考：明かりのひかえめな、夜の静かな住宅街"]]
S = [["夕子（夕方）", "夕子", "2000-10-01"], ["月子（夜）", "月子", "2000-03-01"], ["夜川（冬の夜）", "夜川", "1990-01-10"]]
i, j = T.index('const C='), T.index('\nconst v=')
T = T[:i] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + ';' + T[j:]
a, b = T.index('<title>'), T.index('</title>')
T = T[:a] + '<title>街灯と車のライト「向きのある光」：比べる</title>' + T[b + 8:]
assert T.count('k=C.some(c=>c[0]===a)?a:C[1][0]') == 1
T = T.replace('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')
open(P + 'page/index.html', 'w', encoding='utf-8').write(T)
for k, f in (('v0', 'base49b.html'), ('v1', 'app3.html'), ('v2', 'app5.html'), ('v3', 'app6.html')):
    h = open(P + f, encoding='utf-8').read()
    assert h.count('</body>') == 1
    open(P + 'page/' + k + '.html', 'w', encoding='utf-8').write(h.replace('</body>', GO + '</body>'))
print('ok')
