#!/usr/bin/env python3
"""Test page for the station line's ends: v0 = main as it is, v1/v2 = main + fix_trackends.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_trackends.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(3):
        if k:
            subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
END = "駅は終点で、ホームの先に車止め。反対がわは、高い所があればトンネルに入り、なければ島のはしまで続いて島の外へ出る。川が線路にそって流れる駅では、町の中で行きどまりになっていた線路はなくし、"
OUT = "島のはしで外へ出ていく電車は、切れたところから中が見えず、中までつまった電車に見える。"
C = [["v0", "0 現在", "線路は駅の先で車止めで終わり、反対がわは丘があればトンネルに入り、なければ島のはしまで行く。川が線路にそって流れる駅では、両はしとも車止めで、どこにもつながっていない。島のはしで外へ出ていく電車は、切れたところから中が見える"],
     ["v1", "案1a 鉄の桁の橋", END + "低い鉄橋で川の上をわたって島の外へ出る。鉄橋は、岸の橋台と川の中に立つコンクリートの橋脚の上に、赤茶色の鉄の桁をわたしたもの。わきに手すりつきの通路がある。" + OUT + "参考：ローカル線の川ぞいの鉄橋（上路プレートガーダー橋）"],
     ["v2", "案1b トラスの橋", END + "低い鉄橋で川の上をわたって島の外へ出る。鉄橋は、岸の橋台と川の中に立つコンクリートの橋脚の上に、線路の両がわに三角の鉄の骨組みが立つ灰色の橋をわたしたもの。" + OUT + "参考：ローカル線に多い低いトラス橋（ポニーワーレントラス）"]]
S = [["駅香（川ぞいの駅・鉄橋）", "駅香", "2000-05-01"],
     ["駅一 1月（川ぞいの駅・冬）", "駅一", "2000-01-01"],
     ["駅一 7月（島のはしへ出る線）", "駅一", "2000-07-01"],
     ["駅前野（トンネルに入る線）", "駅前野", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>線路のはし：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
