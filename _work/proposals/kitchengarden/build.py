#!/usr/bin/env python3
"""Test page for 家庭菜園を作り込む (kitchengarden): v0 = main + emptyblock 案1, v1/v2 = that + fix_kitchengarden.py --variant 1/2; autogo before </body>; index from landing/pk/page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
EB = H.parent / 'emptyblock' / 'fix_emptyblock.py'
FIX = H / 'fix_kitchengarden.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    b = pathlib.Path(T) / 'base.html'
    subprocess.run([sys.executable, EB, '--variant', '1', '--src', MAIN, '-o', b], check=True, capture_output=True)
    for k in range(3):
        if k:
            o = pathlib.Path(T) / 'v.html'
            subprocess.run([sys.executable, FIX, '--variant', str(k), '--src', b, '-o', o], check=True, capture_output=True)
        else:
            o = b
        t = o.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body>')
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
C = [["v0", "0 現在", "土に低い畝がならび、葉っぱの野菜とトマトの支柱が少しだけ。まちを見わたすと、茶色い地面にしか見えない"],
     ["v1", "案1 畝と支柱の菜園", "低い木のさくで囲んだ畑。黒いマルチをかけた畝、トマトとキュウリの支柱、葉もの、ネギ。奥に花、手前に水道とジョウロと道具箱。季節で育つ野菜が変わる。参考：住宅地の家庭菜園"],
     ["v2", "案2 貸し農園", "まん中の通路の両側に、小さな区画がならぶ。区画ごとに名札と、ちがう野菜。入り口に物置と水道。麦わら帽子の人が、しゃがんで世話をしている。参考：市民農園"]]
S = [["結（5月・春）", "結", "2000-05-07"], ["正（6月・夏）", "正", "2000-06-25"], ["希愛（10月・秋）", "希愛", "2000-10-14"], ["彗（2月・冬）", "彗", "2000-02-20"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
import re
tt = re.findall(r'<title>[^<]*</title>', idx)
if len(tt) != 1:
    sys.exit('title')
for o, n in [(tt[0], '<title>家庭菜園：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')
