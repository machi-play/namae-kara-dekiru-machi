#!/usr/bin/env python3
"""Build the test page jafont/page: v0 = main as it is, v1 = main + fix_jafont.py; each with the auto-build
snippet before </body>, plus index.html with the cards (starts on v1, town 花子 with the park sign 花公園)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    v1 = pathlib.Path(T) / 'v1.html'
    subprocess.run([sys.executable, H / 'fix_jafont.py', '--src', MAIN, '-o', v1], check=True, capture_output=True)
    for k, f in enumerate([MAIN, v1]):
        t = pathlib.Path(f).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "看板の字のフォントは機械まかせ。日本語の設定でない機械では、中国語の字の形になることがある"],
     ["v1", "案1 日本語のフォント優先", "看板や札の字は、日本語のフォントを先に選ぶ。参考：日本語のWebサイトのフォント指定"]]
S = [["花子（公園の看板）", "花子", "2000-05-01"], ["虎市（アーケード）", "虎市", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>看板の字のフォント：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
