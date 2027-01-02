#!/usr/bin/env python3
"""[walkmat] the city hall (市役所): one walk from the doors to the street, in one stone, summer and winter.

  python3 fix_walkmat.py --variant N [--src index.html] [-o OUT]   write the patched app (default OUT: the source, in place; never main)
  python3 fix_walkmat.py --check [--src index.html]                only verify that every anchor occurs exactly once; writes nothing

The cause: the hall's own walk (granite setts, flat, a cross joint every .08) stops at the plot's edge (.99), and the generic landmark
footpath (wayP, kind 'ilb': raised concrete slabs in running bond with a kerb edging) carries it on to the street's pavement, so the walk
changes stone half way; in winter the hall's part takes the app's snow and the footpath (nosnow, its own cleared look) does not.
Both variants draw the hall's footpath as the hall's own walk carried on: the same stone, the same height (3 mm over the ground), the same
material (shared, so it shades and takes snow exactly alike) and the cross joints in step every .08 up to 4 mm short of the pavement;
its bed starts .5 mm past the hall's walk (no face shared) and runs under the pavement as the old bed did.

The car park (same spot): the driveway from the street into the hall's car park was drawn in the street's asphalt (darker; pale in winter)
and stopped 5 mm short of the car park's own asphalt; it is now in the car park's asphalt (same material, kept clear of snow as the car
park is by hallparksnow), starting where the car park's asphalt ends (no pale gap). The driveway's kerbs stopped at the plot's edge as stubs: they
now carry on into the car park in line and at the same height (lamp side: along the car park's edge to its back hedge; other side:
beside the hedged planter), and the globe lamp on that edge is moved out past the kerb. Same in both variants.

The fountain square (噴水広場): a strip of grass showed between the square's paving and its footpath. The square's sparkles (an
instanced mesh) sat as unit-size shapes at the square's middle until the first frame, and the footpath, which starts past whatever low
part stands in its way, took them for one and started at the plot's edge (4 cm out from the square). They now start at their own tiny
size and place, so the footpath starts at the square's edge (2.5 mm off, as at every other landmark). Same in both variants.

  --variant 0  the app unchanged (現在)
  --variant 1  御影石の平板を歩道まで: in winter the whole walk takes the snow like the forecourt round it
  --variant 2  同じ石で、冬は融雪: in winter the whole walk is kept clear (heated, a little darker and wet-looking), the hall's part as well
"""
import argparse, sys

VARIANTS = (0, 1, 2)

# ---- anchors (main as of e91d0135) ----
# 1. the footpath: the hall's goes in its own setts
A_FP = "wayP(W,u0,u1,b0,v1,e0,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0),k0)},vEnd=flat?vr+.04:S/2;"
B_FP = ("if(R.lm==='hall'){setts(W,u0,u1,v0+.0005,v1,Math.min(v1,vr)-.004,y,h);return}"
        "wayP(W,u0,u1,b0,v1,e0,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0),k0)},vEnd=flat?vr+.04:S/2;")
# 2. the setts helper, beside wayP
A_PV = "    const PV7={temple:'nobe',"
B_PV = r'''    /* [walkmat] the city hall's walk of granite setts (its own, in the landmark, and the footpath on from it to the street's pavement: one stone all the way):
       SETT its stone, joints and finish, SETTC whether it is kept clear of snow (WMV 2: heated in winter, a little darker and wet; WMV 1: it takes the snow like the forecourt).
       setts: the footpath part, from v0 to v1 across u0..u1, its top h over the ground y, the same material as the hall's part, cross joints every .08 in step with the hall's up to j1
       (here as narrow strips between the slabs, .5 mm down: no face lies in the slabs' top or the ground's) */
    const WMV=__WMV__,SETTC=winter&&WMV===2,SETT=SETTC?['#b9b2a6','#a49d91',{roughness:.6}]:['#d2ccc1','#c3bcb0',{roughness:.9}],
      setts=(W,u0,u1,v0,v1,j1,y,h)=>{const bx=(a0,a1,b0,b1,y0,y1)=>{const p=W(a0,b0),r=W(a1,b1);return new THREE.BoxGeometry(Math.abs(r[0]-p[0]),y1-y0,Math.abs(r[1]-p[1])).translate((p[0]+r[0])/2,(y0+y1)/2,(p[1]+r[1])/2)},
        mk=(G,c,o)=>{const m=new THREE.Mesh(BGU.mergeGeometries(G,false),mat(c,o));m.receiveShadow=true;if(SETTC)m.userData.nosnow=1;world.add(m)},J=[],
        S=[];let a=v0;for(let v=-.08;v<j1-.002;v+=.08)if(v>v0+.004){S.push(bx(u0,u1,a,v-.002,y-.003,y+h));J.push(bx(u0,u1,v-.002,v+.002,y-.003,y+h-.0005));a=v+.002}
        S.push(bx(u0,u1,a,v1,y-.003,y+h));mk(S,SETT[0],SETT[2]);if(J.length)mk(J,SETT[1],{})};
    const PV7={temple:'nobe','''
