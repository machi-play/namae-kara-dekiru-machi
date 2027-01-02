#!/usr/bin/env python3
"""流れ星: occasional shooting stars on a 満天の星 night (fx 'stars', time 夜).

They are drawn on the app's own sky dome (renderOrder -10, no depth test, added light, the horizon fade of
the dome's shader), like the Dipper and the comet: behind the town, which is drawn after and covers them.

  python3 fix_meteor.py --check --src IN            only verify every anchor occurs exactly once
  python3 fix_meteor.py --src IN -o OUT [--variant N]   write the patched app (N = 1, 2 or 3; default 1)

  1  a thin short white streak, fast, with a fading tail (as in videos of real meteors)
  2  a little longer and brighter, slower, with a faint warm-white glow at its head (a bright fireball)
  3  as 1, but now and then a second one follows the first in quick succession, parallel to it (a meteor shower)
"""
import argparse, os, sys

ANCHOR = "        dm.traverse(o=>{if(o!==dm&&o.material)o.material.onBeforeCompile=HZ});"

# per variant: duration (ms), path length (rad of sky), tail length (share of the path), core width (css px), peak brightness
P = {1: dict(d0=500, dd=300, l0=.12, dl=.09, tl=.5, w=1.3, br=1),
     2: dict(d0=1000, dd=200, l0=.18, dl=.1, tl=.6, w=1.8, br=1.15),
     3: dict(d0=500, dd=300, l0=.12, dl=.09, tl=.5, w=1.3, br=1)}

DOC = {1: "a thin white streak, gone within a second, its tail fading behind its head, as in a video of a real one",
       2: "a slower, slightly longer and brighter streak with a faint warm-white glow at its head, as a bright fireball looks",
       3: "a thin white streak, gone within a second, its tail fading behind its head; now and then a second one follows close by, parallel to it, as in a meteor shower"}


