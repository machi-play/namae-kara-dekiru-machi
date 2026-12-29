#!/usr/bin/env python3
"""[backnet] 12/17 audit item 17: the 運動場 (the 2×2 open-lot sports ground, density lot use 'gnd') has a backstop net in one corner
while the rest is marked like a volleyball / tennis court, so it is not clear what kind of ground it is. Each variant makes it one kind:

  --variant 1  野球のグラウンド (after a 少年野球 ground on a riverbank): the backstop stays in the corner as home; home plate in front of it,
               the foul lines from it along two sides to the fence, a darker dirt infield fanned out to an arc round the pitcher's mound, three bases.
  --variant 2  多目的グラウンド (after a 小学校の校庭): no backstop; one white running-track oval, a small soccer goal with a net at each end.
  --variant 3  テニスコート (after a 市営テニスコート): no backstop; tennis-court lines, the net across the middle between two posts,
               a tall green wire fence all round with a doorway on the street side (in place of the low fence).

The card (CARD.lot_gnd) gets a second line matching the variant where it still has main's old text; a card with no text (main since merge48, cards2) is left as it is.
The white lines stay boxes / one extrusion of the lines' colour LN at y1 in the town's colour batches (as main draws them). The source may be main or main + proposals/lotscale fix_lotscale.py --variant 1 (its taller backstop; variant 1 draws that taller
backstop either way; apply lotscale first, then this). If the source already has
the winter patch (proposals/wintersnow fix_wintersnow.py, part 'lines': the court lines under the snow), the variant's lines keep that guard (if(!winter)).

usage: fix_backnet.py --variant N [--src IN] -o OUT      (N = 1, 2, 3)
       fix_backnet.py --check [--src IN]                 every variant's anchors occur exactly once; writes nothing
Refuses to write under /home/user/name-town/ (main)."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A_HEAD = ("if(u.k==='gnd'){/* 運動場 (a neighbourhood ground for ball games over 2×2 lots: rolled dirt, white lines, a backstop net in the far corner, "
          "a low fence open toward the street); drawn from its first lot */")
_LINES = "[[1.612,.012,0,-.8],[1.612,.012,0,.8],[.012,1.588,-.8,0],[.012,1.588,.8,0],[1.588,.012,0,0]].forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));"
A_LINES = "GB(1.9,.012,1.9,0,0,0,'#c9a97c');const LN='#f4f2ea',y1=.012;" + _LINES
A_LINES_W = "GB(1.9,.012,1.9,0,0,0,'#c9a97c');const LN='#f4f2ea',y1=.012;/* the lines lie under the winter's snow */if(!winter)" + _LINES
A_BACK = """    /* the backstop (バックネット): posts in an L in the far corner, the net a lattice of wires (the uprights 8.5 mm inside the rails and the top bar, so they never share a face) */
    const P3=[[-.88,-.56],[-.88,-.88],[-.56,-.88]];P3.forEach(([s,t])=>GC(.009,.47,s,y1,t,'#7d858d'));
    [[[-.88,-.88],[-.88,-.56]],[[-.88,-.88],[-.56,-.88]]].forEach(([a,b],i)=>{const along=a[0]===b[0],L=.32,m=[(a[0]+b[0])/2,(a[1]+b[1])/2];/* the two sides' rails and top bars at different heights, so they never meet in the corner */
      for(let k=0;k<7;k++)GB(along?.003:L,.003,along?L:.003,m[0],y1+.06+k*.06-i*.03,m[1],'#9aa1a8');for(let k=1;k<8;k++){const v=-.16+k*.04;GB(.003,.42,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}
      GB(along?.008:L,.008,along?L:.008,m[0],y1+.45-i*.01,m[1],'#7d858d')});
"""
# the same backstop as proposals/lotscale fix_lotscale.py --variant 1 draws it (6 m high, 4 m wings): accepted as the source, and what variant 1 draws
_B6 = ("const P3=[[-.88,-.48],[-.88,-.88],[-.48,-.88]];P3.forEach(([s,t])=>GC(.011,.6,s,y1,t,'#7d858d'));\n"
       "    [[[-.88,-.88],[-.88,-.48]],[[-.88,-.88],[-.48,-.88]]].forEach(([a,b],i)=>{const along=a[0]===b[0],L=.4,m=[(a[0]+b[0])/2,(a[1]+b[1])/2];/* the two sides' rails and top bars at different heights, so they never meet in the corner */\n"
       "      for(let k=0;k<9;k++)GB(along?.003:L,.003,along?L:.003,m[0],y1+.06+k*.06-i*.03,m[1],'#9aa1a8');for(let k=1;k<10;k++){const v=-.2+k*.04;GB(.003,.55,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}\n"
       "      GB(along?.008:L,.008,along?L:.008,m[0],y1+.58-i*.01,m[1],'#7d858d')});")
A_BACK6 = A_BACK.split('\n')[0] + '\n    ' + _B6 + '\n'
A_HEAD6 = A_HEAD.replace('a backstop net in the far corner', 'a backstop net 6 m high in the far corner')
A_FENCE = """    /* the low fence: posts and one rail round the ground, a 50 cm opening in the middle of the street side */
    const FC='#4c8a5c',FY=y1+.055;GB(1.84,.008,.008,0,FY,-.92,FC);[-1,1].forEach(e=>{GB(.67,.008,.008,e*.585,FY,.92,FC);GB(.008,.008,1.832,e*.92,FY,0,FC)});
    for(let k=-4;k<=4;k++){const v=k*.23;GC(.006,.07,v,y1,-.92,FC);if(Math.abs(k)<4)[-.92,.92].forEach(s=>GC(.006,.07,s,y1,v,FC));if(Math.abs(v)>.25)GC(.006,.07,v,y1,.92,FC)}return true}"""
A_CARD = "lot_gnd:{t:'運動場',l:['白い線が引かれた、町の運動場です。','すみにはバックネットがあって、野球の練習もできます。']},"
# main since merge48 (cards2): the card has no text lines; it is left as it is
A_CARD_EMPTY = "lot_gnd:{t:'運動場',l:[]},"

GROUND = "GB(1.9,.012,1.9,0,0,0,'#c9a97c');const LN='#f4f2ea',y1=.012;"
WGUARD = "/* the lines lie under the winter's snow */if(!winter)"
# the low fence's closing (kept by variants 1 and 2 as it is)
FENCE_KEEP = A_FENCE

V = {}

# ---------------------------------------------------------------- 1 野球のグラウンド
V[1] = dict(
    head=("if(u.k==='gnd'){/* 運動場: a neighbourhood baseball ground over 2×2 lots (after a 少年野球 ground on a riverbank, 河川敷の野球場): rolled dirt; "
          "the backstop net (6 m high, 4 m wings) in the far corner behind home plate, the foul lines from home along two sides to the fence, a darker dirt infield fanned out from home "
          "to an arc round the pitcher's mound, three bases; a low fence open toward the street; drawn from its first lot */"),
    pre=(GROUND + "const IF='#b98a5e';\n"
         "    /* the infield (内野): from the corner behind home along both foul lines to an arc of radius .82 round the mound (-.33,-.33), shape y = -t; .003 thick, its underside 1 mm inside the ground (so it shares no face with the lines' undersides); the mound a low cone on it. In winter the snow covers both (none drawn, so no dirt edge shows through the snow) */\n"
         "    if(!winter){const sh=new THREE.Shape(),a=Math.asin(.47/.82);sh.moveTo(-.8,.8);sh.absarc(-.33,.33,.82,a,-Math.PI/2-a,true);sh.lineTo(-.8,.8);"
         "put(G(new THREE.ExtrudeGeometry(sh,{depth:.003,bevelEnabled:false,curveSegments:12}).rotateX(-Math.PI/2),0,y1-.001,0),IF);"
         "put(G(new THREE.CylinderGeometry(.035,.06,.01,8).translate(0,.005,0),-.33,y1+.001,-.33),IF)}\n    "),
    lines=("{/* the foul lines from home (-.7,-.7) along both sides to the fence (the second starts at the side of the first); home plate a white pentagon pointing at the backstop, "
           "the three bases and the pitcher's plate, all standing 2 mm over the lines */"
           "[[1.586,.012,.087,-.7],[.012,1.574,-.7,.093]].forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));"
           "put(G(new THREE.CylinderGeometry(.02,.02,.008,5).rotateY(-.75*Math.PI).translate(0,.004,0),-.7,y1-.002,-.7),LN);"
           "[[.08,-.7],[.08,.08],[-.7,.08]].forEach(([s,t])=>GB(.024,.008,.024,s,y1-.002,t,LN));"
           "put(G(new THREE.BoxGeometry(.03,.004,.007).rotateY(Math.PI/4).translate(0,.002,0),-.33,y1+.009,-.33),LN)}"),
    back=A_BACK6,
    fence=FENCE_KEEP,
    card="lot_gnd:{t:'運動場',l:['白い線が引かれた、町の運動場です。','すみのバックネットの前にホームベースがある、野球のグラウンドです。']},",
)

# ---------------------------------------------------------------- 2 多目的グラウンド（校庭）
V[2] = dict(
    head=("if(u.k==='gnd'){/* 運動場: a multi-purpose ground over 2×2 lots (after an elementary school's 校庭): rolled dirt, a white running-track oval, "
          "a small soccer goal with a net at each end inside it; a low fence open toward the street; drawn from its first lot */"),
    pre=GROUND + "\n    ",
    lines=("{/* the track: one white oval line round the ground (two straights .4 long joined by half circles of radius .6; the line .012 wide; shape y = -t) */"
           "const ov=(R,p)=>{p.absarc(.2,0,R,-Math.PI/2,Math.PI/2,false);p.absarc(-.2,0,R,Math.PI/2,1.5*Math.PI,false);return p},sh=ov(.606,new THREE.Shape());sh.holes.push(ov(.594,new THREE.Path()));"
           "put(G(new THREE.ExtrudeGeometry(sh,{depth:.004,bevelEnabled:false,curveSegments:12}).rotateX(-Math.PI/2),0,y1,0),LN)}"),
    back="""    /* two small soccer goals (少年用, 5 × 2 m, .8 m deep) inside the track at both ends, facing each other: a white frame (the ground bars sunk 2 mm into the dirt),
       the net a lattice of wires on the back, the sides and the top (crossing wires at different heights or .004 apart, so they never share a face) */
    const GF='#f2f2ee',GN='#d4d8d4';[-1,1].forEach(e=>{const m=e*.58,b=e*.66;
      [-.25,.25].forEach(t=>{GC(.007,.2,m,y1,t,GF);GC(.005,.196,b,y1,t,GF);GB(.076,.008,.008,e*.618,y1-.002,t,GF);GB(.076,.008,.008,e*.618,y1+.192,t,GF)});
      GB(.012,.012,.5,m,y1+.19,0,GF);GB(.008,.008,.5,b,y1-.002,0,GF);GB(.008,.008,.5,b,y1+.192,0,GF);
      for(let k=1;k<7;k++){GB(.003,.003,.5,e*.652,y1+k*.027,0,GN);[-.246,.246].forEach(t=>GB(.08,.003,.003,e*.62,y1+k*.027-.0135,t,GN))}
      for(let k=1;k<10;k++){const t=-.25+k*.05;GB(.003,.19,.003,e*.648,y1,t,GN);GB(.08,.003,.003,e*.62,y1+.196,t,GN)}
      [.6,.62,.64].forEach(s=>{[-.242,.242].forEach(t=>GB(.003,.19,.003,e*s,y1,t,GN));GB(.003,.003,.5,e*s,y1+.199,0,GN)})});