# 3. the hall's own walk: in its stone and finish (SETT), kept clear with the footpath in WMV 2
A_HALL = ("          B(DX1-DX0,.003,.99-(Z1+.22),'#d2ccc1',EX,.02,(Z1+.22+.99)/2,{roughness:.9},false);/* the entrance's walk: granite setts from the canopy, running on to the street's pavement */\n"
          "          for(let q=Z1+.26;q<.98;q+=.08)B(DX1-DX0-.01,.0008,.004,'#c3bcb0',EX,.023,q,{},false);\n")
B_HALL = ("          {const wk=[B(DX1-DX0,.003,.99-(Z1+.22),SETT[0],EX,.02,(Z1+.22+.99)/2,SETT[2],false)];/* the entrance's walk: granite setts from the canopy, running on to the street's pavement (its footpath on: setts) */\n"
          "            for(let q=Z1+.26;q<.98;q+=.08)wk.push(B(DX1-DX0-.01,.0008,.004,SETT[1],EX,.023,q,{},false));if(SETTC)wk.forEach(m=>{m.userData.nosnow=1})}\n")


# 4. the hall's driveway into its car park: the car park's own asphalt (the same material, kept clear of snow as the car park is by
#    hallparksnow), not the street's, so the car park and its way in are one surface; the car park's asphalt runs on to the ramp's start
A_RAMP = "ramp=(u0,u1,v0,v1,h0,h1,col,T=.03)=>{const L=v1-v0,th=Math.atan2(h0-h1,L),[X,Z]=W((u0+u1)/2,(v0+v1)/2);box(u1-u0,T,L/Math.cos(th),X,y+(h0+h1)/2-T/2/Math.cos(th)-T/2,Z,col,{},a.f,false,th)},"
B_RAMP = ("ramp=(u0,u1,v0,v1,h0,h1,col,T=.03,own)=>{const L=v1-v0,th=Math.atan2(h0-h1,L),[X,Z]=W((u0+u1)/2,(v0+v1)/2),Y=y+(h0+h1)/2-T/2/Math.cos(th)-T/2;"
          "if(own){const m=new THREE.Mesh(TR(new THREE.BoxGeometry(u1-u0,T,L/Math.cos(th)),X,Y+T/2,Z,a.f,th),own);m.receiveShadow=true;m.userData.nosnow=1;world.add(m);return}"
          "box(u1-u0,T,L/Math.cos(th),X,Y,Z,col,{},a.f,false,th)},")
A_DRV = "if(fore)ramp(u0-.0065,u1+.0065,v0,vr+.006,h0,hk-.006*(h0-hk)/(vr-v0),asph);ramp(u0-.004,u1+.004,fore?vr:v0,vr+.134,hk,-.003,asph);"
B_DRV = ("/* [walkmat] the city hall's driveway in its car park's asphalt (own: a mesh of its own, kept clear of snow as the car park is) */const own=__HALL__?mat('#8d9096',{roughness:.9}):null;"
         "if(fore)ramp(u0-.0065,u1+.0065,v0,vr+.006,h0,hk-.006*(h0-hk)/(vr-v0),asph,.03,own);ramp(u0-.004,u1+.004,fore?vr:v0,vr+.134,hk,-.003,asph,.03,own);")