def block(v):
    p = P[v]
    head = v == 2
    twin = v == 3
    js = []
    js.append("""        /* 流れ星: every 8-20 s a meteor runs down across the upper sky of the current view: %s.
           It lies on the dome (behind the town, which is drawn after it and covers it; faded under the horizon by the dome's shader), along a great circle, never across the moon%s.
           Its path is chosen only where the sky is open: not over the island and whatever stands on it, unless the eye is down among it (with no open sky in view it looks again 2 s later). With reduced motion nothing runs, so none appears */
        if(SX){const V3=THREE.Vector3,R=.95,K=24,D2R=Math.PI/180,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},
            mp=new Float32Array((K+1)*9),mc=new Float32Array((K+1)*9),ix=[];
          /* K+1 columns from the tail (0) to the head (K), 3 rows across: dark edges, a bright core growing toward the head */
          for(let i=0;i<=K;i++){const b=Math.pow(i/K,1.8);for(let r=0;r<3;r++)mc.fill(r===1?b:0,(i*3+r)*3,(i*3+r)*3+3);if(i<K)for(let r=0;r<2;r++){const a=i*3+r;ix.push(a,a+3,a+1,a+1,a+3,a+4)}}
          const mg=new THREE.BufferGeometry();mg.setAttribute('position',new THREE.BufferAttribute(mp,3));mg.setAttribute('color',new THREE.BufferAttribute(mc,3));mg.setIndex(ix);
          const mm=new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false}),me=new THREE.Mesh(mg,mm);
          me.renderOrder=-10;me.frustumCulled=false;me.visible=false;dm.add(me);""" % (DOC[v], " or the comet"))
    if head:
        js.append("""
          /* the head's faint warm-white glow: a soft point of fixed size on screen */
          const hp=new Float32Array(3),hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.BufferAttribute(hp,3));
          const hm=new THREE.PointsMaterial({size:10,sizeAttenuation:false,map:dot,color:'#fff0d8',blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false}),he=new THREE.Points(hg,hm);
          he.renderOrder=-9;he.frustumCulled=false;he.visible=false;dm.add(he);""")
    js.append("""
          const qi=new THREE.Quaternion(),A=new V3(),Tg=new V3(),nm=new V3(),d0=new V3(),d1=new V3(),w0=new V3(),mdir=new V3(),pj=new V3(),ray=new THREE.Ray(),
            box=new THREE.Box3(new V3(-N/2-.5,BOT,-N/2-.5),new V3(N/2+.5,L.maxE*STEP+2.5,N/2+.5)),gc=(a,o)=>o.copy(A).multiplyScalar(Math.cos(a)).addScaledVector(Tg,Math.sin(a)),
            wait=()=>8000+Math.random()*12000;
          let s0=-1,nx=null,len=0,dur=0%s;
          /* a path: it starts in the upper part of the view and runs down at 25-65° from the vertical, to the left or the right; it must stay above the horizon, clear of the name sign (the view's top left corner), the island and the moon%s */
          const pick=()=>{camera.updateMatrixWorld();qi.copy(dm.quaternion).invert();const nL=HU.uN.value,inB=box.containsPoint(camera.position);
            if(moon&&moon.visible)mdir.copy(moon.position).sub(camera.position).normalize();
            for(let k=0;k<12;k++){""" % (",lp=null,tw=false" if twin else "", " (and the comet)"))
    if twin:
        js.append("""let x,y,a,s;if(tw&&lp){/* the second of a pair: parallel to the first, a little to its side */const o=(Math.random()<.5?-1:1)*(.08+Math.random()*.1);[x,y,a,s]=lp;x+=o*Math.cos(a)/camera.aspect;y+=o*s*Math.sin(a)+(Math.random()-.5)*.1}
              else{x=Math.random()*1.35-.6;y=.25+Math.random()*.55;a=(25+Math.random()*40)*D2R;s=Math.random()<.5?-1:1}
              d0.set(x,y,.5).unproject(camera).sub(camera.position).normalize().applyQuaternion(qi);d1.set(x+s*Math.sin(a)*.1/camera.aspect,y-Math.cos(a)*.1,.5).unproject(camera).sub(camera.position).normalize().applyQuaternion(qi);""")
    else:
        js.append("""const x=Math.random()*1.35-.6,y=.25+Math.random()*.55,a=(25+Math.random()*40)*D2R,s=Math.random()<.5?-1:1;
              d0.set(x,y,.5).unproject(camera).sub(camera.position).normalize().applyQuaternion(qi);d1.set(x+s*Math.sin(a)*.1/camera.aspect,y-Math.cos(a)*.1,.5).unproject(camera).sub(camera.position).normalize().applyQuaternion(qi);""")
    js.append("""
              A.copy(d0);Tg.copy(d1).addScaledVector(A,-d1.dot(A)).normalize();len=%s+Math.random()*%s;let ok=true;
              for(let u=0;u<=1&&ok;u+=.25){gc(len*u,d0);w0.copy(d0).applyQuaternion(dm.quaternion);ray.set(camera.position,w0);
                pj.copy(w0).add(camera.position).project(camera);ok=d0.dot(nL)>.04&&!(pj.x<-.68&&pj.y>.42)&&(inB||!ray.intersectsBox(box))&&!(moon&&moon.visible&&w0.angleTo(mdir)<.12)%s}
              if(ok){nm.crossVectors(A,Tg);dur=%d+Math.random()*%d;%sreturn true}}
            return false};""" % (p['l0'], p['dl'], "&&!(T.cv.has('comet')&&d0.angleTo(dm.userData.ref)<.25)", p['d0'], p['dd'], "lp=[x,y,a,s];" if twin else ""))
    # the scheduler and the per-frame shape
    nxt = "tw=!tw&&Math.random()<.2;nx=t+(tw?200+Math.random()*400:wait())" if twin else "nx=t+wait()"
    rst = "tw=false;" if twin else ""
    js.append("""
          anim.push(t=>{if(nx===null||t<s0||nx-t>20000){s0=-1;%snx=t+wait();me.visible=%sfalse}
            if(s0<0){if(t<nx)return;if(!pick()){%snx=t+2000;return}s0=t}
            const e=(t-s0)/dur;if(e>=1){s0=-1;%s;me.visible=%sfalse;return}
            /* the head runs on at an even speed; the tail trails it; the whole flares up at once and fades out over the second half */
            const env=sm(0,.12,e)*(1-sm(.55,1,e)),ah=len*e,ta=Math.max(0,ah-%s*len),w=%s*2*Math.tan(camera.fov*D2R/2)/(renderer.domElement.clientHeight||1);
            for(let i=0;i<=K;i++){gc(ta+(ah-ta)*i/K,d0);const wi=w*(.35+.65*i/K);for(let r=0;r<3;r++)d1.copy(d0).addScaledVector(nm,wi*(r-1)).normalize().multiplyScalar(R).toArray(mp,(i*3+r)*3)}
            mg.attributes.position.needsUpdate=true;mm.color.setScalar(%s);me.visible=true""" % (
        rst, "he.visible=" if head else "", rst, nxt, "he.visible=" if head else "", p['tl'], p['w'], "env" if p['br'] == 1 else "env*%s" % p['br']))
    if head:
        js.append(""";
            gc(ah,d0).multiplyScalar(R*.999).toArray(hp);hg.attributes.position.needsUpdate=true;hm.color.set('#fff0d8').multiplyScalar(env*.7);he.visible=true""")
    js.append("})}\n")
    return "".join(js)


def edits(v):
    return [(ANCHOR, block(v) + ANCHOR)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(P))
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    for old, _ in edits(a.variant):
        n = src.count(old)
        if n != 1:
            sys.exit('anchor occurs %d times (need 1): %r' % (n, old[:80]))
    if a.check:
        print('ok: all anchors occur exactly once')
        return
    if not a.out:
        sys.exit('give -o OUT (or --check)')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    for old, new in edits(a.variant):
        src = src.replace(old, new, 1)
    open(out, 'w', encoding='utf-8').write(src)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
