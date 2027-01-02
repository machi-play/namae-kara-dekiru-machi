#!/usr/bin/env python3
# builds the two private test pages (swing2/page, sakurafall/page): one full copy of the app per card, each made from the frozen main copy
# (work/index_orig.html) + fix_callout.py --variant 12 (the tap reactions the user is reviewing) + this item's script; card 0 = callout 12 unchanged.
# The page shell and the page-only hook are the callout page's own (callout/build_page.py). The app itself is never touched.
import hashlib, json, os, subprocess, sys, tempfile
sys.argv = sys.argv[:1]
sys.path.insert(0, '/home/user/proposals/callout')
import importlib.util
spec = importlib.util.spec_from_file_location('cbp_hook', '/home/user/proposals/callout/build_page.py')
SRC = open('/home/user/proposals/callout/build_page.py', encoding='utf-8').read()
HOOKDEF = SRC[SRC.index('HOOK ='):SRC.index("os.makedirs")]
ns = {'D': '/home/user/proposals/callout/'}; exec(HOOKDEF, ns); hook = ns['hook']
import fix_callout as F
ORIG = open('/home/user/proposals/swing2/work/index_orig.html', encoding='utf-8').read()
print('main copy md5', hashlib.md5(ORIG.encode()).hexdigest())
BASE = F.apply(ORIG, 12)
SHELL = open('/home/user/proposals/callout/src/page.html', encoding='utf-8').read()
def run(script, v, t):
    with tempfile.TemporaryDirectory() as d:
        i, o = d + '/i.html', d + '/o.html'; open(i, 'w', encoding='utf-8').write(t)
        subprocess.run([sys.executable, script, '--variant', str(v), '--src', i, '-o', o], check=True, stdout=subprocess.DEVNULL)
        return open(o, encoding='utf-8').read()
P = '/home/user/proposals/'
SW = {0: BASE}
for v in (1, 2):
    SW[v] = run(P + 'swing2/fix_swingtree.py', 1, run(P + 'swing2/fix_swing2.py', v, BASE))
SK = {0: BASE}
for v in (1, 2):
    SK[v] = run(P + 'sakurafall/fix_sakurafall.py', v, BASE)
DESC0 = SHELL[SHELL.index('<meta name="claude:search" content="')+36:SHELL.index('">', SHELL.index('claude:search'))]
CFG = {
 'swing2': {'desc': 'A private comparison page for a small 3D town toy: the park swing set, with only one seat swinging, and the swing set and a cherry tree moved apart.', 'title': '公園のブランコ：こぐのは片方だけ（と、桜の木とのすきま）', 'def': 1, 'towns': [['象友', '2000-04-10', '象友（公園・春）'], ['新帆', '2000-04-10', '新帆（児童公園・春）']],
   'cards': [[0, '現在', 'ふだんから二つの座席がどちらもゆれる。タップすると二つとも大きくゆれる。ブランコの枠が桜の冠に入り、反対の脚は幹のすぐ横', ''],
             [1, '片方だけ＋となりはかすかに', '青い座席だけがこぐようにゆれ、赤い座席は同じ間合いでほんの少しだけゆれる。タップすると近い方の座席だけ大きくゆれる。ブランコを少し右へ、桜を砂場の外の芝へ', '二人乗りのブランコで片方だけこいだとき、上の横棒を伝って空いた座席がかすかにゆれる・公園の遊具のまわりの安全な広さ'],
             [2, '片方だけ＋となりは止まったまま', '青い座席だけがゆれ、赤い座席は止まったまま。タップすると近い方の座席だけ大きくゆれる。ブランコと桜の位置は案1と同じ', '空いているブランコは止まっている・公園の遊具のまわりの安全な広さ']],
   'imgs': [['img/508_swing.gif', 'ブランコ（タップ）：現在／案1／案2'], ['img/508b_swing_tree.png', 'ブランコと桜：現在／直し']], 'pages': SW},
 'sakurafall': {'desc': 'A private comparison page for a small 3D town toy: how cherry petals fall when a cherry tree is tapped in spring.', 'title': '桜をタップしたときの花びらの散り方', 'def': 1, 'towns': [['新帆', '2000-04-10', '新帆（春）'], ['象友', '2000-04-10', '象友（春）']],
   'cards': [[0, '現在', '46枚の大きな四角い紙が一度に真下へ落ち、速く回り続け、地面で立ったまま回る。4秒でいっせいに消える', ''],
             [1, 'そよ風の花吹雪', '花びらの形の小さな16枚が、冠から一枚ずつはなれ、まちの風下へ流れながらゆっくり舞い落ちる。地面に平らに落ちて、一枚ずつ消える', '桜吹雪（そよ風で横へ流れる花びら）'],
             [2, 'はらはら', '9枚が一枚ずつ、左右にゆれながら（木の葉の落ち方）ゆっくり落ちる。風はほとんどなし。地面に平らに落ちて、一枚ずつ消える', '風のない日の散り際の桜（はらはらと舞う花びら）']],
   'imgs': [['img/509_sakura.gif', '桜（タップ）：現在／案1／案2']], 'pages': SK},
}
for k, c in CFG.items():
    d = P + k + '/page/'; os.makedirs(d + 'img', exist_ok=True)
    for v, t in c.pop('pages').items():
        open(d + 'v%d.html' % v, 'w', encoding='utf-8').write(hook(t))
    open(d + 'index.html', 'w', encoding='utf-8').write(SHELL.replace('__CFG__', json.dumps(c, ensure_ascii=False)).replace('<title>吹き出しで「どこを見ればいいか」（比較）</title>', '<title>' + c['title'] + '</title>').replace(DESC0, c['desc']))
    print('built', d)
