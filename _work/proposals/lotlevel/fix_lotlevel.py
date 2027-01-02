#!/usr/bin/env python3
"""[lotlevel] later_list 182: where a lot use that people visit stands (児童公園, 運動場, 祠), applied after main as it is (density variant 8 in main).

  python3 fix_lotlevel.py --src index.html -o out.html [--variant 1]   write the patched app to out.html
  python3 fix_lotlevel.py --check --src index.html                     only verify that every anchor occurs exactly once; writes nothing

  --variant 1 (the only one; 0 is main as it is, for the page's 「0 現在」 card)
     After main has chosen every lot's use (same random streams, same choices), each 児童公園, 運動場 and 祠 is checked:
       1. it goes on the town's lowest open level, near a street, where there is room there (main's own rules for the kind: a park not beside a house,
          a ground 2×2 lots off the street, a 祠 not beside a landmark, and one 空き地 holding at most one big use and one more item, two lots apart).
          It stays on a raised level only when no such spot is left below, or in a hill town (丘の上, 山あい) whose open ground is mostly raised.
       2. wherever it stands, its open side (the park's bollards, the ground's gap, the 祠's stepping stones) faces a way in: the plot(s) in front are free
          open lawn (no tree, no other use) or the street, on its own level, and a walk on that level reaches a street. One that has none faces another side
          that has one, or moves; where no spot has one it is left out. The plot in front of the way in takes no tree that main moves off a doorstep.
       3. a tree on a plot beside one of these uses steps back from that side (or corner) as main's trees do from a house, by the crown's full reach, so no crown reaches over its fence.
     No random draw is added or moved: everything else in every town is as in main; only where these uses stand and which way they face changes.
     物干し・物置 (a house's yard), 月極駐車場, 自転車置き場 and the バス停 (on the street) are left as they are.

Refuses to write /home/user/name-town/ (main).
"""
import argparse, os, sys

MAIN_DIR = '/home/user/name-town'

# the end of main's lot-use choice (density 7/8), right before layout returns
A_LAY = "a.u.push(...Q);k++;return true})}return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
# build: a moved tree's spot
A_TREE = "||c.use/* [density] a lot with a use of its own takes no moved tree */"
# build: where the trees of a moved plot stand in their new plot
A_STACK = "to.o.tr.forEach((t,k)=>{t.u=.5+du*(.22-k*.2);t.v=.5+dv*(.22-k*.2)})"
# build: the flights of steps that join two levels (candidates), and the ones added so every front door can be walked to (their cost)
A_JOIN = "if(!nb.get(p)||!nb.get(q)||rd(c)||bld(n)||c.o?.k==='b'||c.rail||n.rail/* never onto the railway line */)return;"
A_DOORW = "go(v,1000+(lo.o?12:0)+(lo.fld?15:0)+Math.abs(dh)*20+"
# build: the sides (and corners) of a tree plot that its trees step back from, so no crown reaches over them
A_CROWN = "const bl=(a,b)=>{const q=C[c.i+a]?.[c.j+b];return q&&(q.o?.k==='b'||q.o?.k==='lm')};"
A_REACH = "for(let k=0;k<2;k++){const r=.3*s2,lo=["
# build: the lots a use is not drawn on
A_OFF = "const DNDOOR=new Set();L.all.forEach(h=>{if(h.o?.k!=='b')return;const [a,b]=doorOf(h),n=C[h.i+a]?.[h.j+b];if(n)DNDOOR.add(n)});"

