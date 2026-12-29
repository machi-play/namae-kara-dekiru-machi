#!/usr/bin/env python3
"""arcadewin: the upper-floor windows of the shopping arcade (商店街) shops, varied shop by shop.
Applies AFTER fix_arcadegoods.py --goods 1 --front 1 (D1, the trade-specific entrances): it needs that change's helpers (LF, PX, agBake).

  --variant N  0 as now (nothing changed); 1 tidy: white sash windows and aluminium ribbon windows taking turns;
               2 by shop: rail-fronted sliding windows, sash windows, a ribbon, a bay, 看板建築 small windows, a 出格子 lattice;
               3 Showa timber: 虫籠窓, 出格子 lattices, a timber balcony rail, a wooden bay; 4 看板建築: rows of small steel windows under a band
  --check      only verify that every anchor occurs exactly once (nothing written)
  -o DST       write here (default: in place)
  --param      (test pages only) read the choice from window.__AWV

usage: python3 fix_arcadewin.py [--variant N] [--check] [--param] [-o DST] SRC
Every replacement must match exactly once or nothing is written. With --variant 0 the file is left unchanged.
"""
import sys

AWJS = r'''__AWJS__'''

def edits(v, param):
    js = AWJS.replace('__AWV__', 'window.__AWV|0' if param else str(v))
    E = []
    # 1. the helpers, after the arcadegoods merge helper and before the shops are built
    a = "\n        [-1,1].forEach(e=>{for(let q=0;q<NS;q++){const si=q+(e>0?NS:0)"
    E.append((a, "\n" + js.rstrip('\n') + a))
    # 2. the upper floors on the lane side and the outer side
    a = "/* upper floors: windows on the lane side above the roof line and on the outer side */for(let f=1;f<fl;f++){"
    E.append((a, "/* upper floors: windows on the lane side and on the outer side (and the end shops' street or back end) */if(AWV)awUp(e,q,type,fl,x0,x1,cx,pz,d);else for(let f=1;f<fl;f++){"))
    # 3. the corner shop's street front: its upper windows now come from awUp
    a = "for(let f=1;f<fl;f++)[-1,1].forEach(s=>{const wy=.03+.32+(f-1)*.2+.05;B(.12,.1,.012,'#f4f1ea',cx+s*.15,wy-.01,fz+.004,{},false);"
    E.append((a, "if(!AWV)" + a))
    # 4. the back end of the first shops: the ground floor windows stay, the upper ones come from awUp
    a = "if(q===0){const bz=pz-d/2;for(let f=0;f<fl;f++)"
    E.append((a, "if(q===0){const bz=pz-d/2;for(let f=0;f<(AWV?1:fl);f++)"))
    return E

def main(argv):
    v = 0; check = param = False; src = dst = None; i = 0
    while i < len(argv):
        x = argv[i]
        if x == '--variant': v = int(argv[i + 1]); i += 2; continue
        if x == '-o': dst = argv[i + 1]; i += 2; continue
        if x in ('-h', '--help'): print(__doc__); return
        if x == '--check': check = True
        elif x == '--param': param = True
        elif src is None: src = x
        elif dst is None: dst = x
        else: sys.exit('too many arguments')
        i += 1
    if src is None: sys.exit(__doc__)
    if v not in (0, 1, 2, 3, 4): sys.exit('--variant 0..4')
    dst = dst or src
    t = open(src, encoding='utf-8').read()
    if 'const agBake=' not in t: sys.exit('apply fix_arcadegoods.py --goods 1 --front 1 first (its helpers are needed)')
    E = edits(v, param)
    bad = [(a[:70], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        for a, n in bad: print('anchor x%d: %s' % (n, a.strip()))
        sys.exit(1)
    if check:
        print('ok: %d anchors, each exactly once' % len(E)); return
    if v == 0 and not param:
        open(dst, 'w', encoding='utf-8').write(t); print('variant 0: unchanged'); return
    for a, b in E: t = t.replace(a, b, 1)
    open(dst, 'w', encoding='utf-8').write(t)
    print('written %s (variant %d%s)' % (dst, v, ', param' if param else ''))

if __name__ == '__main__':
    main(sys.argv[1:])
