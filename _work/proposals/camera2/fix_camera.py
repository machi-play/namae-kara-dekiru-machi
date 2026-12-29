#!/usr/bin/env python3
"""[camera2] later_list 29 / 7 / 6 + the jerky camera: the camera comes closer (1/3 of today's closest view), zooming goes toward the pointer,
the double tap no longer jumps back to the middle, and the eye is kept out of buildings, trees and hills without jumps.

  python3 fix_camera.py [--variant N] [-o OUT] [--src index.html]   write the patched app (default N = 2, the proposal; default OUT: the source, i.e. in place)
  python3 fix_camera.py --check [--src index.html]                   only verify that every anchor of every variant is found exactly once; writes nothing

  Every variant 1..4 has the same zoom and the same two fixes:
     29 the closest view is wide*.087 (portrait *.8), 1/3 of today's wide*.26
     7  the wheel, a pinch (its midpoint), a trackpad pinch and a double click/tap zoom toward the spot under the pointer, which stays under it
        (as on a map), within the reach the two-finger move already has; ＋/− and the keys still zoom on the middle
     6  a double click/tap only zooms in (by half, toward its spot); at the closest zoom it does nothing (it no longer jumps all the way out and back to the middle)
  The old closest distance (wide*.26) stays the point where the view has settled onto the ground and the move reach is full, so everything from
  the first view down to that distance behaves exactly as before.
  They differ in how the eye is kept out of things (the cause of the jerks: today's eye jumps back in 15% steps when it is inside a building box):
     --variant 1  today's way (15% steps out of the building boxes) + a lift round the target out of roofs, crowns and hills    (jerky; for comparison)
     --variant 2  the proposal: the eye never goes below a smooth floor laid over everything (+.12); it rises and sinks as smoothly as it moves
     --variant 3  nothing keeps the eye out (it may enter buildings, trees and hills)                                         (for comparison)
     --variant 4  nothing keeps the eye out, but whatever comes within .55 of the eye dissolves (screen-door), gone at .15      (for comparison)
  --variant 0 writes the app unchanged.
Every replacement is exact-once.
"""
import argparse

KZ = .087            # the closest distance as a share of the island-wide view distance (today .26)
VARIANTS = [0, 1, 2, 3, 4]
PROPOSAL = 2

A_KEEP = ("    /* keep the eye out of buildings for this frame only (the chosen zoom is kept): step back along the view line while inside a solid box */\n"
          "    const keep=camera.position.clone(),inBox=p=>COL.some(b=>p.x>b[0]&&p.y>b[1]&&p.z>b[2]&&p.x<b[3]&&p.y<b[4]&&p.z<b[5]);\n")
A_COL = "    if(COL.length&&inBox(camera.position)){const off=camera.position.clone().sub(controls.target);for(let i=0;i<12&&inBox(camera.position);i++){off.multiplyScalar(1.15);camera.position.copy(controls.target).add(off)}}"
A_PAN = "const panTick=()=>{const t=controls.target;"
A_HOST = "  const host=$('stage');let renderer;"

# 7: the spot under the pointer and the zoom about it (@ON@: page gate)
ZOOM = r"""/* zooming toward the pointer: while the wheel, a pinch or a double click is zooming, the view scales about the spot under the pointer, so that spot stays
     under it (as on a map); the spot is on the ground and kept on the island, and the reach rule below still holds. ＋/− and the keys zoom on the middle */
  const zRay=new THREE.Raycaster(),zPl=new THREE.Plane(new THREE.Vector3(0,1,0),-.35),zT=new Map(),
    zAim=(cx,cy)=>{if(!(@ON@world))return;const r=cvs.getBoundingClientRect(),p=new THREE.Vector3(),L=N/2-.5;zRay.setFromCamera(new THREE.Vector2((cx-r.left)/r.width*2-1,-(cy-r.top)/r.height*2+1),camera);
      zf=zRay.ray.intersectPlane(zPl,p)?{x:THREE.MathUtils.clamp(p.x,-L,L),z:THREE.MathUtils.clamp(p.z,-L,L),t:performance.now()}:null};
  cvs.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')zT.set(e.pointerId,e)});['pointerup','pointercancel'].forEach(k=>cvs.addEventListener(k,e=>zT.delete(e.pointerId)));
  cvs.addEventListener('pointermove',e=>{if(!zT.has(e.pointerId))return;zT.set(e.pointerId,e);if(zT.size===2){const [a,b]=[...zT.values()];zAim((a.clientX+b.clientX)/2,(a.clientY+b.clientY)/2)}});
"""
PAN_HEAD = "const panTick=()=>{const t=controls.target;{const d=camera.position.distanceTo(t);if(zf&&zd&&(zoomTo!==null||performance.now()-zf.t<400)&&Math.abs(d-zd)>1e-6){const k=1-d/zd;slide((zf.x-t.x)*k,(zf.z-t.z)*k)}zd=d}"

