#!/usr/bin/env python3
"""Phone browsers lay a pale grey-white box over a tapped element that has tap handlers (the town canvas, buttons):
seen as a white veil flashing when the user taps a car. Turn that browser highlight off; the app's own ring and card stay.
usage: fix_taphl.py --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A='<style>\n'
B='<style>\n/* [taphl] no browser tap highlight (a pale box over the canvas on phones); the app marks a tap itself */\n*{-webkit-tap-highlight-color:transparent}\n'
def apply(t):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,B)
p=argparse.ArgumentParser();p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: apply(t);print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t));print('wrote',a.o)
