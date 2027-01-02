#!/usr/bin/env python3
"""増（と旧字の增）を、つちへんの行（丘の上の地形）から「大きな町」の行へ移す（ユーザー決定 12/11）。
usage: fix_zou.py [--check] --src SRC [-o OUT]   (never writes the main file)"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
R = [
 ("['圧域堰塊堪境均型坑壕墾坐塞在堺埼場壌垂塑増堆坪堵塗報坊堀埋壞壘塡增\ufa3a','つちへん（土）'",
  "['圧域堰塊堪境均型坑壕墾坐塞在堺埼場壌垂塑堆坪堵塗報坊堀埋壞壘塡\ufa3a','つちへん（土）'"),
 ("['大太広博寛宏富巨人千世多弥泰裕壮隆偉充紘弘京八万惣','ひろ,だい'",
  "['大太広博寛宏富巨人千世多弥泰裕壮隆偉充紘弘京八万惣増增','ひろ,だい'"),
]
a = argparse.ArgumentParser(); a.add_argument('--check', action='store_true'); a.add_argument('--src', required=True); a.add_argument('-o')
o = a.parse_args(); s = open(o.src, encoding='utf-8').read()
for old, new in R:
    n = s.count(old)
    if n != 1: sys.exit('anchor found %d times: %s' % (n, old[:40]))
if o.check: print('ok: 2 anchors found exactly once'); sys.exit(0)
if not o.o: sys.exit('-o OUT required')
if os.path.realpath(o.o) == MAIN: sys.exit('refusing to write the main file')
for old, new in R: s = s.replace(old, new, 1)
# each kanji in exactly one kanji row
assert s.count("増增','ひろ,だい'") == 1
open(o.o, 'w', encoding='utf-8').write(s); print('wrote', o.o)