# every triangle standing on the town, filed by half-unit square (variants 1 and 2)
TRIS = r"""  /* every triangle standing on the town (not the clouds, nor the additive glows and light beams), in world space and filed by the half-unit square it covers;
     built once per town, the first time it is needed */
  let surf=null;const sVis=o=>{for(;o;o=o.parent)if(o.visible===false)return false;return true},
    tris=()=>{if(!surf||surf.w!==world){const F=[],O=[],G=new Map(),v=new THREE.Vector3(),m4=new THREE.Matrix4(),w=new THREE.Matrix4();world.updateMatrixWorld(true);
        const add=(o,M)=>{const P=o.geometry.attributes.position,I=o.geometry.index,n=I?I.count:P.count;for(let i=0;i+2<n;i+=3){const q=F.length;
          for(let k=0;k<3;k++){v.fromBufferAttribute(P,I?I.getX(i+k):i+k).applyMatrix4(M);F.push(v.x,v.y,v.z)}const id=O.push(o)-1;
          const x0=Math.floor(Math.min(F[q],F[q+3],F[q+6])*2),x1=Math.floor(Math.max(F[q],F[q+3],F[q+6])*2),z0=Math.floor(Math.min(F[q+2],F[q+5],F[q+8])*2),z1=Math.floor(Math.max(F[q+2],F[q+5],F[q+8])*2);
          for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++){const k=x+','+z;let c=G.get(k);if(!c)G.set(k,c=[]);c.push(id)}}};
        world.traverse(o=>{const mt=o.material;if(!o.isMesh||o.isSprite||!o.geometry.attributes.position||(mt&&(mt.blending===THREE.AdditiveBlending||mt.transparent&&mt.opacity<.6)))return;
          if(new THREE.Box3().setFromObject(o).min.y>=2.2)return;if(o.isInstancedMesh)for(let i=0;i<o.count;i++){o.getMatrixAt(i,m4);add(o,w.multiplyMatrices(o.matrixWorld,m4))}else add(o,o.matrixWorld)});
        surf={w:world,F:new Float32Array(F),O,G}}return surf};
"""
# variant 1: is there a surface above the eye (less .1) at its spot
UNDER = r"""  /* is there a surface above the eye (less .1) at its spot? tested at the spot and four points .05 round it, so a thin crown or a roof edge is never missed */
  const under=p=>{const S=tris(),thr=p.y-.1,F=S.F;for(const [dx,dz] of [[0,0],[-.05,-.05],[.05,-.05],[-.05,.05],[.05,.05]]){const x=p.x+dx,z=p.z+dz,c=S.G.get(Math.floor(x*2)+','+Math.floor(z*2));if(!c)continue;
      for(const id of c){const q=id*9;if(F[q+1]<=thr&&F[q+4]<=thr&&F[q+7]<=thr)continue;const d=(F[q+5]-F[q+8])*(F[q]-F[q+6])+(F[q+6]-F[q+3])*(F[q+2]-F[q+8]);if(Math.abs(d)<1e-12)continue;
        const a=((F[q+5]-F[q+8])*(x-F[q+6])+(F[q+6]-F[q+3])*(z-F[q+8]))/d,b=((F[q+8]-F[q+2])*(x-F[q+6])+(F[q]-F[q+6])*(z-F[q+8]))/d,e=1-a-b;
        if(a>=0&&b>=0&&e>=0&&a*F[q+1]+b*F[q+4]+e*F[q+7]>thr&&sVis(S.O[id]))return true}}return false};
"""
# variant 2: the smooth floor
FLOOR = r"""  /* a smooth floor for the eye: the top of everything on each .1 square (the building boxes, roofs, trees, the ground, the mountain), one square wider,
     then let down round every top at a slope of 1 (a square is never more than .1, diagonally .14, below its neighbour), so the floor has no steps;
     read between squares (bilinear), it rises and falls as smoothly as the eye moves. Built once per town, the first time it is needed */
  let flo=null;
  const floorAt=(x,z)=>{if(!flo||flo.w!==world){const S=tris(),F=S.F,R=.1,x0=-N/2-2,M=Math.ceil((N+4)/R)+1,H=new Float32Array(M*M).fill(-1e9),ix=x=>(x-x0)/R,
        put=(i,j,y)=>{if(i>=0&&j>=0&&i<M&&j<M&&y>H[i*M+j])H[i*M+j]=y};
      for(let id=0;id<S.O.length;id++){if(!sVis(S.O[id]))continue;const q=id*9,ax=F[q],az=F[q+2],bx=F[q+3],bz=F[q+5],cx=F[q+6],cz=F[q+8];
        for(let k=0;k<3;k++)put(Math.round(ix(F[q+k*3])),Math.round(ix(F[q+k*3+2])),F[q+k*3+1]);
        const d=(bz-cz)*(ax-cx)+(cx-bx)*(az-cz);if(Math.abs(d)<1e-12)continue;
        const i0=Math.max(0,Math.ceil(ix(Math.min(ax,bx,cx)))),i1=Math.min(M-1,Math.floor(ix(Math.max(ax,bx,cx)))),j0=Math.max(0,Math.ceil(ix(Math.min(az,bz,cz)))),j1=Math.min(M-1,Math.floor(ix(Math.max(az,bz,cz))));
        for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const px=x0+i*R,pz=x0+j*R,a=((bz-cz)*(px-cx)+(cx-bx)*(pz-cz))/d,b=((cz-az)*(px-cx)+(ax-cx)*(pz-cz))/d,e=1-a-b;
          if(a>=-1e-6&&b>=-1e-6&&e>=-1e-6)put(i,j,a*F[q+1]+b*F[q+4]+e*F[q+7])}}
      for(const b of COL)for(let i=Math.max(0,Math.floor(ix(b[0])));i<=Math.min(M-1,Math.ceil(ix(b[3])));i++)for(let j=Math.max(0,Math.floor(ix(b[2])));j<=Math.min(M-1,Math.ceil(ix(b[5])));j++)put(i,j,b[4]);
      const W=new Float32Array(M*M);for(let i=0;i<M;i++)for(let j=0;j<M;j++){let m=-1e9;for(let a=Math.max(0,i-1);a<=Math.min(M-1,i+1);a++)for(let b=Math.max(0,j-1);b<=Math.min(M-1,j+1);b++)m=Math.max(m,H[a*M+b]);W[i*M+j]=m}
      const D=R*1.415;for(let i=0;i<M;i++)for(let j=0;j<M;j++){const c=i*M+j;let m=W[c];if(i){m=Math.max(m,W[c-M]-R);if(j)m=Math.max(m,W[c-M-1]-D);if(j<M-1)m=Math.max(m,W[c-M+1]-D)}if(j)m=Math.max(m,W[c-1]-R);W[c]=m}
      for(let i=M-1;i>=0;i--)for(let j=M-1;j>=0;j--){const c=i*M+j;let m=W[c];if(i<M-1){m=Math.max(m,W[c+M]-R);if(j<M-1)m=Math.max(m,W[c+M+1]-D);if(j)m=Math.max(m,W[c+M-1]-D)}if(j<M-1)m=Math.max(m,W[c+1]-R);W[c]=m}
      flo={w:world,x0,M,R,H:W}}
    const g=flo,M=g.M,fx=(x-g.x0)/g.R,fz=(z-g.x0)/g.R,i=Math.floor(fx),j=Math.floor(fz);if(i<0||j<0||i>=M-1||j>=M-1)return -1e9;const u=fx-i,v=fz-j,H=g.H;
    return (H[i*M+j]*(1-u)+H[(i+1)*M+j]*u)*(1-v)+(H[i*M+j+1]*(1-u)+H[(i+1)*M+j+1]*u)*v};
"""
# variant 1: today's 15% steps, then the lift round the target (@ON@: page gate)
LIFT = r"""
    /* closer than the old closest view, the eye can also sink into a roof, a tree crown or a hillside (the mountain) that has no building box: for this frame only,
       lift it round the target, as a drag upward would, until it is clear of the top surface under it (never while the town is still coming down) */
    if(@ON@!RV&&keep.distanceTo(controls.target)<edgeD&&under(camera.position)){const bad=p=>inBox(p)||under(p);const o=camera.position.clone().sub(controls.target),sp=new THREE.Spherical().setFromVector3(o);
      for(let i=0;i<24&&bad(camera.position);i++){sp.phi=Math.max(.05,sp.phi-.05);camera.position.copy(controls.target).add(o.setFromSpherical(sp))}
      /* (a spot on the mountain itself: straight above it, step back until clear) */for(let i=0;i<20&&bad(camera.position);i++){o.multiplyScalar(1.15);camera.position.copy(controls.target).add(o)}
      camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(sp.phi,THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}"""
