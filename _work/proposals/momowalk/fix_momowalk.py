#!/usr/bin/env python3
"""momowalk: the gravel walk through a 桃 town's 花桃の里 (momo v12, in main) runs the way that leads somewhere.

Main lays the walk down the middle of the field along its longer side (ax in momoField). Where the field lies between the beach and a row of houses that
is the way from the sand to a house wall, and neither end leads anywhere (later_list: 「道はこの場合は左右だね。今だと砂浜と家の壁を繋いでいるので」).
After this script the walk still runs down the middle of the field, along x or along z, but each way is first scored by its ends: an end counts when the
ground just past the field there is ground a person can walk to at the field's own level, a street or bridge, plaza paving, or lawn with no house,
landmark, grove, pond or railway on it; never the beach, water, a paddy, the island's edge, or a step up or down. The way with more such ends wins
(two, else one); on a tie (both two, both one or both none) the field's longer side, as before. The rows of trees either side of the walk, their colour
drifts, spacing and fallen petals are drawn by main's own code for either way. Turned the other way, rows can reach a flight of steps that comes down
into the field at its edge (a hill town): no tree stands on the steps and no petals lie on them (main's onSteps, as the other fields use).
Only momoField's own stream (q, seeded per field cell) is drawn from differently, where the way changes (the trees are counted differently) or a tree
or its petals are left off the steps; the town's layout and every other random stream are untouched.

usage:  python3 fix_momowalk.py [--check] --src IN [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be the main app.
"""
import argparse, os

MAIN = '/home/user/name-town/index.html'

# the rule as one expression (also evaluated by the counting probe, work/probe.js, on the same F, I, J and C)
RULE = """(([e1,e0])=>e1!==e0?e1>e0:Math.max(...I)-Math.min(...I)>=Math.max(...J)-Math.min(...J))([1,0].map(x=>{
          const[U,W]=x?[I,J]:[J,I],m=(Math.min(...W)+Math.max(...W))/2,R=[...new Set([Math.floor(m),Math.ceil(m)])],at=(u,r)=>x?C[u]?.[r]:C[r]?.[u],
            opn=(n,e)=>!!n&&!n.fld&&n.e===e&&(n.t==='road'||n.t==='bridge'||n.t==='plaza'||n.t==='grass'&&!n.pond&&!n.grv&&!n.rail&&n.o?.k!=='b'&&n.o?.k!=='lm'),
            S=U.filter(u=>R.every(r=>at(u,r)?.fld));if(!S.length)return 0;const a=Math.min(...S),b=Math.max(...S);
          return[[a,a-1],[b,b+1]].filter(([u,v])=>R.every(r=>opn(at(v,r),at(u,r).e))).length}))"""

EDITS = [
    ("a gravel walk down the middle of the field along its longer side, each crown",
     "a gravel walk down the middle of the field the way that leads somewhere (ax), each crown"),
    ("        F=T.lay.all.filter(c=>c.fld),ox=x0-cc.i,oz=z0-cc.j,I=F.map(c=>c.i),J=F.map(c=>c.j),ax=Math.max(...I)-Math.min(...I)>=Math.max(...J)-Math.min(...J),\n",
     "        F=T.lay.all.filter(c=>c.fld),ox=x0-cc.i,oz=z0-cc.j,I=F.map(c=>c.i),J=F.map(c=>c.j),\n"
     "        /* which way the walk runs, along x (ax) or z, down the middle of the field: each way is scored by how many of its two ends open onto ground a person\n"
     "           can walk to at the field's level, just past the field's last walk cell (the cells under the walk: its one row, or both rows either side of a seam):\n"
     "           a street or bridge, paving, or lawn with no house, landmark, grove, pond or railway; never the beach, water, a paddy, the island's edge or a step.\n"
     "           The way with more such ends wins; on a tie, the field's longer side */\n"
     "        ax=" + RULE + ",\n"),
    # a walk turned the other way puts other trees by the field's edge, where a flight of steps may come down into the field: no tree or petals there
    ("            c=tint(col(sd,k,a)),f=Math.floor(q()*3),e=E(f);\n          e.list.push(m);",
     "            c=tint(col(sd,k,a)),f=Math.floor(q()*3),e=E(f);\n          /* no tree on a flight of steps coming down into the field */\n"
     "          if(onSteps(x0+(ax?ss:tt),z0+(ax?tt:ss),.03))continue;\n          e.list.push(m);"),
    ("          /* its petals: within its own cell and off the walk, else none */\n",
     "          /* its petals: within its own cell, off the walk and off any steps, else none */\n"),
    ("          if(sd*(pt-pc)>=.185){E(3)",
     "          if(sd*(pt-pc)>=.185&&!onSteps(x0+(ax?ps:pt),z0+(ax?pt:ps),.11)){E(3)"),
]


def apply(t):
    for a, _ in EDITS:
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
    for a, b in EDITS:
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--check', action='store_true', help='only verify every anchor occurs exactly once; writes nothing')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok: %d anchors each exactly once in %s' % (len(EDITS), a.src))
        return
    if not a.out:
        raise SystemExit('need -o OUT (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app (%s): write a copy' % MAIN)
    open(a.out, 'w', encoding='utf-8').write(apply(t))
    print('wrote %s' % a.out)


if __name__ == '__main__':
    main()
