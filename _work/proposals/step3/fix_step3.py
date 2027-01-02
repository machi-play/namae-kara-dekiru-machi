#!/usr/bin/env python3
"""Intro step 3 (two-person) = 「川をはさんで／橋がふたつのまちをつなぐ」 (user 12/10); step 2 (two-person) = 「ふたりの名前の意味から、ちがうふたつのまちができる」 (user 12/10),
and a <wbr> between the two halves of every intro step so Safari can wrap them (it does not break after 、 between nowrap runs).
Exact-once. usage: fix_step3.py [--check] [--src FILE] -o OUT"""
import argparse,re,sys
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--src',default='/home/user/name-town/index.html');p.add_argument('-o');a=p.parse_args()
s=open(a.src,encoding='utf8').read()
R=[('<li><b>3</b><span><i>まちの真ん中に川が流れ、</i><i><em>名所</em>はひとりにひとつずつ</i></span></li>',
    '<li><b>3</b><span><i>川をはさんで</i><i><em>橋</em>がふたつのまちをつなぐ</i></span></li>'),
   ('<li><b>2</b><span><i>ふたりの名前の意味が合わさって、</i><i class="blk"><em>ひとつのまち</em>を作る</i></span></li>',
    '<li><b>2</b><span><i>ふたりの名前の意味から、</i><i class="blk"><em>ちがうふたつのまち</em><wbr>ができる</i></span></li>'),
   ('.isteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%}',
    '.isteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%}@media(max-width:740px){.isteps{grid-template-columns:1fr}}/* three columns are too narrow for a step\'s unbroken half-line below 741px: the steps stack, as on a phone */')]
bad=0
for o,n in R:
    c=s.count(o);print(f'{c}x {o[:16]}');bad|=c!=1;s=s.replace(o,n)
i0=s.find('<ol class="isteps v1">');i1=s.find('</ol>',s.find('<ol class="isteps v2">'))
if i0<0 or i1<0 or s.count('<ol class="isteps v1">')!=1:bad=1
else:
    blk=s[i0:i1];k=blk.count('</i><i');print(f'{k}x </i><i in steps (expect 6)');bad|=k!=6
    s=s[:i0]+blk.replace('</i><i','</i><wbr><i')+s[i1:]
if bad:sys.exit('anchor mismatch')
if a.check:sys.exit(0)
if not a.o:sys.exit('give -o OUT')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)