# 5. in the hall: the car park's asphalt runs on to where the driveway's ramp starts (S/2-k = .989; .2 mm short, no face shared) -- it stopped
#    5 mm short, a pale line; the driveway's kerbs (2.4 cm wide, top 2.4 cm over the ground) carried on into the car park in line with them: on
#    the lamp side along the car park's edge to its back hedge, on the other beside the hedged planter; the globe lamp on that edge moved out past the kerb
A_PARK = "asph(PX0,PX1,PZ0,.984)"
B_PARK = ("asph(PX0,PX1,PZ0,.9888);/* [walkmat] the driveway's kerbs carried on into the car park, in line with them and as high (their ends .5 mm apart) */"
          "[[.94,PZ0+.005],[.596,.895]].forEach(([k0,z0])=>B(.024,.029,.986-z0,'#dcdcd8',k0+.012,.015,(z0+.986)/2,{},false))")
A_LAMP = "glamp(-.93,.32);glamp(.95,.62)}"
B_LAMP = "glamp(-.93,.32);glamp(.983,.62)/* [walkmat] past the car park's kerb */}"

# 6. the fountain square: its sparkles (an instanced mesh) had unit-size identity matrices until the first frame, so at build time a radius-1
#    octahedron round the square's middle counted as a low part in the footpath's way and the footpath started at the plot's edge (1.0), past
#    a 4 cm strip of grass in front of the square (.96); the sparkles start at their own tiny size and place, so the path meets the square
A_SPK = "          anim.push(t=>{const s=t*.001;sp.forEach((d,i)=>{M.compose(d.o,Q,S.setScalar(.007*"
B_SPK = ("          /* [walkmat] from the start at their own place and tiny size (not unit octahedra at the middle, which a footpath took for something in its way) */"
         "sp.forEach((d,i)=>{M.compose(d.o,Q,S.setScalar(1e-5));im.setMatrixAt(i,M)});\n" + A_SPK)


def edits(v, page=False):
    """the (old, new) pairs; with page=True every variant goes in, chosen at build time by window.__WMV (0 = the old code)"""
    if page:
        w = "(window.__WMV??1)"
        return [(A_FP, B_FP.replace("if(R.lm==='hall')", "if(WMV&&R.lm==='hall')")),
                (A_PV, B_PV.replace('__WMV__', w)),
                (A_HALL, "          if(!WMV){\n" + A_HALL + "          }else" + B_HALL),
                (A_RAMP, B_RAMP),
                (A_DRV, B_DRV.replace('__HALL__', "WMV&&R.lm==='hall'")),
                (A_PARK, "(WMV?(" + B_PARK.replace(';', ',', 1) + "):" + A_PARK + ")"),
                (A_LAMP, "glamp(-.93,.32);glamp(WMV?.983:.95,.62)}"),
                (A_SPK, B_SPK.replace("sp.forEach((d,i)=>{M.compose(d.o,Q,S.setScalar(1e-5))", "if((window.__WMV??1))sp.forEach((d,i)=>{M.compose(d.o,Q,S.setScalar(1e-5))", 1))]
    if v == 0:
        return []
    return [(A_FP, B_FP), (A_PV, B_PV.replace('__WMV__', str(v))), (A_HALL, B_HALL),
            (A_RAMP, B_RAMP), (A_DRV, B_DRV.replace('__HALL__', "R.lm==='hall'")), (A_PARK, B_PARK), (A_LAMP, B_LAMP), (A_SPK, B_SPK)]


def apply(src, ed):
    for a, b in ed:
        n = src.count(a)
        if n != 1:
            sys.exit('anchor found %d times: %r' % (n, a[:90]))
    for a, b in ed:
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(x[:70], src.count(x)) for x in (A_FP, A_PV, A_HALL, A_RAMP, A_DRV, A_PARK, A_LAMP, A_SPK) if src.count(x) != 1]
        print('check:', 'ok, every anchor occurs exactly once' if not bad else bad)
        sys.exit(1 if bad else 0)
    if a.variant is None:
        sys.exit('give --variant N or --check')
    dst = a.out or a.src
    if dst.startswith('/home/user/name-town/'):
        sys.exit('refusing to write the main app (' + dst + '); give -o OUT and --src a copy')
    out = apply(src, edits(a.variant))
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', dst, len(out))


if __name__ == '__main__':
    main()
