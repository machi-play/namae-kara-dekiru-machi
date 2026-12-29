#!/usr/bin/env python3
"""[conifersnow] 雪の木（冬）: a tap on a conifer (pineA / pineB, a town plot's 針葉樹) in winter. The clump of snow used to appear .2 below the
tree's top and .1 from its trunk (inside the middle tier, under its snow collar) and drop straight down through the wider lowest tier; on a plot
with two trees it was also placed at the plot's planned spot, not where the (moved, smaller) conifer is drawn.

Now the tap finds the conifer where it is drawn (tree() records each winter conifer: model, foot, size, turn), and the clump starts on the surface
where the snow lies, on the ridge of the tree that faces the eye, slides down it and off its outer edge, and falls outside the cone: a small 2-D
simulation in the vertical plane through the trunk (gravity, the tiers and snow collars as solid slopes, friction, a soft bounce) gives its path,
so it can never go into the tree. The puff bursts where it lands (the ground under it, found by a ray; a lower or higher lot next door is met).
Broadleaf trees keep their reaction as it was.

  案1 枝先からすべり落ちる: the snow on the lowest tier's tips slides off and drops clear (参考: 杉やモミの下枝の先から雪がすべり落ちる)
  案2 下の段に当たってもう一度はねる: the snow collar on the middle of the tree slides off, hits the lowest tier, bounces and tumbles off its tips
      (参考: 杉の上の枝から落ちた雪が下の枝に当たって落ちる)

usage: fix_conifersnow.py --variant {1,2} [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
"""
import argparse, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
FORBID = MAIN.parent

# where the clump starts: S lists the tiers (lowest first), then the two snow collars (CONCAP order: the top one, then the lower, wider one)
START = {1: "/* 案1: on the lowest tier, at its tips */st=S[0]",
         2: "/* 案2: on the lower, wider snow collar (it falls onto the lowest tier) */st=S[T.length+1]"}

