#!/usr/bin/env python3
"""バラのアーチ (later_list 509): the arch of fix_rose.py --variant 3's rose garden was four posts 1.5 m apart wrapped in stacked balls of leaves half a metre across:
it read as two green columns, not an arch, the balls left about a metre between them, and no visitor walked under it. Now it is a real garden rose arch at the head of the middle walk,
two round-topped hoops of thin dark-green steel 1.8 m apart and 2.9 m high at the top, the climbing roses trained over it in loose clusters with blooms,
and the visitor of its lot walks the middle walk under it. In winter only the pruned canes tied to the frame, with snow on the top.
  v1 アーチ: one arch over the head of the middle walk (参考: the single rose arches over garden walks such as at 京成バラ園 or 港の見える丘公園)
  v2 アーチのトンネル: three arches in a row with rails along the top, over the head of the middle walk and on between the beds (参考: rose tunnels such as at 花フェスタ記念公園)
Stacks on fix_rose.py --variant 3 (applied first if the input does not have it yet), before or after fix_roseedge.py.
usage: fix_rosearch.py --check [--src IN] | --variant 1|2 [--src IN] -o OUT   (never writes the main app's folder)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(D))
import gardencore as G
import fix_rose
from fix_roseedge import span

V = {1: dict(N='1', AZ='-.38', ARCH_DOC='one arch'),
     2: dict(N='3', AZ='-.33', ARCH_DOC='three, 9 cm apart, with a rail along the top and along each shoulder: a short tunnel')}

def apply(t, v):
    if 'garden3(s,x0,ty,z0,q,P)' not in t:
        t = fix_rose.apply(t, 3)
    p = V[v]
    js = open(os.path.join(D, 'arch.js'), encoding='utf-8').read().replace('@N@', p['N']).replace('@ARCH_DOC@', p['ARCH_DOC'])
    t = span(t, "      /* a rose arch (バラのアーチ) over a path, made as the box arches", "C[k%2])}})},\n", js)
    t = G.rep(t, "/* the arch stands over the walk between the beds at the head of the beds, its four posts on the walk, its roses inside the lot */\n"
                 "        const arch=(c.i+c.j)%2===0&&[-1,1].every(e=>[-1,1].every(f=>gdnFree(x0+e*.075,z0-.405+f*.055,.03)));if(arch)K.arch(x0,ty,z0-.405,0,q);",
              "/* the arch stands over the middle walk at the head of the beds (a tunnel of them on between the beds), its posts on the walk's edges; clear of tree crowns and steps */\n"
              "        const AZ=%s,arch=(c.i+c.j)%%2===0&&[-1,1].every(e=>[...Array(%s)].every((_,k)=>[-1,1].every(f=>gdnFree(x0+e*.09,z0+AZ+(k-(%s-1)/2)*.09+f*.03,.02))));if(arch)K.arch(x0,ty,z0+AZ,0,q,P);"
              % (p['AZ'], p['N'], p['N']))
    t = G.rep(t, "/* the visitor: a walk of the lot chosen by the town's own seed, walked to and fro along its middle line */",
              "/* the visitor: a walk of the lot chosen by the town's own seed (the middle walk, under the arch, where the lot has one), walked to and fro along its middle line */")
    t = G.rep(t, "w=LN[Math.floor(r()*LN.length)];", "w=(k=>arch?LN[0]:LN[k])(Math.floor(r()*LN.length));")
    return t

if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2])
