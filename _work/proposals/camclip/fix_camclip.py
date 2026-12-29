#!/usr/bin/env python3
"""[camclip] keep the camera out of the mountain (and hills): the line of sight from the point the view looks at to the eye is tested against the
ground alone (the island's cells at their levels and the mountain's slopes, as a smooth height field); where it would pass through the ground,
  --variant 1  the eye slides up over it at the same distance (an orbit camera riding over a hill),
  --variant 2  the eye comes in along the line of sight to just short of the ground in the way (a game's third-person camera at a wall).
Both are for the drawn frame only (as the app's eye lift), and the landmark tour never picks a stop whose landmark is hidden by the ground.

usage: fix_camclip.py --variant 1|2 --src IN.html -o OUT.html
       fix_camclip.py --check --src IN.html          (only verifies that every anchor occurs exactly once)
Every anchor must occur exactly once in the source."""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

# ---- the ground's own height, kept on the town's group while it is built ----
A_GY = "const topY=c=>isW(c)?WY:c.e*STEP,WX=i=>i-N/2,lamp=[];let curRef=null;"
B_GY = (A_GY +
        "/* [camclip] the ground's height at a point (its cell's level; -1e9 off the island), read by the camera */"
        "world.userData.gy=(x,z)=>{const c=C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];return c?topY(c):-1e9};")

A_MT = "surfY=surfOn(gH),surfB=surfOn(gB)/* the ground without the added flights' cuts */;"
B_MT = (A_MT +
        "/* [camclip] over the mountain's cells the ground is its slope */"
        "{const g0=world.userData.gy;world.userData.gy=(x,z)=>{const c=C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];return c&&MSET.has(c)?surfY(x,z):g0(x,z)}}")

# ---- the floor's smoothing and reading become shared, for the ground field below ----
A_FLO_HEAD = """  /* a smooth floor for the eye: the top of everything on each .1 square (the building boxes, roofs, trees, the ground, the mountain), one square wider,
     then let down round every top at a slope of 1 (a square is never more than .1, diagonally .14, below its neighbour), so the floor has no steps;
     read between squares (bilinear), it rises and falls as smoothly as the eye moves. Built once per town, the first time it is needed */
  let flo=null;
"""
B_FLO_HEAD = """  /* a height field H on .1 squares (M × M) made smooth: one square wider, then let down round every top at a slope of 1 (a square is never more than .1,
     diagonally .14, below its neighbour), so it has no steps; read between squares (bilinear, -1e9 off it), it rises and falls as smoothly as the eye moves */
  const smoothHF=(H,M,R)=>{const W=new Float32Array(M*M);for(let i=0;i<M;i++)for(let j=0;j<M;j++){let m=-1e9;for(let a=Math.max(0,i-1);a<=Math.min(M-1,i+1);a++)for(let b=Math.max(0,j-1);b<=Math.min(M-1,j+1);b++)m=Math.max(m,H[a*M+b]);W[i*M+j]=m}
      const D=R*1.415;for(let i=0;i<M;i++)for(let j=0;j<M;j++){const c=i*M+j;let m=W[c];if(i){m=Math.max(m,W[c-M]-R);if(j)m=Math.max(m,W[c-M-1]-D);if(j<M-1)m=Math.max(m,W[c-M+1]-D)}if(j)m=Math.max(m,W[c-1]-R);W[c]=m}
      for(let i=M-1;i>=0;i--)for(let j=M-1;j>=0;j--){const c=i*M+j;let m=W[c];if(i<M-1){m=Math.max(m,W[c+M]-R);if(j<M-1)m=Math.max(m,W[c+M+1]-D);if(j)m=Math.max(m,W[c+M-1]-D)}if(j<M-1)m=Math.max(m,W[c+1]-R);W[c]=m}
      return W},
    readHF=(g,x,z)=>{const M=g.M,fx=(x-g.x0)/g.R,fz=(z-g.x0)/g.R,i=Math.floor(fx),j=Math.floor(fz);if(i<0||j<0||i>=M-1||j>=M-1)return -1e9;const u=fx-i,v=fz-j,H=g.H;
      return (H[i*M+j]*(1-u)+H[(i+1)*M+j]*u)*(1-v)+(H[i*M+j+1]*(1-u)+H[(i+1)*M+j+1]*u)*v};
  /* a smooth floor for the eye: the top of everything on each .1 square (the building boxes, roofs, trees, the ground, the mountain), made smooth as above.
     Built once per town, the first time it is needed */
  let flo=null;
"""

