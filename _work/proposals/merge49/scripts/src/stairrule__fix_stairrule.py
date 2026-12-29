#!/usr/bin/env python3
"""[stairrule] 細い階段は家の玄関につながるときだけ / 上の段の家は、歩いて玄関まで行けるときだけ.

 1. A narrow flight up a retaining wall from a street (the short steep flight in its stone notch) is laid only as a house's own door flight:
    the one that lands right under the door. A level's own wall flight, or one added so a door far along the lawn can be walked to, is not laid.
 2. A house on a raised level stays only where its door can be walked to from a street: over ground at one level, the broad flights between
    two levels of open ground, its own door flight, a bridge. The open mountain of a 山あい town (level 3 and up, grass or trees) is no way:
    a door reached only across the mountain's slope does not count. The pruning of needless flights (issue 338) keeps whatever these walks need,
    and a flight between two levels that is moved away from another flight (stairwidth) moves only where every door it led to is still reached.
    What happens to a house whose door is not reached:
  --variant 1  案1 階段を家につなげる: its door turns to a street below it (as its neighbours along that street do) and gets its own door
               flight there; where it has no street below, broad flights are added from the ground before its door, level by level, to reached ground
               (never a narrow flight from a street, never on or off the mountain); only where neither exists is the house not built
  --variant 2  案2 つながらないものはつくらない: the house is not built (the plot stays lawn)
 No random draw anywhere: the rest of each town is unchanged.

usage: fix_stairrule.py [--check] [--variant 1|2] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html; also SRC [DST] bare)
Every replacement must match exactly once or nothing is written; never writes under /home/user/name-town."""
import sys, os, argparse
ap = argparse.ArgumentParser()
ap.add_argument('pos', nargs='*')
ap.add_argument('--src', default=None)
ap.add_argument('-o', '--out', default=None)
ap.add_argument('--variant', type=int, default=1, choices=[1, 2])
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
srcp = a.src or (a.pos[0] if a.pos else '/home/user/name-town/index.html')
outp = a.out or (a.pos[1] if len(a.pos) > 1 else None)
src = open(srcp, encoding='utf-8').read()

FIX = r"""       /* [stairrule] 細い階段は玄関につながるときだけ、上の段の家は歩いて玄関まで行けるときだけ: a narrow flight up a retaining wall from a street is laid only as a house's
          own door flight (below), so a level's own wall flight and one added for a door further along its lawn go (not a landmark's, nor the lookout's gate flight);
          then every house's door must be reached from the streets without the open mountain (reached(1)). One that is not: SRV 1 turns its door to a street below it
          (it gets its own door flight there), else adds broad flights from the ground before its door to reached ground (no narrow flight from a street, none on or off
          the mountain), else is not built; SRV 2: it is not built. Run again after the pruning below, which keeps what these walks need */
       const SRV=__SRV__,SRnar=(c,e)=>typeof c==='object'&&!!e&&typeof e==='object'&&!e.mid&&!e.lk&&e.c[0]===WX(c.i)+.5&&e.c[1]===WX(c.j)+.5&&nb(c,e.a,e.b)?.t==='road',
         /* a door not yet fixed by the walk (doorOf picks it afresh each time) keeps the face it has now when a neighbour goes or a paddy beside it turns to grass */
         SRkeep=q=>{if(q&&q.o?.k==='b'&&!q.door)q.door={d:doorOf(q),path:[]}},
         SRfix=()=>{[...STAIRS].forEach(([c,e])=>{if(SRnar(c,e))STAIRS.delete(c)});const tr=new Map();
           for(let it=0;it<400;it++){const {R,adj}=reached(1),h=L.all.find(c=>{if(c.o?.k!=='b')return false;const [a,b]=doorOf(c),n=nb(c,a,b);return !!n&&!isW(n)&&!rdq(n)&&!R.has(n)});if(!h)break;
             tr.set(h,(tr.get(h)||0)+1);let ok=false;if(SRV===1&&tr.get(h)<3){const d=D4.find(([p,q])=>{const m=nb(h,p,q),dh=m?topY(h)-topY(m):0;return !!m&&m.t==='road'&&!m.rail&&!m.bsn&&!TUN.has(m)&&!tunAt(h,p,q)&&dh>.05&&dh<=.65});
               if(d){h.door={d,path:[]};ok=true}else{const [a,b]=doorOf(h),n=nb(h,a,b);if(n&&(wk(n)||fl(n))&&!blq(n)&&!mt(n)){L.all.forEach(SRkeep);SRst=1;try{ok=!!wayTo([n],R,adj,.65)}finally{SRst=0}if(ok&&fl(n))n.t='grass'}}}
             if(!ok){D4.forEach(([p,q])=>SRkeep(nb(h,p,q)));h.o=null;delete h.door;delete h.flw}}};
       SRfix();SRreach=reached;
"""