""",
    fence=FENCE_KEEP,
    card="lot_gnd:{t:'運動場',l:['白い線が引かれた、町の運動場です。','走るトラックの線と、サッカーの小さなゴールがあります。']},",
)

# ---------------------------------------------------------------- 3 テニスコート
V[3] = dict(
    head=("if(u.k==='gnd'){/* 運動場: a tennis court over 2×2 lots (after a 市営テニスコート): a clay court with its lines, the net across the middle, "
          "a tall green wire fence all round with a doorway on the street side; drawn from its first lot */"),
    pre=GROUND + "\n    ",
    lines=("/* the court along s (23.77 × 10.97 m drawn 1.672 × .778 to fit the ground; the singles lines and the service boxes in proportion), each line .012 wide; "
           "a line ends at the side of the one it meets, so no two overlap: the side lines, the centre service line, then at each end the service line, the baseline in three pieces and its centre mark */"
           "[[1.672,.012,0,.383],[1.672,.012,0,-.383],[1.672,.012,0,.288],[1.672,.012,0,-.288],[.882,.012,0,0]].concat(...[-1,1].map(e=>[[.012,.564,e*.447,0],[.012,.564,e*.83,0],[.012,.083,e*.83,.3355],[.012,.083,e*.83,-.3355],[.02,.012,e*.814,0]]))"
           ".forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));"),
    back="""    /* the net across the middle: two posts .09 outside the doubles lines, a dark net between them (6 mm over the court) with a white band along its top */
    [-.473,.473].forEach(t=>GC(.008,.107,0,y1,t,'#3d4a44'));GB(.003,.082,.946,0,y1+.006,0,'#2e3a35');GB(.005,.008,.946,0,y1+.082,0,LN);
