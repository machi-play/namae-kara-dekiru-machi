#!/usr/bin/env python3
"""Build pk7: v7..v10 = 案6 (fix_appletree.py on main) + fix_appletree2.py --variant A/B/C/D, written to pk7/ as they are and to pk7/page with the
auto-build snippet before </body>, with v0 (main) and v6 (案6) for comparison, plus page/index.html with the cards (starts on 案A, the 林檎 town in autumn)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
subprocess.run([sys.executable, L / 'fix_appletree.py', '--src', MAIN, '-o', H / 'v6.html'], check=True, capture_output=True)
VS = {'v0': MAIN, 'v6': H / 'v6.html'}
for k, v in zip(('v7', 'v8', 'v9', 'v10'), 'ABCD'):
    subprocess.run([sys.executable, L / 'fix_appletree2.py', '--variant', v, '--src', H / 'v6.html', '-o', H / f'{k}.html'], check=True, capture_output=True)
    VS[k] = H / f'{k}.html'
for k, f in VS.items():
    t = pathlib.Path(f).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(k, len(t))

C = [["v0", "0 現在", "りんご園の人は止まったまま。秋は実をつむ人、夏は木を見上げる人"],
     ["v6", "案6 りんごを木になじませる", "りんごを小さくし、葉のかたまりの表面に半分ほどうめて、たがいにはなしてつけた。いくつかは葉の下にぶら下がる。実をつむ人は木に本当にあるりんごに手をのばし、とったあとはしばらく空いて、また実る。今のテスト"],
     ["v7", "案A 表にのせる", "りんごを葉の表面にのせる。葉にうまるのはほんの少しだけ（1割ほど）で、少し大きくしたので、はっきり見える。実をつむ人の側では、葉の下にくっついている。参考：絵本のりんごの木"],
     ["v8", "案B 少なく大きく、絵本ふう", "りんごを1本に6〜8こに減らし、大きく、つやのある赤い丸にした。どれにも小さな軸と葉がつく。葉の上と横に、ばらばらにのせる。かごや直売所のりんごも同じ形になる。参考：Quaternius の無料のりんごの木、ゲームのりんごの木"],
     ["v9", "案C ぶら下がる", "りんごは葉にうめず、葉のかたまりの下のふちから、短い軸でぶら下がる。歩く人の通り道の上にはさげない。参考：実際のりんご園の木（実は枝の下にさがる）"],
     ["v10", "案D のせる＋さげる", "葉の上に少しだけのせたりんごと、下のふちから短い軸でぶら下がるりんごを組み合わせる。上から見ても下から見てもりんごが見える。参考：絵本のりんごの木と、実際のりんご園の木"]]
S = [["秋", "2000-10-10"], ["夏", "2000-07-20"]]
idx = (L / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + ',N="林檎"' + idx[b:]
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[2][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = '<title>りんご園の人：比べる</title>', '<title>りんごの木のりんご：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')
