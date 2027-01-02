#!/usr/bin/env python3
"""Build the test page pk/page for the winter heart-plaza flowerbed: v0 = main, v1..v3 = fix_heartbed.py --variant 1..3,
each with the auto-build snippet before </body>, plus index.html (cards like landing/pk5)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'pk' / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_heartbed.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "大きさのそろわない丸い葉ボタンが、ばらばらに重なっている"],
     ["v1", "案1 びっしり", "小さな葉ボタンを、すきまなく列をずらして植える。参考：1月の市役所や公園の紋章花壇"],
     ["v2", "案2 ビオラ入り", "葉ボタンを升目に植えて、あいだに小さなビオラを入れる。参考：冬の寄せ植え花壇"],
     ["v3", "案3 すきまに雪", "案1と同じ並びで、葉ボタンのあいだにだけ、うすく雪が残る。参考：少し雪が降ったあとの花壇"]]
S = [["愛（1月）", "愛", "2000-01-01"], ["心（2月）", "心", "2000-02-01"]]
L = H.parent / 'landing'
idx = (L / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>冬のハートの広場の花壇：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
