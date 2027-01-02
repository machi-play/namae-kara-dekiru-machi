#!/usr/bin/env python3
"""Build the test page tunnelwalk/page: v0 = the app unchanged, v1 = 案1 歩道つきトンネル, v2 = 案2 人の通るトンネル, each with the auto-build
snippet before </body>, plus index.html with the cards (opens on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = H / 'page'
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_tunnelwalk.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "車のトンネルには歩道がなく、道の歩道はトンネルの入口の壁で行き止まり。歩く人はトンネルの前で引き返す。電車のトンネルは線路だけ。"],
     ["v1", "案1 歩道つきトンネル", "トンネルを少し横に広げて、両側に一段高い歩道と手すりをつける。道の歩道はそのまま中へ続き、歩く人は奥の暗がりへ入っていって見えなくなる。中から歩いて出てくる人もいる。壁には歩道を照らすだいだい色の明かりがあり、夜は光る。電車のトンネルは今のまま。参考：両側に歩道と手すりのある、山あいの道路トンネル"],
     ["v2", "案2 人の通るトンネル", "車のトンネルの両わきに、歩く人だけが通る小さなトンネルを並べて掘る。道の歩道はまっすぐ小さなトンネルへ続き、人が入っていって暗がりに消え、中から出てくる人もいる。天井には小さな明かりがあり、夜は光る。電車のトンネルは今のまま。参考：車道のトンネルの横に掘られた、歩く人専用のトンネル（人道トンネル）"]]
S = [["奈岩（春）", "奈岩", "2000-05-14"], ["陽峰（春）", "陽峰", "2000-05-17"], ["登山（春）", "登山", "2000-05-01"], ["谷峠（冬）", "谷峠", "2000-02-25"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>トンネルに人が入る：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok', D)
