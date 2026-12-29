#!/usr/bin/env python3
"""りんご園の人を動かす (the apple orchard's visitors move).

Today the visitors are merged into the town's static geometry. Every variant builds each visitor as a figure of its own (a group marked
userData.person, like the town's people and the stallholders: the reveal pops it up in place as one piece, a tap shows 「まちの人」), with joints at
the hips, the shoulders and the neck, and moves it through the app's own per-frame list (anim), only once the figure has popped up whole.
Nothing moves with reduced motion (the app runs no anim then).

  --variant 1  実をつむ: now and then a picker (autumn, arms up) brings an apple down from the branch to the basket with the arm on the basket's side,
               and reaches up again. Spring visitors stay as they are.
  --variant 2  木から木へ歩く: a visitor with arms down (the one in spring, the basket carrier in autumn) walks slowly along its lane of grass to the same
               place at the neighbouring tree of its row, stays a while, and walks back. The lane keeps .17 off the trunks (as the visitor stood) and bends
               a little toward the row between the trees, so it clears the basket on the ground; the other visitors stand in other lanes; the stand,
               its sign and banners lie beyond the row the lane belongs to. Grass tufts keep off the lane.
  --variant 3  見上げてきょろきょろ: the head turns: in spring (and summer) it looks up into the blossom and turns slowly a little to each side;
               in autumn the pickers look up at the branch and glance aside now and then. The yellow cap gets a short brim so its turn shows.
  --variant 4  ぜんぶ組み合わせ: 案1-3 together, each visitor on its own clock (its own start and round, so no two move together). Autumn: the pickers
               do 案1, their head following the hand (up at the branch, down to the basket), and halfway between two picks glance to one side
               (the other side the next time); the basket carrier walks 案2's lane to the neighbouring tree and back, and looks round slowly
               while it stays at either tree. Spring and summer: the visitor looks up into the blossom and round (案3) during a longer stay,
               then strolls 案2's lane to the neighbouring tree and back, looking ahead while it walks. Lanes, strides and grass tufts as in 案2.

usage: fix_applewalk.py --check [--src IN] | --variant N [--src IN] -o OUT    (never writes into /home/user/name-town/; fix_applemesh.py goes on top of any variant)
Applies to main (md5 8109f9c4..., which has revealfall/fix_revealfall.py in it; its rvAs(RVPP) wrapper round visitor is left as it is)
and to the main before that merge (index_before_merge47.html, b26d4bce...)."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


# the helpers, once for the orchard cell: vE an easing, vaim points an arm, vgo runs a visitor's own clock
HELP = ("const GY=W?ty:ty+.003;",
        "const GY=W?ty:ty+.003;/* [applewalk] vE(x): 0 to 1, eased; vaim(m,d): the arm m (a unit along y from its shoulder) reaches d from the shoulder;"
        " vgo(g,f): f(s) each frame, s the seconds since the figure g was last popped up whole (scale 1), so it moves only once it stands there */"
        "const vE=x=>x<=0?0:x>=1?1:x*x*(3-2*x),VY=new THREE.Vector3(0,1,0),VD=new THREE.Vector3(),"
        "vaim=(m,[a,b,d])=>{const l=Math.hypot(a,b,d);m.quaternion.setFromUnitVectors(VY,VD.set(a,b,d).divideScalar(l));m.scale.y=l},"
        "vgo=(g,f)=>{let t0=null;anim.push(t=>{if(g.scale.x!==1){t0=null;return}if(t0===null)t0=t;f(Math.max(0,t-t0)/1000)})};")

NOTE = ("          /* a visitor: legs, body, head and a hat; arms up when picking; a basket of fruit */",
        "          /* a visitor: legs, body, head and a hat; arms up when picking; a basket of fruit. [applewalk] a figure of its own (one of the town's people), so it can move:"
        " the hips, the shoulders and the neck are joints (lg, sh with the arms am, hd); its feet at its origin */")

BODY = ("""const cs=Math.cos(ry),sn=Math.sin(ry),R=(a,b)=>[x+a*cs+b*sn,z-a*sn+b*cs];
            [-1,1].forEach(e=>{const [lx,lz]=R(e*.011,0);put(new THREE.CylinderGeometry(.008,.009,.052,5).translate(lx,y0+.026,lz),'#4a4540')});
            put(new THREE.CylinderGeometry(.019,.024,.066,6).translate(x,y0+.05+.031,z),col);
            put(ico(.022,1).translate(x,y0+.137,z),'#f1c9a5');
            if(opt.hat==='straw')cone(.036,.022,7,x,y0+.148,z,'#e3c98a');else put(ico(.022,0).scale(1,.55,1).translate(x,y0+.152,z),'#f0c23a');
            [-1,1].forEach(e=>{const [sx,sz]=R(e*.021,0);let t;if(opt.reach)t=R(e*.03,.035),rod(sx,y0+.105,sz,t[0],y0+.185,t[1],.0065,.005,col);else{t=R(e*.03,.012);rod(sx,y0+.105,sz,t[0],y0+.062,t[1],.0065,.005,col)}});
            if(opt.bk){const [bx,bz]=R(.036,.016);put(new THREE.CylinderGeometry(.022,.016,.022,7).translate(bx,y0+.055,bz),'#b9884c');ball(bx-.006,y0+.07,bz,.011,opt.bk);ball(bx+.007,y0+.069,bz+.004,.011,opt.bk)}""",
        """const g=new THREE.Group(),M=(geo,cl,px,py,pz,par=g)=>{const m=new THREE.Mesh(geo,mat(cl));m.position.set(px,py,pz);m.castShadow=m.receiveShadow=true;par.add(m);return m},J=(px,py,pz)=>{const j=new THREE.Group();j.position.set(px,py,pz);g.add(j);return j};
            g.userData.person=1;g.position.set(x,y0,z);g.rotation.y=ry;world.add(g);const lg=[-1,1].map(e=>{const j=J(e*.011,.052,0);M(new THREE.CylinderGeometry(.008,.009,.052,5),'#4a4540',0,-.026,0,j);return j});
            M(new THREE.CylinderGeometry(.019,.024,.066,6),col,0,.081,0);const hd=J(0,.114,0);
            M(ico(.022,1),'#f1c9a5',0,.023,0,hd);
            if(opt.hat==='straw')M(new THREE.ConeGeometry(.036,.022,7),'#e3c98a',0,.045,0,hd);else M(ico(.022,0).scale(1,.55,1),'#f0c23a',0,.038,0,hd);
            const sh=[-1,1].map(e=>J(e*.021,.105,0)),am=sh.map((j,i)=>{const m=M(new THREE.CylinderGeometry(.005,.0065,1.04,5).translate(0,.5,0),col,0,0,0,j),e=i*2-1;vaim(m,opt.reach?[e*.009,.08,.035]:[e*.009,-.043,.012]);return m});
            if(opt.bk){M(new THREE.CylinderGeometry(.022,.016,.022,7),'#b9884c',.036,.055,.016);M(ico(.011,0).rotateY(q()*6.28),opt.bk,.03,.07,.016);M(ico(.011,0).rotateY(q()*6.28),opt.bk,.043,.069,.02)}return {g,hd,lg,sh,am}""")

# the third picker (autumn) stood at the first one's tree on the same side, inside it: it goes to the neighbouring tree of that row
SPOT = ("for(let k=0;k<nV&&CLs.length;k++){const [tx,tz]=CLs[(k*2+ord)%CLs.length]",
        "for(let k=0;k<nV&&CLs.length;k++){/* [applewalk] the third picker at the neighbouring tree of the first one's row (it stood inside the first) */const ti=((k*2+ord)%CLs.length)^(k>>1),[tx,tz]=CLs[ti]")

CALL = "visitor(vx,GY,vz,ry,VC[(k+ord*2+crs)%VC.length],{reach:autumn&&k!==1,bk:autumn?FC[0]:false,hat:k%2?'cap':'straw'})}"
MADE = "const V=visitor(vx,GY,vz,ry,VC[(k+ord*2+crs)%VC.length],{reach:autumn&&k!==1,bk:autumn?FC[0]:false,hat:k%2?'cap':'straw'}),r=rng(o.sd+k*31+7);"

# what each variant does with the visitor V (r: its own random numbers, so the orchard's own draw is unchanged); 案4 is put together from the pieces of 案1-3

# 案1's picker: its own clock (first pick after w0, then every P s) and the arm on the basket's side, with the apple in its hand on the way down
PICK_SET = "const w0=2+r()*6,P=9+r()*4,UP=[.009,.08,.035],DN=[.019,-.02,.022],ap=new THREE.Mesh(ico(.009,0),mat(FC[0]));ap.castShadow=true;V.sh[1].add(ap);"
PICK_POSE = ("const f=s<w0?P:(s-w0)%P,e=vE(f/1.4)-vE((f-2)/1.4),d=UP.map((u,i)=>u+(DN[i]-u)*e+(i?0:.012*Math.sin(Math.PI*e)));vaim(V.am[1],d);"
             "ap.position.set(...d);ap.visible=f>0&&f<1.4&&e<.85")


# 案2's walk along the lane to the neighbouring tree and back: w0 the first start, Sa/Sb the stays at its own tree and at the other one
def walk_set(w0, sa, sb):
    return ("const N2=CLs[ti^1],A=[vx,vz],B=[N2[0]+dx,N2[1]+dz],[nx,nz]=DW(0,k%2?-.06:.06),len=Math.hypot(B[0]-A[0],B[1]-A[1]),"
            "Tt=1.2,Tw=len/.045,w0=" + w0 + ",Sa=" + sa + ",Sb=" + sb + ",P=4*Tt+2*Tw+Sa+Sb,at=f=>[A[0]+(B[0]-A[0])*f+nx*Math.sin(Math.PI*f),A[1]+(B[1]-A[1])*f+nz*Math.sin(Math.PI*f)],"
            "hdg=f=>{const p=at(f-.01),n=at(f+.01);return Math.atan2(n[0]-p[0],n[1]-p[1])},turn=(a,b,e)=>a+Math.atan2(Math.sin(b-a),Math.cos(b-a))*e;"
            "for(let f=0;f<=1;f+=.05)WK.push(at(f));")


# u: the place in the round (0 to P) at s seconds
def walk_pose(u):
    return ("const u=" + u + ",t1=Tt+Tw,t2=t1+Tt+Sb,t3=t2+Tt,t4=t3+Tw;let f=0,y=ry,d=0;"
            "if(u<Tt)y=turn(ry,hdg(0),vE(u/Tt));else if(u<t1){f=vE((u-Tt)/Tw);y=hdg(f);d=f*len}else if(u<t1+Tt){f=1;y=turn(hdg(1),ry,vE((u-t1)/Tt))}"
            "else if(u<t2)f=1;else if(u<t3){f=1;y=turn(ry,hdg(1)+Math.PI,vE((u-t2)/Tt))}else if(u<t4){f=1-vE((u-t3)/Tw);y=hdg(f)+Math.PI;d=(1-f)*len}"
            "else if(u<t4+Tt)y=turn(hdg(0)+Math.PI,ry,vE((u-t4)/Tt));"
            "/* a stride every 3 cm, easing in and out with the walk; the figure sits so the lowest edge of a swung leg is on the ground */"
            "const th=.32*Math.min(1,d/.02,(len-d)/.02)*Math.sin(Math.PI*d/.03),p=at(f);V.g.position.set(p[0],GY+.009*Math.abs(Math.sin(th))-.052*(1-Math.cos(th)),p[1]);V.g.rotation.y=y;"
            "V.lg[0].rotation.x=th;V.lg[1].rotation.x=-th;V.sh[0].rotation.x=-.6*th;if(!autumn)V.sh[1].rotation.x=.6*th")


# 案3's head: turned about y first (YXZ), and the yellow cap's brim
BRIM = ("V.hd.rotation.order='YXZ';/* the yellow cap gets a short brim in front, so its turn shows (a straw hat shows it by its tilt) */if(k%2){const br=new THREE.Mesh(new THREE.CylinderGeometry(.02,.02,.003,10),mat('#f0c23a'));"
        "br.position.set(0,.029,.012);br.castShadow=true;V.hd.add(br)}")


# a slow look from one side to the other over P s, resting at each side (-1 to 1)
def wave(u, P):
    return "Math.tanh(2.2*Math.sin(2*Math.PI*" + u + "/" + P + "))/Math.tanh(2.2)"


MOVE = {
    1: ("/* [applewalk 案1] now and then a picker brings an apple down from the branch to its basket with the arm on the basket's side (2 s), drops it in"
        " and reaches up again; one apple shows in the hand on the way down */"
        "if(autumn&&k!==1){" + PICK_SET + "vgo(V.g,s=>{" + PICK_POSE + "})}}"),
    2: ("/* [applewalk 案2] a visitor with arms down walks slowly (.045 a second, a slow stroll) along its lane to the same place at the neighbouring tree of its row, turns to it,"
        " stays a while, and walks back: the lane keeps the visitor's .17 off the row's trunks and bends .06 toward the row between them (clear of the basket"
        " on the ground); the other visitors stand in other lanes, and the stand, its sign and banners lie beyond the row the lane belongs to */"
        "if(!(autumn&&k!==1)){" + walk_set("3+r()*8", "10+r()*6", "10+r()*6") + "vgo(V.g,s=>{" + walk_pose("s<w0?P:(s-w0)%P") + "})}}"),
    3: ("/* [applewalk 案3] the head turns: in spring and summer it looks up into the blossom and turns slowly a little to each side, resting at each side;"
        " in autumn a picker looks up at the branch, and every visitor glances aside now and then */"
        "{const w0=1+r()*5,P=9+r()*4,sg=r()<.5?-1:1;" + BRIM + "vgo(V.g,s=>{const u=Math.max(0,s-w0),k0=vE(u/3);let x,y;"
        "if(!autumn){x=-(.28+.06*Math.sin(u*.7))*k0;y=sg*.34*" + wave("u", "P") + "*k0}"
        "else{const f=u%P;x=-(k!==1?.16:.04)*k0;y=sg*(Math.floor(u/P)%2?.3:-.3)*(vE((f-P+3.4)/1.2)-vE((f-P+1.2)/1.2))}"
        "V.hd.rotation.x=x;V.hd.rotation.y=y})}}"),
    4: ("/* [applewalk 案4] 案1-3 together, each visitor on its own clock: in autumn a picker brings an apple down to its basket now and then (案1), its head"
        " looking up at the branch and down to the basket with the hand, and halfway between picks it glances to one side, to the other side the next time (案3);"
        " the visitor with arms down walks to the neighbouring tree and back (案2) and looks round slowly while it stays at either tree."
        " In spring and summer the visitor looks up into the blossom and round (案3), and after a longer stay strolls to the neighbouring tree and back (案2),"
        " looking ahead as it walks. The head eases in and out of each look */"
        "{const sg=r()<.5?-1:1;" + BRIM +
        "if(autumn&&k!==1){" + PICK_SET + "vgo(V.g,s=>{" + PICK_POSE + ";const n=s<w0?0:Math.floor((s-w0)/P),gl=vE((f-4.5)/1.2)-vE((f-6.9)/1.2);"
        "V.hd.rotation.x=(-.16+.34*e)*(1-gl)-.02*gl;V.hd.rotation.y=sg*(n%2?.32:-.32)*gl})}"
        "else{" + walk_set("2+r()*6", "(autumn?10:18)+r()*8", "10+r()*6") + "const PL=9+r()*4,bump=(u,a,b)=>vE((u-a)/1.5)*vE((b-u)/1.5);"
        "/* before its first walk it is in the middle of a stay at its own tree */vgo(V.g,s=>{" + walk_pose("(s-w0+P)%P") +
        ";const m=vE(s/2)*(bump(u,t1+Tt,t2)+bump(u,t4+Tt,P)),w=" + wave("s", "PL") + ";"
        "V.hd.rotation.x=-(autumn?.08:.28+.06*Math.sin(s*.7))*m;V.hd.rotation.y=sg*(autumn?.4:.34)*w*m})}}}"),
}

# 案2 and 案4: the walkers' lanes (sampled) are kept clear of grass tufts
LANE = [
    ("const VC=['#d9534f','#e8a33a','#5b8c5a','#c47a5a','#8a6d4e','#e07a5f'],nV=",
     "const WK=[]/* [applewalk 案2] points along the walkers' lanes */,VC=['#d9534f','#e8a33a','#5b8c5a','#c47a5a','#8a6d4e','#e07a5f'],nV="),
    ("if(!underCrown(CLs.map(([cx,cz])=>[cx,cz,.215]),x,z)&&!onSteps(x,z,.02))",
     "if(!underCrown(CLs.map(([cx,cz])=>[cx,cz,.215]),x,z)&&!onSteps(x,z,.02)&&!WK.some(([a,b])=>Math.hypot(x-a,z-b)<.08))"),
]


def apply(t, v):
    t = rep(t, *HELP)
    t = rep(t, *NOTE)
    t = rep(t, *BODY)
    t = rep(t, *SPOT)
    t = rep(t, CALL, MADE + MOVE[v])
    if v in (2, 4):
        for a, b in LANE:
            t = rep(t, a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=sorted(MOVE))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in sorted(MOVE):
            assert apply(t, v).count('\n') == t.count('\n')
        print('check ok', sorted(MOVE))
        return
    if not a.o or not a.variant:
        sys.exit('give --variant N and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()
