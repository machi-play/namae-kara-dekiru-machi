#!/usr/bin/env python3
# builds the private test page sakurafall/page from the frozen copy of the current main (work/index_main.html, merge42, which already has the tap reactions):
# v0 = that copy, v1/v2 = it + fix_sakurafall.py --variant N. The page shell and the page-only hook are the callout page's own (callout/build_page.py).
# The app itself is never touched.
import hashlib, json, os, subprocess, sys, tempfile
sys.argv = sys.argv[:1]
SRC = open('/home/user/proposals/callout/build_page.py', encoding='utf-8').read()
ns = {'D': '/home/user/proposals/callout/'}; exec(SRC[SRC.index('HOOK ='):SRC.index("os.makedirs")], ns); hook = ns['hook']
P = '/home/user/proposals/sakurafall/'
MAIN = open(P + 'work/index_main.html', encoding='utf-8').read()
print('main copy md5', hashlib.md5(MAIN.encode()).hexdigest())
SHELL = open('/home/user/proposals/callout/src/page.html', encoding='utf-8').read()
def run(v, t):
    with tempfile.TemporaryDirectory() as d:
        i, o = d + '/i.html', d + '/o.html'; open(i, 'w', encoding='utf-8').write(t)
        subprocess.run([sys.executable, P + 'fix_sakurafall.py', '--variant', str(v), '--src', i, '-o', o], check=True, stdout=subprocess.DEVNULL)
        return open(o, encoding='utf-8').read()
PAGES = {0: MAIN, 1: run(1, MAIN), 2: run(2, MAIN)}
DESC0 = SHELL[SHELL.index('<meta name="claude:search" content="')+36:SHELL.index('">', SHELL.index('claude:search'))]
C = {'desc': 'A private comparison page for a small 3D town toy: how cherry petals fall when a cherry tree is tapped in spring, readable from the overview and up close.',
     'title': '桜をタップしたときの花びらの散り方', 'def': 1, 'towns': [['新帆', '2000-04-10', '新帆（春）'], ['象友', '2000-04-10', '象友（春）']],
     'cards': [[0, '現在', '46枚の大きな四角い紙が一度に真下へ落ち、速く回り続け、地面で立ったまま回る。4秒でいっせいに消える', ''],
               [1, 'そよ風の花吹雪', '花びらの形の36枚が、冠のまわり全体から次々にはなれ、まちの風下へ流れながらゆっくり舞い落ちる。遠くから見ても見える大きさと桜色。地面に平らに落ちて、一枚ずつ消える', '桜吹雪（そよ風で横へ流れる花びら）'],
               [2, 'はらはら', '30枚が冠のまわりから一枚ずつ、左右にゆれながら（木の葉の落ち方）少し外へ広がって落ちる。風はほとんどなし。遠くから見ても見える大きさと桜色。地面に平らに落ちて、一枚ずつ消える', '風のない日の散り際の桜（はらはらと舞う花びら）']],
     'imgs': [['img/509_sakura.gif', '桜（タップ）：遠くから（ふだんの見え方）と近くから　現在／案1／案2']]}
d = P + 'page/'; os.makedirs(d + 'img', exist_ok=True)
for v, t in PAGES.items():
    open(d + 'v%d.html' % v, 'w', encoding='utf-8').write(hook(t))
open(d + 'index.html', 'w', encoding='utf-8').write(SHELL.replace('__CFG__', json.dumps(C, ensure_ascii=False)).replace('<title>吹き出しで「どこを見ればいいか」（比較）</title>', '<title>' + C['title'] + '</title>').replace(DESC0, C['desc']))
print('built', d)
