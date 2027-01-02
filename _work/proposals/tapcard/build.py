#!/usr/bin/env python3
"""Build the test page tapcard/page: v0 = main as it is, v1/v2 = main + fix_tapcard.py --variant 1/2; each with the auto-build snippet before </body>,
plus index.html with the cards (from landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)


def put(k, t):
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(f'v{k}', len(t))


put(0, pathlib.Path(MAIN).read_text(encoding='utf8'))
with tempfile.TemporaryDirectory() as T:
    for v in (1, 2):
        o = pathlib.Path(T) / f'v{v}.html'
        subprocess.run([sys.executable, H / 'fix_tapcard.py', '--variant', str(v), '--src', MAIN, '-o', o], check=True, capture_output=True)
        put(v, o.read_text(encoding='utf8'))

C = [["v0", "0 現在", "動くものをタップすると、名前の小さな札だけが出る。説明のカードは、もう一度タップしたときに出て、動きの上にかぶさる。カードはものといっしょに動くので、字がゆれる"],
     ["v1", "案1 説明文まで出す＋カードを効果からよける",
      "タップしたらすぐ説明のカードが出る。カードは、ものと動きにかからない横か上か下に置いて、しっぽでものをさす。置いたら動かさない（画面を動かしたときだけ、すっと移る）ので、字はゆれない。参考：地図アプリで、ピンをかくさずに横に出るお店のカード"],
     ["v2", "案2 説明文は下にまとめる",
      "タップしたらすぐ説明が出る。説明は画面のはしの帯にまとめて出し、ものには小さな輪をつける。帯はふだん下で、ものが下のほうにあるときは上に出る。画面に止まっているので、字はゆれない。参考：博物館の音声ガイドの画面の説明の帯"]]
S = [["噴象（噴水・動物園）", "噴象", "2000-08-10"], ["炎帆（花火の船・夜）", "炎帆", "2000-07-10"], ["駅象（電車）", "駅象", "2000-08-10"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>タップしたときの説明のカード：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
