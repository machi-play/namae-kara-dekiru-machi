#!/usr/bin/env python3
"""Build the test page winterbloom/page: v0 = the app as it is (main), v1..v4 = main + fix_winterbloom.py --variant 1..4, each with the auto-build snippet
before </body>, plus index.html with the cards (opens on 現在 and a January town)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(5):
        if k:
            subprocess.run([sys.executable, H / 'fix_winterbloom.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "現在", "冬になると、スタジアム前や公園の小さな花壇、タワーの広場の植えこみ、市役所前の木の植えますが、白い板のように見える。土も花も見えない"],
     ["v1", "パンジーとビオラ", "小さな花壇に、広場の花壇と同じパンジーとビオラ。黄、白、むらさき、オレンジがまとまって咲く。ふちは石のまま、上に細く雪。タワーの植えこみには赤い寒椿が咲く。参考：冬の駅前や公園の、パンジーとビオラの花壇"],
     ["v2", "シクラメン", "小さな花壇に、ガーデンシクラメン。赤、ピンク、白、赤むらさきの花が、もようのある濃い緑の葉の上に立つ。タワーの植えこみにはピンクのサザンカ。参考：冬の玄関先や花壇の、寒さに強いガーデンシクラメン"],
     ["v3", "クリスマスローズと水仙", "小さな花壇に、うつむいて咲くクリスマスローズ（白、くすんだむらさき、ピンク）と、まっすぐな葉の日本水仙（白い花に黄色い中心）。タワーの植えこみには白とうす紅のサザンカ。参考：冬の庭の、クリスマスローズと水仙の花壇"],
     ["v4", "寒椿の植えこみ", "小さな花壇に、低く丸く刈った寒椿。濃い緑の葉に赤とピンクの花が咲く。タワーの植えこみにも赤い寒椿。参考：冬の公園や道ばたの、寒椿の植えこみ"]]
S = [["勝浜（スタジアム前の花壇）", "勝", "2000-01-01"], ["花村（公園の花壇）", "花子", "2000-01-15"], ["塔町（タワーの広場の植えこみ）", "塔", "2000-01-01"], ["府野（市役所前の木の植えます）", "府", "2000-01-10"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>冬も花が咲く小さな花壇：比べる</title>'), ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
