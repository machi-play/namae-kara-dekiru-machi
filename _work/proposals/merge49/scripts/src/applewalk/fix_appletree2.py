#!/usr/bin/env python3
"""りんごの木 案A–D (on top of 案6): the apples no longer sink half into the leaves.

案6 sank every apple just past half into a clump's faces, so the leaves seemed to swallow them. Each variant here keeps 案6's rules (few, spaced at least
three radii apart, never inside another clump, inside the cell, the pickers picking real apples of their tree that leave it and grow back) and changes
only how an apple meets the leaves:

  A  表にのせる   apples sit on the outside of the leaves, a tenth of their depth in the faces, a little larger (radius .018); three on the pickers'
                  side sit against the underside of the leaves, as little sunk.
  B  絵本ふう     fewer and bigger (up to 8, radius .021), simple round glossy apples, each with a stem and a leaf, sitting on the upper and side faces
                  (a tenth sunk), two of them against the underside on the pickers' side. Every apple in the town (baskets, stand, hand) takes the shape.
  C  ぶら下がる   every apple hangs on a short stalk from the underside of the leaves near their outer edge, not sunk at all; three on the pickers' side.
  D  のせる＋さげる six sit on the top of the leaves (a tenth sunk), four hang on stalks under their outer edge, three hang on the pickers' side.

Every variant: an apple either touches the leaves (a tenth of its depth along the face's normal in them) or hangs on a stalk whose top is in the leaves;
none touches a limb, the trunk or another apple; hanging ones keep clear of the walkers' heads in their lanes (each side of the row, .17 out at the trees,
.11 halfway between them) and of the pickers' heads. Each slot keeps its three draws of the plot's random numbers, used or not, so nothing else
in the town moves. A picked apple shrinks into the point it hangs from (its stalk's top), or its centre, and grows back from there.
Summer: green fruit the same way (6 slots; B 4), and a paper bag (果実袋) that would meet one is left off (its draws still taken).

Also (every variant): the orchard walker's yellow cap (main has a coarse 20-faced lump on the head; 案4 gave it a brim, a whole disc through the face)
is a smooth round crown on the head with a half-round peak in front, both on the head's pivot, so it turns and nods with the head.

usage: fix_appletree2.py --check [--src IN] | --variant A|B|C|D [--src IN] -o OUT    (never writes into /home/user/name-town/)
IN is 案6 (fix_appletree.py's output; default /home/user/proposals/applewalk/v6.html) or main (案6 is applied first)."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_appletree  # noqa: E402

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)
V6 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v6.html')


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


OLD_HEAD = ("/* [appletree] the apples as free low-poly apple trees hang them (Quaternius' Apple_4, CC0): few and far apart on the outside of the leaves, each sunk"
            " about half into a clump's own faces. fP(g)")
NEW_HEAD = "/* [appletree2 %s] %s. fP(g)"
HEADS = {
    'A': 'the apples sit on the outside of the leaves, only a tenth of their depth in a clump\'s faces',
    'B': 'few big round glossy apples, picture-book style, sitting on the upper and side faces of the leaves, a tenth sunk',
    'C': 'the apples hang on short stalks from the underside of the leaves, near their outer edge',
    'D': 'some apples sit on top of the leaves (a tenth sunk), the others hang on short stalks under them',
}
OLD_FRUIT = fix_appletree.NEW_FRUIT[fix_appletree.NEW_FRUIT.index('/* n slots, each on clump f%4'):]

# the slots of one tree: [kind, a, b]; kind s: on the faces, elevation a..b from the clump's centre; u: against the underside on the pickers' side,
# along the row at a (.05 apart), across at -b; h: hanging under the outer edge; p: hanging on the pickers' side (as u); 0: drawn, left empty
SLOTS = {
    'A': (["['s',-.35,.7]"] * 10 + ["['u',%g,.112]" % a for a in (-.05, 0, .05)], ["['s',-.3,.6]"] * 6),
    'B': (["['s',.1,.75]"] * 6 + ['0'] * 5 + ["['u',%g,.112]" % a for a in (-.03, .03)], ["['s',.1,.7]"] * 4 + ['0'] * 2),
    'C': (["['h']"] * 10 + ["['p',%g,.108]" % a for a in (-.05, 0, .05)], ["['h']"] * 6),
    'D': (["['s',.25,.95]"] * 6 + ["['h']"] * 4 + ["['p',%g,.108]" % a for a in (-.05, 0, .05)], ["['s',.25,.95]"] * 4 + ["['h']"] * 2),
}
RAD = {'A': (.018, .016), 'B': (.021, .018), 'C': (.016, .015), 'D': (.017, .015)}


def fruit_js(v):
    kinds = set(''.join(SLOTS[v][0] + SLOTS[v][1]).replace("'", ' ').split()) & {'s', 'u', 'h', 'p'}
    hang = bool(kinds & {'h', 'p'})
    J = []
    J.append("/* fruitOn(CL,SL,cols,r,tx,tz): the apples of the tree at (tx,tz), one slot of SL each (three draws each: a turn round, a height, the apple's own"
             " turn); returns those hung (centre p, size r, colour c, turn y, and for a hanging one the top of its stalk o)."
             + (" ex(ny): how far an upright apple reaches from its centre toward a face whose normal is ny up;" if 's' in kinds else "") +
             " LB: the tree's limbs, twigs and trunk (ends, radius); "
             "a spot must lie in the cell, three radii from every apple, clear of the limbs, and of the other clumps */")
    J.append("const fruitOn=(CL,SL,cols,r,tx,tz)=>{const U=new THREE.Vector3(),O=new THREE.Vector3(),H=[],V3=(x,y,z)=>new THREE.Vector3(x,y,z),"
             + ("ex=ny=>r*Math.sqrt(.98-.34*ny*ny)," if 's' in kinds else "") +
             "LB=CL.flatMap(c=>{const a=V3(tx,GY+.088,tz),b=V3(c[0],c[1]-.02,c[2]),g=Math.atan2(c[2]-tz,c[0]-tx),m=a.clone().lerp(b,.55);"
             "return [[new THREE.Line3(a,b),.018],[new THREE.Line3(m,m.clone().add(V3(Math.cos(g+.9)*.05,.05,Math.sin(g+.9)*.05))),.007]]}).concat([[new THREE.Line3(V3(tx,GY,tz),V3(tx,GY+.1,tz)),.03]]),"
             "lb=v=>LB.every(([s,w])=>s.closestPointToPoint(v,true,O).distanceTo(v)>=r+w+.002)"
             + (",/* lane(v): how far v keeps inside the walkers' lanes (each side of the row, .17 out at the trees, .11 halfway between them), less a head with its"
                " hat (.036) */lane=v=>{const [al,ac]=DW(v.x-tx,v.z-tz);return .17-.06*Math.sin(Math.PI*Math.min(1,Math.abs(al)/.5))-.036-Math.abs(ac)}" if 'h' in kinds else "")
             + (",/* under(x,z): the underside of the leaves straight above (x,z): its height and its clump, or null */"
                "under=(x,z)=>{let y=1e9,on=null;U.set(x,GY,z);CL.forEach(c=>{const s=upF(c[5],U);if(s!==null&&GY+s<y){y=GY+s;on=c}});return on&&[y,on]}" if kinds & {'u', 'h', 'p'} else "")
             + ";")
    J.append("for(let f=0;f<SL.length;f++){const [kd,A,B]=SL[f]||[],cl=CL[f%CL.length],a0=q()*6.28,e0=q(),yw=q()*6.28;if(!kd)continue;"
             "let p=null,on=cl,o=null;for(let t=0;t<6&&!p;t++){let v;")
    if 's' in kinds:
        J.append("/* s: where a ray from the clump's centre leaves its faces, the apple's centre out along that face's normal by .8 of its reach (a tenth in);"
                 " each try a golden angle round */"
                 "if(kd==='s'){const a=a0+t*2.4,el=A+(e0+t*.618)%1*(B-A);O.set(cl[0],cl[1],cl[2]);U.set(Math.cos(a)*Math.cos(el),Math.sin(el)*cl[4],Math.sin(a)*Math.cos(el)).normalize();"
                 "const [s,pl]=outF(cl[5],O,U);on=cl;v=O.clone().addScaledVector(U,s).addScaledVector(pl.normal,.8*ex(pl.normal.y))}")
    if kinds & {'u', 'p'}:
        J.append("/* u, p: on the pickers' side (toward -v), along the row at A, across at -B (a little nearer the trunk each try); u: its top against the"
                 " underside (a tenth in), p: hanging .6 of its radius lower on a stalk */"
                 "if(kd==='u'||kd==='p'){const [dx,dz]=DW(A+.008*(e0-.5),-B-.01*a0/6.28+.01*t),w=under(tx+dx,tz+dz);if(!w)continue;on=w[1];"
                 "v=V3(tx+dx,w[0]-(kd==='u'?.64*r:1.4*r),tz+dz);if(kd==='p')o=V3(v.x,w[0]+.003,v.z)}")
    if 'h' in kinds:
        J.append("/* h: under the outer edge of the clump (.75 to .45 of its radius out from its centre, away from the trunk), hanging 1.4 radii below the"
                 " leaves on a stalk; clear of the walkers' heads in their lanes */"
                 "if(kd==='h'){const g=Math.atan2(cl[2]-tz,cl[0]-tx)+(a0/6.28-.5)*2.6+t*.9*(t%2?1:-1),d=(.75-.06*t)*cl[3],w=under(cl[0]+Math.cos(g)*d,cl[2]+Math.sin(g)*d);if(!w)continue;"
                 "on=w[1];v=V3(cl[0]+Math.cos(g)*d,w[0]-1.4*r,cl[2]+Math.sin(g)*d);o=V3(v.x,w[0]+.003,v.z);if(lane(v)<r+.008)continue}")
    chk = ("if(Math.abs(v.x-x0)<=.5-r*1.05&&Math.abs(v.z-z0)<=.5-r*1.05&&lb(v)&&H.every(w=>w.p.distanceTo(v)>=3*r"
           + ("&&(Math.hypot(w.p.x-v.x,w.p.z-v.z)>=2.7*r||Math.abs(w.p.y-v.y)>=3.4*r)" if hang else "")
           + ")&&CL.every(c=>" + ("o?sdF(c[5],v)>=r:" if hang else "") + "c===on||sdF(c[5],v)>1.1*r))p=v}")
    J.append(chk)
    J.append("if(p){const c=cols[f%cols.length];apple(p.x,p.y,p.z,r,c,yw" + (",o?o.y-p.y:0" if hang else "") + ");H.push({p,r,c,y:yw"
             + (",o" if hang else "") + "})}}return H};")
    return ''.join(J)


# a hanging apple carries its stalk: a thin stem from its top up to the leaves, in the same geometry (so it leaves the tree with it)
APPLE = ("apple=(x,y,z,r,col,yaw=q()*6.28)=>put(aG(r,col,yaw).translate(x,y,z),'#ffffff',AMO),",
         "apple=(x,y,z,r,col,yaw=q()*6.28,st=0)=>put((st?BGU.mergeGeometries([aG(r,col,yaw),(()=>{const g=new THREE.CylinderGeometry(.07*r,.09*r,st-.5*r,4,1,true)"
         ".translate(0,(st+.5*r)/2,0).toNonIndexed();g.deleteAttribute('uv');g.setAttribute('color',new THREE.Float32BufferAttribute(Array(g.attributes.position.count).fill(ASt.toArray()).flat(),3));return g})()]):aG(r,col,yaw))"
         ".translate(x,y,z),'#ffffff',AMO)/* [appletree2] st: a hanging apple's stalk, up to st above its centre */,")

# aSc: a hanging apple's vertices reach up its stalk, and it shrinks into the stalk's top
SC_OLD = ("const at=B.geometry.attributes.position,R=1.3*a.r;let i0=-1,i1=-1;for(let i=0;i<at.count;i++)if(Math.abs(at.getX(i)-a.p.x)<R&&Math.abs(at.getY(i)-a.p.y)<R&&Math.abs(at.getZ(i)-a.p.z)<R){if(i0<0)i0=i;i1=i}"
          "if(i0<0)return;a.v={at,i0,o:at.array.slice(i0*3,i1*3+3)}}const {at,i0,o}=a.v,c=a.p.toArray();")
SC_NEW = ("const at=B.geometry.attributes.position,R=1.3*a.r,Y=a.o?a.o.y-a.p.y+.001:R;let i0=-1,i1=-1;for(let i=0;i<at.count;i++){const y=at.getY(i)-a.p.y;if(Math.abs(at.getX(i)-a.p.x)<R&&y>-R&&y<Y&&Math.abs(at.getZ(i)-a.p.z)<R){if(i0<0)i0=i;i1=i}}"
          "if(i0<0)return;a.v={at,i0,o:at.array.slice(i0*3,i1*3+3)}}const {at,i0,o}=a.v,c=(a.o||a.p).toArray()/* [appletree2] a hanging one shrinks into its stalk's top */;")

OLD_CALL = fix_appletree.FRUIT_CALL[1]
BAG_OLD = ("const bagOn=(CL,n,r0=.011)=>{for(let f=0;f<n;f++){const [fx,fy,fz]=onC2(CL[f%CL.length],-.75,.15);put(",
           )
BAG_NEW = ("/* [appletree2] none where it would meet a fruit of H (its draws still taken) */const bagOn=(CL,n,r0=.011,H=[])=>{for(let f=0;f<n;f++){const [fx,fy,fz]=onC2(CL[f%CL.length],-.75,.15);"
           "if(H.some(a=>Math.hypot(a.p.x-fx,a.p.z-fz)<a.r+r0*1.6&&a.p.y-a.r<fy+r0*.5&&(a.o||a.p).y+a.r>fy-r0*3)){q();continue}put(")

# the walker's yellow cap: a smooth round crown on the head and a half-round peak in front (main: a 20-faced lump; 案4: a full disc through the face)
CAP_OLD = "else M(ico(.022,0).scale(1,.55,1),'#f0c23a',0,.038,0,hd);"
CAP_NEW = ("else{/* [appletree2] a cap: a smooth round crown over the top of the head, and a peak in front at its rim; both turn and nod with the head */"
           "M(new THREE.SphereGeometry(.0235,12,5,0,6.283,0,1.571).scale(1,.85,1),'#f0c23a',0,.027,0,hd);M(new THREE.CylinderGeometry(.0235,.0235,.003,10,1,false,-1.571,3.1416).scale(1,1,1.6),'#f0c23a',0,.0265,0,hd)}")
BRIM_OLD = ("/* the yellow cap gets a short brim in front, so its turn shows (a straw hat shows it by its tilt) */if(k%2){const br=new THREE.Mesh(new THREE.CylinderGeometry(.02,.02,.003,10),mat('#f0c23a'));"
            "br.position.set(0,.029,.012);br.castShadow=true;V.hd.add(br)}")

# B: a simple round glossy apple, a stem and always a leaf, one even colour with a little light on top (the town's every apple)
B_SHAPE_OLD = "LatheGeometry([[0,-.6],[.38,-.79],[.8,-.62],[.99,-.2],[.97,.25],[.74,.68],[.36,.8],[0,.6]].map(([a,b])=>new THREE.Vector2(a,b)),8)"
B_SHAPE_NEW = "LatheGeometry([[0,-.82],[.45,-.86],[.82,-.6],[1,-.12],[.98,.3],[.78,.66],[.38,.82],[0,.66]].map(([a,b])=>new THREE.Vector2(a,b)),12)"
B_AMO_OLD = "AMO={vertexColors:true,flatShading:false,roughness:.55}"
B_AMO_NEW = "AMO={vertexColors:true,flatShading:false,roughness:.3}/* [appletree2 B] glossy */"
B_COL_OLD = ("G=aT.slice(0,h<.34?3:2).map((g,i)=>{g=g.clone();const p=g.attributes.position,a=new Float32Array(p.count*3);for(let v=0;v<p.count;v++){if(i===0){const x=p.getX(v),y=p.getY(v),"
             "s=Math.max(0,Math.min(1,(x+.15)/1.1));cl.copy(c0).lerp(AYG,.55*s*s+.3*Math.max(0,(y-.45)/.4)).multiplyScalar(.8+.2*Math.min(1,(y+.8)/1.2))}")
B_COL_NEW = ("G=aT.map((g,i)=>{g=g.clone();const p=g.attributes.position,a=new Float32Array(p.count*3);for(let v=0;v<p.count;v++){if(i===0){const y=p.getY(v);"
             "cl.copy(c0).multiplyScalar(.86+.16*Math.min(1,(y+.9)/1.5))}")
B_AYG = ("AYG=new THREE.Color('#b8b648'),", "")
B_LEAF_OLD = "return g.rotateZ(.55).translate(.06,.96,0)})()]"
B_LEAF_NEW = "return g.scale(1.3,1,1.3).rotateZ(.55).translate(.06,.96,0)})()]"


def apply(t, v):
    if '[appletree]' not in t:
        t = fix_appletree.apply(t)
    if '[appletree2' in t:
        sys.exit('already has [appletree2]')
    au, su = SLOTS[v]
    ra, rs = RAD[v]
    t = rep(t, OLD_HEAD, NEW_HEAD % (v, HEADS[v]))
    t = rep(t, OLD_FRUIT, fruit_js(v))
    hang = v in 'CD'
    if not any("'s'" in x for x in au + su):  # no apple on the faces: no rays out of them
        t = rep(t, ",outF=(F,o,u)=>{let t=1e9,h=null;F.forEach(pl=>{const dn=pl.normal.dot(u);if(dn>1e-6){const s=-pl.distanceToPoint(o)/dn;if(s<t){t=s;h=pl}}});return [t,h]};", ";")
        t = rep(t, "sdF: how far a point lies outside them; outF(F,o,u): where a ray from o (inside) along u leaves them, and that face */", "sdF: how far a point lies outside them */")
    if hang:
        t = rep(t, *APPLE)
        t = rep(t, SC_OLD, SC_NEW)
    t = rep(t, BAG_OLD[0], BAG_NEW)
    t = rep(t, OLD_CALL, "if(summer)bagOn(CL,3,.011,fruitOn(CL,[%s],[GRN],%g,x,z));if(autumn)AP.push(fruitOn(CL,[%s],FC,%g,x,z))"
            % (','.join(su), rs, ','.join(au), ra))
    t = rep(t, CAP_OLD, CAP_NEW)
    t = rep(t, BRIM_OLD, '')
    if v == 'B':
        for a, b in ((B_SHAPE_OLD, B_SHAPE_NEW), (B_AMO_OLD, B_AMO_NEW), (B_COL_OLD, B_COL_NEW), (B_LEAF_OLD, B_LEAF_NEW), B_AYG):
            t = rep(t, a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=V6)
    p.add_argument('--variant', choices=sorted(SLOTS))
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in sorted(SLOTS):
            u = apply(t, v)
            assert u.count('\n') == t.count('\n') - 0 and '-.05*r)}' not in u and 'br.position.set(0,.029,.012)' not in u and 'ico(.022,0)' not in u, v
            print('check ok', v)
        return
    if not (a.o and a.variant):
        sys.exit('give --variant and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()
