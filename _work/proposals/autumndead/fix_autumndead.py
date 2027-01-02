"""autumndead: remove the autumn birds that are never drawn.

The user chose the starling flock (ムクドリ, autumnbirds variant 2) for an inland autumn.
Main keeps that choice as a constant (AV=2), so the グレイラグ goose (マガン) and crow (カラス)
branches, the formation flight they used, and the fading materials only they needed are never run.
This replaces the whole autumn-bird block with the starling flock alone. The flock itself is
unchanged: the same colours, the same wings and body, the same eleven birds on the same paths,
casting shadows and fully opaque as before.

  python3 fix_autumndead.py --check --src index.html
  python3 fix_autumndead.py --src index.html -o out.html

Refuses to write anything into /home/user/name-town/.
"""
import argparse, hashlib, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')
S = '      /* [autumnbirds] autumn inland (October–November'
E = '      if(reduce.matches)anim.push(()=>{});/* the birds keep flying'
OLD_SHA = 'df6d29aebd0f7eb206bcb6c34c76b23423cd7f1f3d3382a82a7f19253d5ff32c'

NEW = """      /* [autumnbirds] autumn inland (October–November, or an autumn named by a character), in place of the brown sparrows: a wheeling flock of ムクドリ,
         dark enough to stand out against the straw-coloured autumn grass and the evening light */
      if(aut){const am=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.7,metalness:0},o)),
          pt=(g,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);return o},D2={side:THREE.DoubleSide};
        /* materials, one set per town, shared by the flock */
        const C={body:'#4a423b',bel:'#6a6058',neck:'#2b2724',face:'#ece8e0',bill:'#f0a326',w1:'#3f3832',w2:'#3a332e',w3:'#26221f',tail:'#2b2724'},
          mB=am(C.body),mE=am(C.bel),mN=am(C.neck),mF=am(C.face),mK=am(C.bill),mEy=am('#0e0d12',{roughness:.2}),
          m1=am(C.w1,D2),m2=am(C.w2,D2),m3=am(C.w3,D2),mT=am(C.tail,D2);
        /* wings: an inner panel from the shoulder, an outer panel from the elbow, then the tip; the pieces only meet along their edges */
        const W={i:[.045,0,0, -.04,0,0, -.03,0,.09, .045,0,0, -.03,0,.09, .025,0,.09],o:[.025,0,0, -.03,0,0, -.05,0,.055],t:[.025,0,0, -.05,0,.055, -.065,0,.1],e:.085,
              tl:[-.075,0,.022, -.075,0,-.022, -.12,0,-.026, -.075,0,.022, -.12,0,-.026, -.12,0,.026],sc:1.35};
        const gI=tri(W.i),gO=tri(W.o),gT=tri(W.t),gTl=tri(W.tl);
        /* ムクドリ: dark grey-brown, a blackish head with white cheeks, an orange bill, a pale rump */
        const mkA=()=>{const b=new THREE.Group(),roll=new THREE.Group();b.add(roll);
          roll.add(pt(SPH(.04,12,10),mB,0,0,0,2.1,.88,.9),pt(SPH(.036,12,10),mE,.008,-.012,0,1.8,.7,.82),pt(SPH(.028,10,8),mN,.08,.014,0,1.1,1,.95),
            pt(new THREE.ConeGeometry(.009,.035,6).rotateZ(-Math.PI/2),mK,.118,.01,0),pt(SPH(.013,8,6),mF,-.055,.022,0,1.3,.5,1));
          [-1,1].forEach(sd=>{roll.add(pt(SPH(.011,8,6),mF,.078,.006,sd*.022,1.3,.9,.6),pt(SPH(.0048,8,6),mEy,.096,.024,sd*.02))});
          roll.add(new THREE.Mesh(gTl,mT));
          const wings=[-1,1].map(sd=>{const sh=new THREE.Group();sh.position.set(0,.01,sd*.028);sh.scale.z=sd;sh.add(new THREE.Mesh(gI,m1));
            const el=new THREE.Group();el.position.z=W.e;el.add(new THREE.Mesh(gO,m2),new THREE.Mesh(gT,m3));sh.add(el);roll.add(sh);return [sh,el,sd]});
          b.traverse(m=>{if(m.isMesh)m.castShadow=true});b.scale.setScalar(W.sc);b.userData.bird=1;return [b,roll,wings]};
        /* the mountain's height under a point, from above (a cone over its foot is never lower than its concave slopes) */
        const pk=world.userData.peak,mtH=(x,z,m=0)=>mtTop&&pk?mtTop*Math.max(0,1-(Math.hypot(x-pk[0],z-pk[2])-m)/(N*.5)):0;
        /* a flock of eleven wheeling round over the town in a loose, breathing cloud: flap-flap-glide */
        const R=N*.17,q=rng(hash('muku|'+T.key)),K=11,off=[...Array(K)].map(()=>[(q()-.5)*2.2,(q()-.5)*.6,(q()-.5)*1.5,q()*6.28]);
        let fh=top-.3;for(let s=0;s<72;s++){const a=s/72*6.2832,px=Math.cos(a)*R,pz=Math.sin(a)*R;COL.forEach(c=>{if(px>c[0]-1.6&&px<c[3]+1.6&&pz>c[2]-1.6&&pz<c[5]+1.6)fh=Math.max(fh,c[4]+.75)});
          fh=Math.max(fh,mtH(px,pz,1.6)+.9)}
        for(let k=0;k<K;k++){const [b,roll,wings]=mkA(),o=off[k];world.add(b);
          anim.push(t=>{const a=t*.00028+o[3]*.02,cx=Math.cos(a)*R,cz=Math.sin(a)*R,hx=-Math.sin(a),hz=Math.cos(a),
              sx=o[0]+Math.sin(t*.0007+o[3])*.35,sy=o[1]+Math.sin(t*.0011+o[3]*1.3)*.12,sz=o[2]+Math.cos(t*.0008+o[3])*.3,
              cyc=(t*.00045+o[3]*.13)%1,glide=cyc>.6,f=glide?.15:Math.sin(t*.019+o[3]*2);
            b.position.set(cx+hx*sx-hz*sz,fh+R3.birdUp()+sy+Math.sin(t*.0013)*.15-(glide?0:f*.012),cz+hz*sx+hx*sz);
            b.rotation.y=-Math.atan2(hz,hx)+Math.sin(t*.0009+o[3])*.12;roll.rotation.x=-.22;
            wings.forEach(([sh,el,sd])=>{sh.rotation.x=-sd*f*.42;el.rotation.x=-f*.25})})}}
"""


def apply(t):
    assert t.count(S) == 1, 'start anchor'
    assert t.count(E) == 1, 'end anchor'
    i, j = t.index(S), t.index(E)
    assert i < j
    blk = t[i:j]
    assert hashlib.sha256(blk.encode('utf-8')).hexdigest() == OLD_SHA, 'the autumn-bird block is not the expected one'
    return t[:i] + NEW + t[j:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    out = apply(t)
    for w in ("kind==='gan'", "'karasu'", 'AV=2', 'fadeK', 'マガン'):
        assert w not in out, w
    if a.check:
        print('check ok', hashlib.md5(t.encode('utf-8')).hexdigest(), len(t) - len(out), 'chars removed')
        return
    if not a.o:
        sys.exit('give -o')
    o = os.path.realpath(a.o)
    if o.startswith(os.path.dirname(MAIN) + os.sep):
        sys.exit('refusing to write into /home/user/name-town/: ' + a.o)
    open(a.o, 'w', encoding='utf-8').write(out)
    print('wrote', a.o, hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()