""",
    fence="""    /* a tall fence of green wire mesh all round (4 m): posts at the corners and every .46, a 2 m doorway between two posts in the middle of the street side;
       four rails and a top bar run into the posts (the runs of two sides never meet), the uprights .0085 inside them and between the posts, so no two share a face */
    const FC='#4c8a5c',FH=.4;[-.92,.92].forEach(a=>[-.92,.92].forEach(b=>GC(.009,FH+.01,a,y1,b,FC)));[-.46,0,.46].forEach(v=>{GC(.009,FH+.01,v,y1,-.92,FC);[-.92,.92].forEach(s=>GC(.009,FH+.01,s,y1,v,FC))});[-.46,-.1,.1,.46].forEach(v=>GC(.009,FH+.01,v,y1,.92,FC));
    [['s',-.92,[-.92,-.46,0,.46,.92]],['t',-.92,[-.92,-.46,0,.46,.92]],['t',.92,[-.92,-.46,0,.46,.92]],['s',.92,[-.92,-.46,-.1]],['s',.92,[.1,.46,.92]]].forEach(([ax,w,P])=>{
      const a=Math.max(P[0],-.915),b=Math.min(P[P.length-1],.915),m=(a+b)/2,L=b-a,run=(h,th,y)=>ax==='s'?GB(L,h,th,m,y,w,FC):GB(th,h,L,w,y,m,FC),u=w-Math.sign(w)*.0085;
      for(let k=1;k<5;k++)run(.003,.003,y1+k*.08);run(.008,.008,y1+FH-.008);
      for(let i=1;i<P.length;i++){const n=Math.round((P[i]-P[i-1])/.06);for(let k=1;k<n;k++){const v=P[i-1]+(P[i]-P[i-1])*k/n;ax==='s'?GB(.003,FH-.004,.003,v,y1,u,FC):GB(.003,FH-.004,.003,u,y1,v,FC)}}});return true}""",
    card="lot_gnd:{t:'運動場',l:['白い線が引かれた、町の運動場です。','まん中にネットがあり、高いフェンスにかこまれたテニスコートです。']},",
)


def apply(h, n):
    v = V[n]
    cw = h.count(A_LINES_W)
    lines_old = A_LINES_W if cw else A_LINES
    lines_new = v['pre'] + (WGUARD if cw else '') + v['lines']
    head_old = A_HEAD6 if h.count(A_HEAD6) else A_HEAD
    back_old = A_BACK6 if h.count(A_BACK6) else A_BACK
    reps = [(head_old, v['head']), (lines_old, lines_new), (back_old, v['back']), (A_FENCE, v['fence'])] + ([] if h.count(A_CARD_EMPTY) == 1 and not h.count(A_CARD) else [(A_CARD, v['card'])])
    errs = []
    for a, b in reps:
        c = h.count(a)
        if c != 1:
            errs.append('anchor x%d: %s' % (c, a[:70].replace('\n', ' ')))
        elif a != b:
            h = h.replace(a, b)
    return h, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(V))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf8').read()
    if h.count(A_LINES) + h.count(A_LINES_W) != 1:
        sys.exit('the ground lines occur %d + %d times (plain + winter-guarded); need exactly one' % (h.count(A_LINES), h.count(A_LINES_W)))
    if a.check:
        bad = 0
        for n in sorted(V):
            _, e = apply(h, n)
            print('variant %d: %s' % (n, 'ok' if not e else '; '.join(e)))
            bad += len(e)
        sys.exit(1 if bad else 0)
    if not a.variant or not a.out:
        ap.error('--variant and -o are needed (or --check)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath('/home/user/name-town') or out.startswith(os.path.realpath('/home/user/name-town') + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    h, e = apply(h, a.variant)
    if e:
        sys.exit('\n'.join(e))
    open(out, 'w', encoding='utf8').write(h)
    print('variant %d -> %s' % (a.variant, out))


if __name__ == '__main__':
    main()