def edits(v):
    return [
        # the snow collars on a winter conifer: one table for the tree and for the tap
        ("const WT={yc:0};",
         "const WT={yc:0};/* a winter conifer's snow collars, in its size s: [radius, height, foot above the ground], the top one first (tree() and rxSnow) */const CONCAP=[[.11,.13,.54],[.17,.06,.36]];"),
        # every build's conifers are kept on its world
        ("yield;world=new THREE.Group();scene.add(world);",
         "yield;world=new THREE.Group();world.userData.con=[];scene.add(world);"),
        ("if(con){const k=sd%2?'pineA':'pineB';if(inst(k,x,y,z,sd*1.7,fitS(k,0,.66*s))){if(winter){const r0=RVT;RVT=RVSN;cone(.11*s,.13*s,7,x,y+.54*s,z,'#f6f9fc',{},sd);cone(.17*s,.06*s,7,x,y+.36*s,z,'#f6f9fc',{},sd);RVT=r0}return}}",
         "if(con){const k=sd%2?'pineA':'pineB',f=fitS(k,0,.66*s);if(inst(k,x,y,z,sd*1.7,f)){if(winter){const r0=RVT;RVT=RVSN;CONCAP.forEach(([r,h,b])=>cone(r*s,h*s,7,x,y+b*s,z,'#f6f9fc',{},sd));RVT=r0;/* where it is drawn, for a tap's clump of snow (rxSnow) */world.userData.con.push({k,x,y,z,s,f,ry:sd*1.7})}return}}"),
        # the tap finds a conifer where it is drawn
        ("return best&&lp.y>best.g+.05?best:null}",
         "/* [conifersnow] a winter conifer is found where it is drawn (a plot's pair stands apart from its plan and is drawn smaller): the tap carries its record (cn) and the island's half width (e) */\n"
         "      if(best)world.userData.con.forEach(c=>{const d=Math.hypot(c.x-lp.x,c.z-lp.z);if(d<=bd){bd=d;best={x:c.x,z:c.z,g:c.y,y:c.y+.66*c.s,cn:c,e:N/2}}});\n"
         "      return best&&lp.y>best.g+.05?best:null}"),
        # the conifer's path
        ("    const RXSN=new THREE.IcosahedronGeometry(1,0);",
         "    const RXSN=new THREE.IcosahedronGeometry(1,0);\n"
         "    /* [conifersnow] a conifer model's tiers, from its own parts, lowest first: the rim (the widest ring: R at y0), the tip (y1), the axis (ax,az) and the ridges' directions (A: the rim's corners), in the model's units */\n"
         "    const RXCT={},rxConT=k=>RXCT[k]||(RXCT[k]=MODELS[k].parts.map(p=>{const a=p.g.attributes.position;let R=0,y1=-1e9;for(let i=0;i<a.count;i++){R=Math.max(R,Math.hypot(a.getX(i),a.getZ(i)));y1=Math.max(y1,a.getY(i))}if(R<.1)return null/* the trunk */;\n"
         "      let ax=0,az=0,n=0,y0=1e9;const rim=[];for(let i=0;i<a.count;i++)if(Math.hypot(a.getX(i),a.getZ(i))>R*.9){rim.push(i);ax+=a.getX(i);az+=a.getZ(i);n++;y0=Math.min(y0,a.getY(i))}ax/=n;az/=n;\n"
         "      return {R:Math.max(...rim.map(i=>Math.hypot(a.getX(i)-ax,a.getZ(i)-az))),y0,y1,ax,az,A:[...new Set(rim.map(i=>Math.atan2(a.getX(i)-ax,a.getZ(i)-az).toFixed(4)))].map(Number)}}).filter(Boolean).sort((u,v)=>u.y0-v.y0));\n"
         "    /* [conifersnow] a conifer's clump of snow (as real snow slides off a cedar's or a fir's branch tips): it starts on the surface where the snow lies, on the ridge that faces the eye\n"
         "       (one whose drop stays on the island and off the other conifers), slides down it and off its outer edge and falls outside the cone. Its path is worked out at once in the vertical plane through the trunk:\n"
         "       gravity, every tier and snow collar a solid slope with a flat underside (the clump a ball of radius .07 that never comes nearer to one), friction, a soft bounce; it ends on\n"
         "       the ground under it (a ray: a lower or higher lot next door is met). Gives {P: [x,y,z,roll] every 1/120 s, gy: the ground, ax: the roll's axis} in the world's frame */\n"
         "    function rxConPath(tr,cm){const c=tr.cn,T=rxConT(c.k),f=c.f,cs=Math.cos(c.ry),sn=Math.sin(c.ry),X=c.x+(T[0].ax*cs+T[0].az*sn)*f,Z=c.z+(-T[0].ax*sn+T[0].az*cs)*f,\n"
         "        S=T.map(t=>[t.R*f,c.y+t.y0*f,c.y+t.y1*f]).concat(CONCAP.map(([r,h,b])=>[r*c.s,c.y+b*c.s,c.y+(b+h)*c.s])),"
         + START[v] + ",rc=.07,G=3.2,dt=1/120,mu=.25,eb=.3,\n"
         "        th=Math.atan2(cm.x-X,cm.z-Z),W=T[0].A.map(a=>a+c.ry).sort((p,q)=>Math.abs(Math.atan2(Math.sin(p-th),Math.cos(p-th)))-Math.abs(Math.atan2(Math.sin(q-th),Math.cos(q-th)))),\n"
         "        /* where it comes down: on the island and clear of the other conifers' lowest tiers */\n"
         "        w=W.find(w=>{const px=X+Math.sin(w)*(S[0][0]+.1),pz=Z+Math.cos(w)*(S[0][0]+.1);return Math.max(Math.abs(px),Math.abs(pz))<tr.e-.08&&world.userData.con.every(o=>o===c||Math.hypot(o.x-px,o.z-pz)>rxConT(o.k)[0].R*o.f+.1)})??W[0],dx=Math.sin(w),dz=Math.cos(w),\n"
         "        SG=S.flatMap(([R,y0,y1])=>[[R,y0,0,y1],[0,y0,R,y0]]),sl=Math.hypot(st[0],st[2]-st[1]);\n"
         "      /* from a point on its slope, 4/5 of the way out, lifted off it by rc */let u=st[0]*.8+(st[2]-st[1])/sl*rc,y=st[1]+(st[2]-st[1])*.2+st[0]/sl*rc,vu=0,vy=0,rl=0,om=0,lc=0;const P=[];\n"
         "      const push=()=>{let on=false;for(const [a,b,c2,d] of SG){const ex=c2-a,ey=d-b,t=Math.max(0,Math.min(1,((u-a)*ex+(y-b)*ey)/(ex*ex+ey*ey))),qx=u-a-ex*t,qy=y-b-ey*t,L=Math.hypot(qx,qy);if(L>=rc||L<1e-9)continue;\n"
         "          const nx=qx/L,ny=qy/L,vn=vu*nx+vy*ny;u+=nx*(rc-L);y+=ny*(rc-L);on=true;if(vn>=0)continue;const j=-vn,tx=-ny,ty=nx;let vt=vu*tx+vy*ty;vt=Math.sign(vt)*Math.max(0,Math.abs(vt)-mu*j);\n"
         "          const vb=j>.25?eb*j:0;vu=nx*vb+tx*vt;vy=ny*vb+ty*vt;om=vt/rc}return on};\n"
         "      for(let k=0;k<4;k++)push();\n"
         "      for(let k=0;k<480&&y>c.y-.6;k++){vy-=G*dt;u+=vu*dt;y+=vy*dt;if(push())lc=k;rl+=om*dt;P.push([X+dx*u,y,Z+dz*u,rl])}\n"
         "      /* the ground: a ray down from where it leaves the tree, through where it would come down to the tree's foot */\n"
         "      const lv=P[lc],ld=P.find((p,k)=>k>lc&&p[1]<=c.y+.02)||P[P.length-1];world.updateMatrixWorld(true);\n"
         "      const ray=new THREE.Raycaster(world.localToWorld(new THREE.Vector3(ld[0],lv[1],ld[2])),new THREE.Vector3(0,-1,0).transformDirection(world.matrixWorld));ray.camera=camera;\n"
         "      const vis=o=>{for(;o;o=o.parent)if(!o.visible)return false;return true},h=ray.intersectObject(world,true).find(h=>h.object.isMesh&&!h.object.material.transparent&&vis(h.object)),\n"
         "        gy=Math.min(h?world.worldToLocal(h.point.clone()).y+.02:c.y+.02,lv[1]-rc),k1=P.findIndex((p,k)=>k>lc&&p[1]<=gy);if(k1>=0){P.length=k1+1;P[k1][1]=gy}\n"
         "      return {P,gy,ax:new THREE.Vector3(dz,0,-dx)}}"),
        # rxSnow: a conifer's clump follows that path
        ("cm=rxWL(camera.position),cx=cm.x-tr.x,cz=cm.z-tr.z,cl=Math.hypot(cx,cz)||1;",
         "cm=rxWL(camera.position),cx=cm.x-tr.x,cz=cm.z-tr.z,cl=Math.hypot(cx,cz)||1,cp=tr.cn&&rxConPath(tr,cm);"),
        ("/* it drops from the lower edge of the crown on the eye's side (inside its outline, never beside it), at once */g.position.set(tr.x+cx/cl*.1,tr.y-.2,tr.z+cz/cl*.1);",
         "/* a broadleaf's drops from the lower edge of the crown on the eye's side (inside its outline, never beside it), at once; a conifer's slides off it (rxConPath) */g.position.set(...cp?cp.P[0]:[tr.x+cx/cl*.1,tr.y-.2,tr.z+cz/cl*.1]);"),
        ("const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),y0=g.position.y,gy=tr.g+.02;",
         "const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),y0=g.position.y,gy=cp?cp.gy:tr.g+.02;"),
        ("f(dt,n2){const a=(n2-this.t0)/1000,fall=a;let y=y0-.35*fall-.5*3.2*fall*fall;if(y<=gy){y=gy;if(!this.hit)this.hit=a}g.position.y=y;",
         "f(dt,n2){const a=(n2-this.t0)/1000;if(cp){const i=Math.min(cp.P.length-1,Math.floor(a*120)),p=cp.P[i];if(!this.hit){g.position.set(p[0],p[1],p[2]);g.quaternion.setFromAxisAngle(cp.ax,p[3]);if(i===cp.P.length-1)this.hit=a}}\n"
         "          else{let y=y0-.35*a-.5*3.2*a*a;if(y<=gy){y=gy;if(!this.hit)this.hit=a}g.position.y=y}"),
    ]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(START), required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = pathlib.Path(a.src).resolve()
    t = src.read_text(encoding='utf8')
    bad = [(o[:70], t.count(o)) for o, _ in edits(a.variant) if t.count(o) != 1]
    if bad:
        sys.exit('anchors not found exactly once: %r' % bad)
    if a.check:
        print('ok: all %d anchors found once in %s' % (len(edits(a.variant)), src))
        return
    for o, n in edits(a.variant):
        t = t.replace(o, n, 1)
    out = pathlib.Path(a.out or src).resolve()
    if out == FORBID or FORBID in out.parents:
        sys.exit('refusing to write under %s' % FORBID)
    out.write_text(t, encoding='utf8')
    print('wrote', out, 'variant', a.variant)

if __name__ == '__main__':
    main()