A_FLO_TAIL = """      const W=new Float32Array(M*M);for(let i=0;i<M;i++)for(let j=0;j<M;j++){let m=-1e9;for(let a=Math.max(0,i-1);a<=Math.min(M-1,i+1);a++)for(let b=Math.max(0,j-1);b<=Math.min(M-1,j+1);b++)m=Math.max(m,H[a*M+b]);W[i*M+j]=m}
      const D=R*1.415;for(let i=0;i<M;i++)for(let j=0;j<M;j++){const c=i*M+j;let m=W[c];if(i){m=Math.max(m,W[c-M]-R);if(j)m=Math.max(m,W[c-M-1]-D);if(j<M-1)m=Math.max(m,W[c-M+1]-D)}if(j)m=Math.max(m,W[c-1]-R);W[c]=m}
      for(let i=M-1;i>=0;i--)for(let j=M-1;j>=0;j--){const c=i*M+j;let m=W[c];if(i<M-1){m=Math.max(m,W[c+M]-R);if(j<M-1)m=Math.max(m,W[c+M+1]-D);if(j)m=Math.max(m,W[c+M-1]-D)}if(j<M-1)m=Math.max(m,W[c+1]-R);W[c]=m}
      flo={w:world,x0,M,R,H:W}}
    const g=flo,M=g.M,fx=(x-g.x0)/g.R,fz=(z-g.x0)/g.R,i=Math.floor(fx),j=Math.floor(fz);if(i<0||j<0||i>=M-1||j>=M-1)return -1e9;const u=fx-i,v=fz-j,H=g.H;
    return (H[i*M+j]*(1-u)+H[(i+1)*M+j]*u)*(1-v)+(H[i*M+j+1]*(1-u)+H[(i+1)*M+j+1]*u)*v};
"""
B_FLO_TAIL_HEAD = """      flo={w:world,x0,M,R,H:smoothHF(H,M,R)}}
    return readHF(flo,x,z)};
  /* [camclip] the ground alone, made smooth as the floor: the island's cells at their levels and the mountain's slopes (no buildings, trees or landmarks).
     Built once per town, the first time it is needed */
  let gfld=null;
  const groundAt=(x,z)=>{if(!gfld||gfld.w!==world){const R=.1,x0=-N/2-2,M=Math.ceil((N+4)/R)+1,H=new Float32Array(M*M),gy=world.userData.gy;
      for(let i=0;i<M;i++)for(let j=0;j<M;j++)H[i*M+j]=gy(x0+i*R,x0+j*R);gfld={w:world,x0,M,R,H:smoothHF(H,M,R)}}return readHF(gfld,x,z)},
"""

