#!/usr/bin/env python3
"""[monktap] A tap on the temple's monk rings the bell too (user: 「お坊さんを押しても鐘をついてほしい」). Before, only a
tap on the bell itself (within .3 of its axis) rang it; a tap on the monk opened his card and nothing moved.
His card is his own (person_monk: 鐘つきのお坊さん) instead of the townsperson's.
The monk's group knows its bell (userData.bellOf); poke rings it when the tapped thing is inside that group.
Usage: fix_monktap.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("sk.userData.shumoku=1;sk.userData.ringer=rg;bg.userData.sk=sk}}",
      "sk.userData.shumoku=1;sk.userData.ringer=rg;bg.userData.sk=sk;/* [monktap] */rg.userData.bellOf=bg}}"),
     ("const A=up.find(q=>q.userData.sp);if(A&&rxAnimal(A))return {bb:rxBB([A])};",
      "/* [monktap] a tap on the bell's monk rings the bell */const mo=up.find(q=>q.userData.bellOf);if(mo){const bg=mo.userData.bellOf;rxBell(bg);return {bb:rxBB([bg,bg.userData.sk,mo])}}\n"
      "      const A=up.find(q=>q.userData.sp);if(A&&rxAnimal(A))return {bb:rxBB([A])};")]
E += [("if(pp){fol(pp);return pp.userData.swim?'person_swim':'person'}}",
       "if(pp){fol(pp);return pp.userData.swim?'person_swim':pp.userData.bellOf?/* [monktap] the monk has a card of his own */'person_monk':'person'}}"),
      ("      person:{t:'まちの人',",
       "      person_monk:{t:'鐘つきのお坊さん',l:['お寺の鐘をつく、お坊さんです。','太い綱を引いて、長い丸太で鐘をつきます。','鐘の音が、まちじゅうにゆっくりひびいていきます。']},\n      person:{t:'まちの人',")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
