#!/usr/bin/env python3
"""towerbottom: the new district's two glass towers (newtown, tower()) stood on a grey stone plinth .17 high, with one wide plain glass panel on its front
(user: 「新しいビルのここがかっこ悪い。なんかドアとか考えないでいいので、上とおなじにして」).
The plinth and the panel go; the curtain wall above runs on down to the paving (.03): the same glass box (same colour, and at dusk/night the same sky gradient,
which was already measured from .03), the same fins at the same spacing on the front and the side, and one more floor band at .2, so the ground storey is the
same glass-and-fin grid as the floors above (a little taller, as a lobby floor is). Both towers use tower(), so both change.
Usage: fix_towerbottom.py --src IN -o OUT  |  fix_towerbottom.py --check --src IN"""
import argparse, os, sys

A = [("/* tower A: tall, curtain wall with fins and a setback crown */\n"
      "        const tower=(px,pz,w,d,h,gl,col)=>{B(w+.02,.17,d+.02,'#cfc8bb',px,.03,pz);TB(w-.04,.13,.012,tG,px,.03,pz+d/2+.006,false);TB(w,h,d,gl,px,.2,pz);"
      "for(let f=1;f*.14<h;f++)B(w+.014,.018,d+.014,frm,px,.2+f*.14,pz,{},false);",
      "/* tower A: tall, curtain wall with fins and a setback crown. [towerbottom] The curtain wall runs down to the paving (.03): no plinth, the ground storey"
      " the same glass, fins and floor bands as the floors above (H: the glass's height from the paving to the crown) */\n"
      "        const tower=(px,pz,w,d,h,gl,col)=>{const H=h+.17;TB(w,H,d,gl,px,.03,pz);"
      "for(let f=0;f*.14<h;f++)B(w+.014,.018,d+.014,frm,px,.2+f*.14,pz,{},false);"),
     ("for(let q=0;q<=6;q++){B(.016,h-.003,.02,col,px-w/2+q*w/6,.2,pz+d/2+.006,{},false);B(.02,h-.003,.016,col,px+w/2+.006,.2,pz-d/2+q*d/6,{},false)}",
      "for(let q=0;q<=6;q++){B(.016,H-.003,.02,col,px-w/2+q*w/6,.03,pz+d/2+.006,{},false);B(.02,H-.003,.016,col,px+w/2+.006,.03,pz-d/2+q*d/6,{},false)}")]

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf8').read()
    if '[towerbottom]' in s:
        sys.exit('already patched')
    for i, (o, _) in enumerate(A):
        n = s.count(o)
        if n != 1:
            sys.exit(f'anchor {i} x{n}')
    if a.check:
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('need -o')
    out = os.path.realpath(a.o)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town' + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in A:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf8').write(s)
    print('wrote', a.o)
