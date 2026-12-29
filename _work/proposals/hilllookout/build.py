#!/usr/bin/env python3
"""Test page for 丘の町にはいつも見晴らし公園 (hilllookout): v0 = main, v1 = fix_hilllookout.py; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
FIX = H / 'fix_hilllookout.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    for k in range(2):
        if k:
            o = pathlib.Path(T) / 'v.html'
            subprocess.run([sys.executable, FIX, '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body>')
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "見晴らし公園が出るのは、名前に「丘」「岡」「台」や「眺」「望」「景」などの字があるときだけ。「坂」「段」「陸」「野」などで丘の上の町になっても、見晴らし公園はない"],
     ["v1", "案1 丘の町にはいつも見晴らし公園", "丘の上の町には、いつもいちばん高い段に見晴らし公園を置く。名前が連れてきた名所はそのままで、見晴らし公園はそれに足される。高い段に場所がないときだけ置かない。参考：丘の上の住宅地のてっぺんにある見晴らしのいい公園（金沢の卯辰山公園の見晴らし台など）"]]
S = [["悠が丘", "悠太", "2000-06-01"], ["坂樹が丘", "坂樹", "1976-05-23"], ["段町", "段明", "1992-10-21"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>丘の町の見晴らし公園：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
