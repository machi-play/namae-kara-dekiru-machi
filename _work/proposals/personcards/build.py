#!/usr/bin/env python3
"""Build the test page personcards/page: v0 = main as it is, v1 = main + fix_personcards.py, v2 = main + fix_lmpeople.py + fix_personcards.py
(skipped, with a note, when lmpeople's script does not run); each with the auto-build snippet before </body>, plus index.html with the cards."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
LMP = '/home/user/proposals/lmpeople/fix_lmpeople.py'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)


def put(name, src):
    t = pathlib.Path(src).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / name).write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(name, len(t))


C = [["v0", "0 現在", "どの人をタップしても「まちの人」が出る"],
     ["v1", "案1 人ごとのカード", "名所にいる人は、その場所に合ったカードが出る。参考：動物園の来園者、お寺の参拝客、駅のホームで電車を待つ人のように、その場所で何をしている人かを短く書く"]]
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    put('v0.html', MAIN)
    subprocess.run([sys.executable, H / 'fix_personcards.py', '--src', MAIN, '-o', T / 'v1.html'], check=True, capture_output=True)
    put('v1.html', T / 'v1.html')
    r = subprocess.run([sys.executable, LMP, '--src', MAIN, '-o', T / 'lm.html'], capture_output=True, text=True)
    if r.returncode == 0:
        subprocess.run([sys.executable, H / 'fix_personcards.py', '--src', T / 'lm.html', '-o', T / 'v2.html'], check=True, capture_output=True)
        put('v2.html', T / 'v2.html')
        C.append(["v2", "案1＋人の動き", "案1に、名所の人が歩いたりお参りしたりする修正をあわせたもの。公園・学校・病院に来る人にもカードが出る。お参りしている人は「手を合わせています」"])
    else:
        (D / 'v2.html').unlink(missing_ok=True)
        print('v2 skipped: fix_lmpeople.py failed:', (r.stderr or r.stdout).strip().splitlines()[-1:])

S = [["動物園と商店街", "虎市", "2000-05-01"], ["お寺と温泉街", "寺泉", "2000-05-01"], ["病院と駅", "健駅", "2000-05-01"],
     ["野外ステージとお城", "音城", "2000-05-01"], ["噴水広場と図書館", "珠読", "2000-05-01"], ["工事とハートの広場", "新愛", "2000-05-01"],
     ["市役所と湖のボート", "央湖", "2000-05-01"], ["ふれあい牧場", "虎村", "2000-05-01"], ["見晴らし台", "丘望", "2000-05-01"],
     ["展望タワー", "塔望", "2000-05-01"], ["公園と学校（案1＋人の動き）", "子学", "2000-05-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>人のカード：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')