LAY = (
    "/* [lotlevel] (later_list 182) where a lot use that people visit stands: a 児童公園, a 運動場 or a 祠 goes on the town's lowest open level, near a street, where there is room there;"
    " it stays on a raised level only when no spot is left below, or in a hill town (丘の上, 山あい) whose open ground is mostly raised. Wherever it stands, its open side faces a way in:"
    " the plots in front are free open lawn or the street on its own level, from which a walk on that level reaches a street. A use with no such side moves; where no spot has one it is left out."
    " No random draw: only where these uses stand and which way they face changes (c.uw: a plot in front of a way in, kept free of moved trees, flights of steps and other uses; it holds the use's plots) */"
    "{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],"
    "bare=c=>!!c&&c.t==='grass'&&!c.o&&!c.clear&&!c.flw&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore,"
    "O=all.filter(bare),lo=Math.min(...O.map(c=>c.e)),hill=(T.ter==='丘の上'||T.ter==='山あい')&&O.filter(c=>c.e>lo).length*2>O.length,"
    "rdq=c=>c.t==='road'||c.t==='bridge',/* ground people walk on, as main's way to every front door counts it (a house's plot is passable round the house), but no other lot use */wk=c=>!!c&&!c.use&&(rdq(c)||!isW(c)&&!c.bsn&&!c.wet&&!c.rail&&c.t!=='field'&&c.o?.k!=='lm'),"
    "/* the walk on one level from n to a street (its length in plots, or -1), never through the use itself (S) */"
    "way=(n,S)=>{const e=n.e,sn=new Set([n]),q=[[n,0]];for(let k=0;k<q.length;k++){const [u,d]=q[k];if(rdq(u))return d;D4.forEach(([a,b])=>{const v=nb(u,a,b);if(v&&!sn.has(v)&&!S.includes(v)&&v.e===e&&wk(v)){sn.add(v);q.push([v,d+1])}})}return -1},"
    "/* a side d of the use S is a way in when the plots in front are the street or lawn on its level (a tree on one of a ground's two is passed by), at least one of them free (fr: the street or lawn with nothing on it), and the walk from a free one reaches a street */"
    "fr=(S,d)=>S.map(s=>nb(s,...d)).filter(n=>n&&!S.includes(n)&&(rdq(n)||!n.o)),side=(S,d)=>{const F=S.map(s=>nb(s,...d)).filter(n=>!S.includes(n));if(!F.length||!F.every(n=>n&&n.e===S[0].e&&(rdq(n)||n.t==='grass'&&wk(n)&&(!n.o||n.o.k==='t')&&!hu(n))))return -1;const w=fr(S,d).map(n=>way(n,S)).filter(x=>x>=0);return w.length?Math.min(...w):-1},"
    "/* the side it faces: the one it has if that is a way in, or else the side with the shortest walk to a street */"
    "best=(S,f)=>{const w0=side(S,f);if(w0>=0)return [f,w0];let r=null;D4.forEach(d=>{const w=side(S,d);if(w>=0&&(!r||w<r[1]))r=[d,w]});return r},put=(S,U,d)=>{S.forEach((c,i)=>{c.use={...U[i],f:d}});fr(S,d).forEach(n=>{n.uw=S})},"
    "/* main's 空き地 (open lots joined edge to edge at one level): at most one big use and one more item, two lots apart */"
    "A=new Map(O.flatMap(c=>{const S=[c],sn=new Set(S);for(let i=0;i<S.length;i++)D4.forEach(([x,y])=>{const o=nb(S[i],x,y);if(bare(o)&&o.e===S[i].e&&!sn.has(o)){sn.add(o);S.push(o)}});return [[c,S]]})),"
    "room=(Q,big)=>{const a=A.get(Q[0]),U=a.filter(c=>c.use),it=U.filter(c=>c.use.k!=='gnd'||c.use.a);return it.length<2&&!(big&&it.some(c=>c.use.k==='park'||c.use.k==='gnd'))&&!U.some(o=>Q.some(c=>Math.max(Math.abs(c.i-o.i),Math.abs(c.j-o.j))<3))},"
        "hb=(c,k)=>D4.some(([a,b])=>nb(c,a,b)?.o?.k===k),/* a house a level up beside it may get its own flight of steps down on to it */hu=c=>D4.some(([a,b])=>{const n=nb(c,a,b);return n?.o?.k==='b'&&n.e>c.e}),"
    "/* a spot for the kind (main's rules for it): its plots, or null */"
    "spot=(k,c)=>{if(k!=='gnd')return bare(c)&&!c.use&&!c.uw&&!hu(c)&&(k==='park'?c.e<=2&&!hb(c,'b'):!hb(c,'lm'))&&room([c],k==='park')?[c]:null;"
    "const Q=[c,nb(c,1,0),nb(c,0,1),nb(c,1,1)];return Q.every(m=>bare(m)&&!m.use&&!m.uw&&!hu(m)&&m.e===c.e&&m.e<=2&&!hb(m,'b')&&!D4.some(([a,b])=>{const n=nb(m,a,b);return n&&n.t==='road'&&!n.rail&&n.e===m.e}))&&room(Q,1)?Q:null};"
    "/* the big uses first (a 祠 never takes the room a park or a ground needs) */all.filter(c=>c.use&&(c.use.k==='park'||c.use.k==='hok'||c.use.k==='gnd'&&c.use.a)).sort((p,q)=>(p.use.k==='hok')-(q.use.k==='hok')).forEach(c0=>{const u=c0.use,k=u.k,S=k==='gnd'?[c0,nb(c0,1,0),nb(c0,0,1),nb(c0,1,1)]:[c0],U=S.map(c=>c.use);"
    "const b0=best(S,u.f);if(b0&&(c0.e===lo||hill)){put(S,U,b0[0]);return}"
    "/* it moves: lifted off its plots, it takes the best spot on the lowest level that has room (nearest a street, then nearest where it stood), or else stays where it was if that has a way in, or else the best spot on a raised level */"
    "S.forEach(c=>{delete c.use});let P=null;all.forEach(c=>{const Q=spot(k,c);if(!Q)return;const b=best(Q,u.f);if(!b)return;"
    "const s=[Q[0].e===lo?0:1,b[1],Math.abs(c.i-c0.i)+Math.abs(c.j-c0.j)];if(!P||(s[0]-P.s[0]||s[1]-P.s[1]||s[2]-P.s[2])<0)P={Q,b,s}});"
    "if(P&&(P.s[0]===0||!b0))put(P.Q,U,P.b[0]);else if(b0)put(S,U,b0[0])})}"
)


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: the comparison page, where window.__LLV (0 or 1) switches the change at run time (0 = main as it is)"""
    if variant == 0 and not page:
        return []
    on = (lambda x: "window.__LLV&&(" + x + ")") if page else (lambda x: x)
    blk = (lambda x: "if(window.__LLV)" + x) if page else (lambda x: x)
    return [
        (A_LAY, A_LAY.replace("return true})}return {", "return true})}" + blk(LAY) + "return {")),
        (A_TREE, "||c.use||c.uw/* [density] a lot with a use of its own takes no moved tree; [lotlevel] nor the plot in front of its way in */"),
        (A_JOIN, A_JOIN.replace("||n.rail/* never onto the railway line */)return;", "||n.rail/* never onto the railway line */||" + on("c.use||n.use||c.uw||n.uw") + "/* [lotlevel] nor onto a lot use or the plot in front of its way in */)return;")),
        (A_DOORW, "go(v,1000+(" + on("up.use||lo.use||up.uw||lo.uw") + "?5000:0)/* [lotlevel] onto a lot use or its way in only where nothing else serves the door */+(lo.o?12:0)+(lo.fld?15:0)+Math.abs(dh)*20+"),
        (A_OFF, A_OFF + "/* [lotlevel] a use that a flight of steps stands on, or whose way in one blocks, is not drawn */" + blk("{const FL=new Set();LSTAIR.forEach(({c,a,b})=>{FL.add(c);FL.add(C[c.i+a]?.[c.j+b])});"
                "STAIRS.forEach((e,c)=>{if(typeof c==='object'){FL.add(c);FL.add(C[c.i+e.a]?.[c.j+e.b])}});L.all.forEach(c=>{if(!FL.has(c))return;if(c.use)DNDOOR.add(c);if(c.uw)c.uw.forEach(q=>DNDOOR.add(q))})}")),
        (A_CROWN, A_CROWN.replace("q.o?.k==='lm')", "q.o?.k==='lm'||" + on("['park','hok','gnd'].includes(q.use?.k)") + ")/* [lotlevel] nor over a 児童公園, 運動場 or 祠 */")),
        (A_REACH, "for(let k=0;k<2;k++){const r=Math.max(.3*s2," + on("[-1,0,1].some(a=>[-1,0,1].some(b=>['park','hok','gnd'].includes(C[c.i+a]?.[c.j+b]?.use?.k)))") + "?.42*Math.max(s2,.92)-.04:0)/* [lotlevel] beside a lot use, by the crown's own reach (the drawn crown is about .42*s across from the trunk, .3*s is a house's allowance) */,lo=["),
        (A_STACK, "/* [lotlevel] a plot of two trees moved to a spot with no edge to back onto (du=dv=0) no longer stacks them on one point: they stand .2 apart on the diagonal (main stacked them, a z-fighting pair) */"
                  "const sp=" + on("!du&&!dv&&to.o.tr.length>1") + "?.1:0;to.o.tr.forEach((t,k)=>{t.u=.5+du*(.22-k*.2)+sp*(2*k-1);t.v=.5+dv*(.22-k*.2)+sp*(2*k-1)})"),
    ]


def apply(src, variant, page=False):
    for a, b in edits(variant, page):
        assert src.count(a) == 1, a[:90]
        src = src.replace(a, b)
    return src


def check(src):
    bad = [a for a, _ in edits(1) if src.count(a) != 1]
    for a in bad:
        print('anchor found %d times: %s' % (src.count(a), a[:90]), file=sys.stderr)
    return not bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--variant', type=int, default=1, choices=[0, 1])
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if not check(src):
        sys.exit(1)
    if a.check:
        print('ok: every anchor occurs exactly once')
        return
    if not a.out:
        ap.error('-o is required (the script never writes in place)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath(MAIN_DIR) or out.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        sys.exit('refusing to write main (%s)' % MAIN_DIR)
    src = apply(src, a.variant)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(src)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
