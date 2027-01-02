#!/usr/bin/env python3
"""Builds page_pop/ from the current main: v0 = fix_foodstall 2 + fix_stallkeeper 2 (the chosen 案2 as it was),
v1 = fix_foodstall 4 + fix_stallkeeper 4 (the same with the finer popcorn machine). Reuses build_pages.py's hook, near view and marker."""
import pathlib, subprocess, sys
D = pathlib.Path('/home/user/proposals/staff')
src = (D / 'build_pages.py').read_text().split("\nW = D / 'work'")[0].replace("SRC = D / 'index_orig.html'", "SRC = pathlib.Path('/home/user/name-town/index.html')")
ns = {'__name__': 'bp'}
exec(src, ns)
ns['CAT'] = D / 'work/catsrc2/build_page.py'  # the catalog builder for the current main, with the same two close-view hooks
W = D / 'work'
# v0 and v1 with the staff helper as it was (staff_helper.py.bak_before_slim), v2 = v1 with the slimmer body (the current staff_helper.py)
import shutil
H, HB, HS = D / 'staff_helper.py', D / 'staff_helper.py.bak_before_slim', D / 'work/staff_helper_slim.py'
def chain(v, tag):
    subprocess.run([sys.executable, '/home/user/proposals/foodstall/fix_foodstall.py', '--variant', str(v), '-o', str(W / f'pop_fs{v}.html')], check=True)
    subprocess.run([sys.executable, str(D / 'fix_stallkeeper.py'), '--variant', str(v), '--src', str(W / f'pop_fs{v}.html'), '-o', str(W / f'pop_sk{v}{tag}.html')], check=True)
shutil.copy(H, HS)
try:
    shutil.copy(HB, H); chain(2, ''); chain(4, '')
finally:
    shutil.copy(HS, H)
chain(4, 'slim')
ns['page']('page_pop', '野外ステージ', ns['NEAR_STALL'], {0: W / 'pop_sk2.html', 1: W / 'pop_sk4.html', 2: W / 'pop_sk4slim.html'}, ns['mark_stall'])
h = (D / 'page_stall/index.html').read_text()
a = h[h.index('const V=['):h.index('];\nconst P=') + 1]
h = h.replace(a, "const V=[['v0','0 現在','ポップコーンのマシンは赤と黄色の箱'],['v1','案1 細かいポップコーンマシン','球場や映画館の売店のマシン：ガラスのケースに小さな粒がぎっしり、上から下がる鉄のなべ（粒はなべの中）、赤い屋根と黄色い看板'],['v2','案1＋店の人を細く','案1に加えて、店の人の胴体を少し細くする（商店街の店員も同じ）。参考：売店の店員の立ち姿']]")
h = h.replace('<title>野外ステージの屋台の店主：比べる</title>', '<title>屋台のポップコーンマシン：比べる</title>').replace('title="野外ステージの屋台の店主"', 'title="屋台のポップコーンマシン"')
h = h.replace("P.some(q=>q[0]===b)?b:'春-昼-far'", "P.some(q=>q[0]===b)?b:'春-昼-near'")
import re
h = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="3Dのまちの野外ステージにあるホットドッグ・ポップコーンの売店で、ポップコーンを作るマシンを細かく作った案を、今のものと見比べるテストページ。">', h)
(D / 'page_pop/index.html').write_text(h)
print('ok')
