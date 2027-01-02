#!/usr/bin/env python3
"""Test page for 祠をていねいに: v0 = main before lotscale, v1 = with fix_lotscale.py --variant 1 (main itself once merged), v2/v3/v4 = that + fix_hokora.py --variant 1/2/3;
each with the auto-build snippet before </body>; index.html with the cards (index from landing/pk/page, as landing/pk5/build.py)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
P = H.parent.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

# main now carries lotscale v1 (merged in merge48): then v0 is the main from before that merge (the 現在 of the old sheet), v1 is main itself
OLD = '/home/user/name-town/index_before_merge48.html'
merged = subprocess.run([sys.executable, H.parent / 'fix_lotscale.py', '--check', '--src', MAIN], capture_output=True).returncode != 0
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    if merged:
        L1 = pathlib.Path(MAIN)
    else:
        subprocess.run([sys.executable, H.parent / 'fix_lotscale.py', '--variant', '1', '--src', MAIN, '-o', T / 'l.html'], check=True, capture_output=True)
        L1 = T / 'l.html'
    for k in range(5):
        if k == 0:
            src = pathlib.Path(OLD if merged else MAIN)
        elif k == 1:
            src = L1
        else:
            subprocess.run([sys.executable, H / 'fix_hokora.py', '--variant', str(k - 1), '--src', L1, '-o', T / 'h.html'], check=True, capture_output=True)
            src = T / 'h.html'
        t = src.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', src.name, len(t))

C = [["v0", "0 現在", "鳥居は人がくぐれない高さ。祠は茶色の箱に屋根をのせた形で、石の台は低く、灯籠はわきにひとつ"],
     ["v1", "案1 実物大", "鳥居を人がくぐれる高さにする。祠と灯籠は今のまま。参考：町なかの小さな神社の鳥居"],
     ["v2", "祠案1 ていねいな祠", "案1の鳥居に、大きな切妻屋根の木の祠をのせる。屋根の前は二本の柱でささえる。格子の扉、うすい茶色の板のかべ、小さな縁と階段、さい銭箱。石の台は段をひとつふやして、ふちを少し明るい石に。鳥居から祠まで敷石、両わきに石灯籠がふたつ、夜は火がともる。参考：町なかの小さな祠、路傍の祠"],
     ["v3", "祠案2 お稲荷さんふう", "祠案1に、赤いよだれかけの白いきつねを左右にひとつずつ置き、鳥居と祠の前にしめ縄と紙垂をつける。参考：町かどの稲荷の祠"],
     ["v4", "祠案1に紙垂", "祠案1に、白い紙垂だけをつける。鳥居の下の横木と祠の前の屋根の下に細い縄をはり、紙垂を下げる。きつねと太いしめ縄はつけない。参考：町なかの小さな祠の紙垂"]]
S = [["都子", "都子", "2000-05-01"], ["港（7月）", "港", "2000-07-10"], ["健健（7月）", "健健", "2000-07-10"], ["陽翔", "陽翔", "2000-05-01"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>祠をていねいに：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