# the line of sight and the per-frame correction, one per variant
SIGHT_1 = """    /* the line of sight from the point t to the eye t+o: it starts at t, or above the ground where t is under it (the low point the app looks at from afar),
       and keeps a room m above the ground that grows with the distance (as the near plane does). Read at 65 points spread over it, so it changes as smoothly
       as the view turns. y0: its start; k: the least slope that clears all the ground under it; hit: the eye does not see t over the ground */
    losAt=(t,o)=>{const R=Math.hypot(o.x,o.z),m=.1+o.length()*.03,y0=Math.max(t.y,groundAt(t.x,t.z)+m);let k=-Infinity;
      if(R>=.4)for(let i=0;i<=64;i++){const s=.3+(R-.3)*i/64,g=groundAt(t.x+o.x/R*s,t.z+o.z/R*s);if(g>-1e8)k=Math.max(k,(g+m-y0)/s)}
      return {y0,k,hit:o.y-(y0-t.y)<k*R}};
  /* [camclip 案1] where the line of sight would pass through a mountain or a hill, the eye slides up over it at the same distance and turn (as an orbit
     camera rides up over a hill; Google Earth lifts the view near a mountain), just as far as clears it: for this frame only, as the lift below. True when it moved */
  const clearSight=()=>{const t=controls.target,o=camera.position.clone().sub(t),{y0,k,hit}=losAt(t,o);if(!hit)return false;
    const d=o.length(),a=y0-t.y,ph=THREE.MathUtils.clamp(Math.acos(Math.min(1,a/(d*Math.hypot(1,k))))-Math.atan(k),.05,Math.acos(o.y/d)),th=Math.atan2(o.x,o.z);
    camera.position.set(t.x+d*Math.sin(ph)*Math.sin(th),t.y+d*Math.cos(ph),t.z+d*Math.sin(ph)*Math.cos(th));return true};
"""
SIGHT_2 = """    /* the line of sight from the point t to the eye t+o: it starts at t, or above the ground where t is under it (the low point the app looks at from afar),
       and keeps a room m above the ground that grows with the distance (as the near plane does). Read at 65 points along it. y0: its start;
       f: the share of it that is clear, up to a little short of the first ground in the way (1: clear all the way); hit: the eye does not see t over the ground */
    losAt=(t,o)=>{const R=Math.hypot(o.x,o.z),m=.1+o.length()*.03,y0=Math.max(t.y,groundAt(t.x,t.z)+m),y1=t.y+o.y;
      if(R>=.4)for(let i=0;i<=64;i++){const s=.3+(R-.3)*i/64,g=groundAt(t.x+o.x/R*s,t.z+o.z/R*s);if(g+m>y0+(y1-y0)*s/R)return {y0,f:Math.max(0,s-.2)/R,hit:true}}
      return {y0,f:1,hit:false}};
  /* [camclip 案2] where the line of sight would pass through a mountain or a hill, the eye comes in along it to just short of the ground in the way (as a
     game's third-person camera comes forward when a wall is behind it), never nearer than half the closest zoom; it eases in quickly and back out slowly,
     so it never jumps (a new town starts clear). For this frame only, as the lift below. True when it moved */
  let pull=1,pullT=0,pullW=null;
  const clearSight=()=>{const t=controls.target,o=camera.position.clone().sub(t),now=performance.now(),dt=pullT?Math.min(.1,(now-pullT)/1000):0;pullT=now;
    if(pullW!==world){pullW=world;pull=1}
    const {y0,f}=losAt(t,o),E=o.setY(o.y+t.y-y0),L=E.length(),g=Math.max(f,Math.min(1,controls.minDistance*.5/(L||1)));
    pull+=(g-pull)*(1-Math.exp(-dt*(g<pull?14:3)));if(pull>.9999)return false;
    camera.position.set(t.x,y0,t.z).addScaledVector(E,pull);return true};
"""

A_DRAW = """    const keep=camera.position.clone();
    /* keep the eye out of everything without jumps: for this frame only it never goes below the smooth floor (+.12); it is lifted straight up and
       turned to the target again, so it rises and sinks as smoothly as it moves (never while the town is still coming down) */
    if(!RV){const lift=floorAt(camera.position.x,camera.position.z)+.12-camera.position.y;
      if(lift>0){camera.position.y+=lift;camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}}
"""
B_DRAW = """    const keep=camera.position.clone();
    /* keep the eye out of everything without jumps: for this frame only it sees the target over the ground ([camclip]) and never goes below the smooth
       floor (+.12); moved, it is turned to the target again, so it rises and sinks as smoothly as it moves (never while the town is still coming down) */
    if(!RV){const moved=clearSight(),lift=floorAt(camera.position.x,camera.position.z)+.12-camera.position.y;if(lift>0)camera.position.y+=lift;
      if(moved||lift>0){camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}}
"""

# the landmark tour: a stop whose landmark the ground hides (seen from behind the mountain) is not taken
A_TOUR = "cam.position.y<floorAt(cam.position.x,cam.position.z)+.2)return;"
B_TOUR = "cam.position.y<floorAt(cam.position.x,cam.position.z)+.2||losAt(mc,cam.position.clone().sub(mc)).hit)return;"


def edits(variant):
    sight = SIGHT_1 if variant == 1 else SIGHT_2
    return [(A_GY, B_GY), (A_MT, B_MT), (A_FLO_HEAD, B_FLO_HEAD), (A_FLO_TAIL, B_FLO_TAIL_HEAD + sight), (A_DRAW, B_DRAW), (A_TOUR, B_TOUR)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    bad = [(old[:60], h.count(old)) for old, _ in edits(1) if h.count(old) != 1]
    if bad:
        sys.exit('anchors not found exactly once: ' + '; '.join(f'{s!r} x{n}' for s, n in bad))
    if a.check:
        print('check ok: all', len(edits(1)), 'anchors occur exactly once')
        return
    if not a.variant:
        sys.exit('--variant 1|2 is required')
    if not a.o:
        sys.exit('-o OUT is required')
    if os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write the main app')
    for old, new in edits(a.variant):
        h = h.replace(old, new)
    open(a.o, 'w', encoding='utf-8').write(h)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