# variant 2: keep the eye above the smooth floor (@ON@: page gate)
SMOOTH = r"""
    /* keep the eye out of everything without jumps: for this frame only it never goes below the smooth floor (+.12); it is lifted straight up and
       turned to the target again, so it rises and sinks as smoothly as it moves (never while the town is still coming down) */
    if(@ON@!RV){const lift=floorAt(camera.position.x,camera.position.z)+.12-camera.position.y;
      if(lift>0){camera.position.y+=lift;camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}}"""
# variant 4: what comes very close to the eye dissolves (every built-in material's fragment shader has the clipping chunk; the depth is 1/gl_FragCoord.w)
FADE = r"""  /* nothing keeps the eye out of the buildings, trees and hills: instead whatever comes closer than .55 to the eye dissolves in a fine screen-door pattern
     (all gone at .15), so passing through a wall or a crown never fills the screen with it */
  @IF@THREE.ShaderChunk.clipping_planes_fragment+='\n{float zv=1.0/gl_FragCoord.w,nz=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));if(zv<mix(.15,.55,nz))discard;}\n';
"""


def edits(variant, page=False):
    """(anchor, replacement) pairs, applied in order. page=True: every variant in one file, chosen at load by window.__CAV (0 = the app as it is)."""
    if not page and variant == 0:
        return []
    V = variant
    on = (lambda a, b: "(window.__CAV?" + a + ":" + b + ")") if page else (lambda a, b: a)
    zon = "window.__CAV&&" if page else ""
    g = (lambda n: "window.__CAV===%d&&" % n) if page else (lambda n: "")
    out = [
        # 29: the closest distance; the old one is kept as edgeD (the view settles onto the ground there, and the move reach is full)
        ("let rotLeft=0,zoomTo=null;",
         "let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0;"),
        ("mn=wide*.26*(camera.aspect<1?.8:1);",
         "ed=wide*.26*(camera.aspect<1?.8:1),mn=ed*" + on(str(KZ), ".26") + "/.26;"),
        ("f=Math.min(1,Math.max(0,(D-mn)/(D*1.08-mn)))",
         "f=Math.min(1,Math.max(0,(D-ed)/(D*1.08-ed)))"),
        ("controls.maxDistance=need*1.08;controls.minDistance=mn;",
         "controls.maxDistance=need*1.08;controls.minDistance=mn;edgeD=ed;zf=null;"),
        ("Math.max(need*.26,cur*need/prev)",
         "Math.max(" + on("mn", "need*.26") + ",cur*need/prev)"),
        ("f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance)))",
         "f=Math.min(1,Math.max(0,(d-edgeD)/(controls.maxDistance-edgeD)))"),
        ("(fitD-d)/(fitD-controls.minDistance)",
         "(fitD-d)/(fitD-edgeD)"),
        # 6: no more 'double tap at the closest zoom = all the way out (and back to the middle)'; a double click/tap zooms in toward its spot
        ("cvs.addEventListener('dblclick',()=>{const d=camera.position.distanceTo(controls.target);zoomTo=d<=controls.minDistance*1.3?controls.maxDistance:Math.max(controls.minDistance,d/2)});",
         ("cvs.addEventListener('dblclick',e=>{if(!window.__CAV){const d=camera.position.distanceTo(controls.target);zoomTo=d<=controls.minDistance*1.3?controls.maxDistance:Math.max(controls.minDistance,d/2);return}zAim(e.clientX,e.clientY);dolly(.5)});"
          if page else
          "cvs.addEventListener('dblclick',e=>{zAim(e.clientX,e.clientY);dolly(.5)});")),
        # 7: ＋/−, the keys and 「まん中に戻る」 zoom on the middle (forget the pointer's spot)
        ("$('zIn').addEventListener('click',()=>dolly(1/1.6));$('zOut').addEventListener('click',()=>dolly(1.6));",
         "$('zIn').addEventListener('click',()=>{zf=null;dolly(1/1.6)});$('zOut').addEventListener('click',()=>{zf=null;dolly(1.6)});"),
        ("cvs.addEventListener('keydown',e=>{const k=e.key;",
         "cvs.addEventListener('keydown',e=>{const k=e.key;zf=null;"),
        ("$('home').addEventListener('click',()=>{const t=controls.target;",
         "$('home').addEventListener('click',()=>{zf=null;const t=controls.target;"),
        # 7: the wheel (mouse wheel and trackpad pinch) and Safari's pinch aim at the pointer
        ("host.addEventListener('wheel',e=>{const n=performance.now();if(!wg||n-wg.t>300)wg={t:n,k:0,pad:false};wg.t=n;if(e.ctrlKey||e.metaKey)return;",
         "host.addEventListener('wheel',e=>{const n=performance.now();if(!wg||n-wg.t>300)wg={t:n,k:0,pad:false};wg.t=n;zAim(e.clientX,e.clientY);if(e.ctrlKey||e.metaKey)return;"),
        ("host.addEventListener('gesturechange',e=>{if(touch)return;e.preventDefault();",
         "host.addEventListener('gesturechange',e=>{if(touch)return;e.preventDefault();zAim(e.clientX,e.clientY);"),
    ]
    # 7 (+ the helpers the keep-out needs): before panTick
    helpers = ZOOM.replace("@ON@", zon)
    if page or V in (1, 2):
        helpers += TRIS
    if page or V == 1:
        helpers += UNDER
    if page or V == 2:
        helpers += FLOOR
    out.append((A_PAN, helpers + "  " + PAN_HEAD))
    # the keep-out (the jerks): today's 15% steps are the cause
    if page:
        keepout = (A_KEEP + A_COL.replace("if(COL.length&&", "if((window.__CAV|0)<2&&COL.length&&")
                   + LIFT.replace("@ON@", g(1)) + SMOOTH.replace("@ON@", g(2)))
    elif V == 1:
        keepout = A_KEEP + A_COL + LIFT.replace("@ON@", "")
    elif V == 2:
        keepout = "    const keep=camera.position.clone();" + SMOOTH.replace("@ON@", "")
    elif V == 3:
        keepout = "    /* (the eye is not kept out of anything) */\n    const keep=camera.position.clone();"
    else:
        keepout = "    /* (the eye is not kept out of anything; what comes very close to it dissolves: see the clipping chunk after the imports) */\n    const keep=camera.position.clone();"
    out.append((A_KEEP + A_COL, keepout))
    if page or V == 4:
        out.append((A_HOST, FADE.replace("@IF@", "if(window.__CAV===4)" if page else "") + A_HOST))
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=PROPOSAL)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS[1:]:
            apply(src, edits(v))
        apply(src, edits(None, page=True))
        print('check ok: every anchor of variants %s found exactly once (%s); nothing written' % (VARIANTS[1:], a.src))
        return
    out = apply(src, edits(a.variant))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print('wrote', a.out or a.src, 'variant', a.variant)


if __name__ == '__main__':
    main()
