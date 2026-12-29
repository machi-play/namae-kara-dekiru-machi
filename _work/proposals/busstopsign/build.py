#!/usr/bin/env python3
"""Build the test page busstopsign/page: v0 = main as it is, v1..v3 = main + fix_busstopsign.py --variant N; each with the auto-build
snippet before </body>, plus index.html with the cards (the switcher of landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
VARIANTS = [0, 1, 2, 3]

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for v in VARIANTS:
        subprocess.run([sys.executable, H / 'fix_busstopsign.py', '--variant', str(v), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "細い柱の上に丸い板がのった、おもちゃのようなバス停の標識"],
     ["v1", "町の路線バス", "丸いコンクリートの重りの台に柱を立て、目の高さに時刻表の箱、上に緑のふちの丸い板（バスの絵と停留所の名前）。参考：都市の路線バスの、動かせる停留所の標識"],
     ["v2", "いなかのバス停", "四角いコンクリートの台に柱を立て、上にたて長の白い板（バスの絵と、たて書きの停留所の名前）、下に小さな屋根つきの古びた時刻表。参考：地方の路線バスの停留所"],
     ["v3", "あかりのつく標識", "平たい細い柱に、厚い丸い板と縦長の時刻表。夕方と夜は中から明るく光る。参考：新しい都市のバス停の、内照式の時刻表と標識"]]
S = [["陽斗（春の昼）", "陽斗", "2000-05-01"], ["三陽（夜）", "三陽", "2000-05-01"], ["翔奈（冬）", "翔奈", "2000-01-01"], ["線線（駅前のバス停も）", "線線", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>バス停の標識：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
