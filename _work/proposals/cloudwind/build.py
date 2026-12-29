#!/usr/bin/env python3
"""Build the test page cloudwind/page: v0 = main as it is, v1..v3 = fix_cloudwind.py --variant 1..3; each with the auto-build
snippet before </body>, plus index.html with the cards (the index of landing/pk/page with this page's cards and towns)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_cloudwind.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "雲が島のまわりを回り、半分は反対まわりに動く"],
     ["v1", "案1 西からの風", "雲がみんな同じ風にのって、西から東へまっすぐ流れる。島の上を通りすぎ、遠くで見えなくなって、また西の遠くからやってくる。低い雲ほど少し速い。参考：偏西風で西から東へ流れる日本の空の雲"],
     ["v2", "案2 同じ向きに回る", "今と同じように島のまわりを回るが、全部の雲が同じ向きに回る。低い雲ほど少し速く、ゆっくり追いこしていく。参考：低気圧のまわりを反時計回りに吹く風"],
     ["v3", "案3 季節の風", "案1と同じくまっすぐ流れるが、風の向きが季節で変わる。冬は北西から少し速く、夏は南東からゆっくり、春と秋は西から。参考：冬の北西の季節風と、夏の南東の季節風"]]
S = [["雲平（春の昼）", "雲平", "2000-04-01"], ["空太（夏の昼）", "空太", "2000-07-01"], ["雲子（冬の昼）", "雲子", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>雲の流れ方：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