EDITS = [
    # wayTo: a strict mode (SRst) that lays no narrow flight down to a street and none on or off the open mountain
    ("const fl=q=>q.t==='field'&&!q.bsn&&!q.wet&&!(T.ter==='山あい'&&q.e>=3),wayTo=",
     "let SRst=0;/* [stairrule] */const fl=q=>q.t==='field'&&!q.bsn&&!q.wet&&!(T.ter==='山あい'&&q.e>=3),wayTo="),
    ("if(fl(u)||!wk(v)&&v.t!=='road'||Math.abs(dh)>mx)return;",
     "if(fl(u)||!wk(v)&&v.t!=='road'||Math.abs(dh)>mx||SRst&&(rdq(v)||mt(u)||mt(v)))return;"),
    ("       /* [stairwidth] (issue 338) a flight that joins", FIX.replace('__SRV__', str(a.variant)) + "       /* [stairwidth] (issue 338) a flight that joins"),
    # the pruning: the walks it keeps are walks without the open mountain
    (".forEach(([ls,f,c])=>{const R0=reached().R,", ".forEach(([ls,f,c])=>{const R0=reached(1).R/* [stairrule] */,"),
    ("ok=()=>G.every(n=>reached().R.has(n))&&", "ok=()=>G.every(n=>reached(1).R.has(n))&&"),
    ("else{STAIRS.delete(c);if(!ok())STAIRS.set(c,f)}})}", "else{STAIRS.delete(c);if(!ok())STAIRS.set(c,f)}})}SRfix()/* [stairrule] */;"),
    # the walk is kept for the flights' moves below
    ("    yield;{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],rdq=",
     "    let SRreach=null;/* [stairrule] */yield;{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],rdq="),
    # a flight joining two levels that meets another moves to one of its other places only where every door it led to is still reached
    # (蘭畑町: it moved into a pocket of lawn walled in by paddies, and three doors on the level above were left with no way down)
    ("{const LG=.12,mv=f=>", "{const SRmv=(f,w)=>{if(!SRreach)return true;const fr=()=>L.all.filter(c=>c.o?.k==='b').map(c=>{const [a,b]=doorOf(c);return C[c.i+a]?.[c.j+b]}).filter(n=>n&&!isW(n)&&n.t!=='road'),\n"
     "        R0=SRreach(1).R,G=fr().filter(n=>R0.has(n)),o=[f.c,f.a,f.b];f.c=w.c;f.a=w.a;f.b=w.b;const R1=SRreach(1).R,ok=G.every(n=>R1.has(n));[f.c,f.a,f.b]=o;return ok}/* [stairrule] */;\n      const LG=.12,mv=f=>"),
    ("const w=f.alt.find(w=>!lsAt(w.c,w.a,w.b)&&!clash(f,lsR(f,w.c,w.a,w.b,0)));if(!w)return;",
     "const w=f.alt.find(w=>!lsAt(w.c,w.a,w.b)&&!clash(f,lsR(f,w.c,w.a,w.b,0))&&SRmv(f,w));if(!w)return;"),
]
bad = [o[:70] for o, n in EDITS if src.count(o) != 1]
if bad:
    sys.exit('anchor not found exactly once: ' + ' | '.join(bad))
if a.check:
    print('check ok: %d anchors (variant %d)' % (len(EDITS), a.variant)); sys.exit(0)
for o, n in EDITS:
    src = src.replace(o, n)
out = outp or srcp
ro = os.path.realpath(out)
if ro == '/home/user/name-town' or ro.startswith('/home/user/name-town/'):
    sys.exit('refusing to write under /home/user/name-town')
open(out, 'w', encoding='utf-8').write(src)
print('wrote', out, 'variant', a.variant)
