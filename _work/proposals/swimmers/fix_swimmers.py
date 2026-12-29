#!/usr/bin/env python3
"""[swimmers] 海水浴: people on the summer beach, as the beach card says (「夏には、海水浴の人でにぎわいます。」).

On a summer morning or day: people on beach towels under and beside the parasols (lying, or sitting facing the sea), children at a
sand pile and at the water's edge, and swimmers a short way out in the shallows, some in striped swim rings, rising, falling and
tipping as each breaker passes them and drifting slowly, a few swimming along the shore and back; only their heads and shoulders show above the water. On a summer evening a few stay at the water's edge.
Nobody at night, and nobody in another season. 案2 adds more people, two tossing a beach ball and one on a float (うきマット).
Own random stream (T.seed ^ 0x5e1a5c): nothing else in the town moves. A tap on one opens their own card (海水浴の人); the beach
card gains a line on the swim rings, shown only where there are any.

usage: fix_swimmers.py --variant {1,2} [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
FORBID = MAIN.parent
VARIANTS = (1, 2)

# counts per variant: towels and swimmers (share of the shore's edges, min, max), children at the water's edge, people left at the water's edge on an evening
PARAM = {1: '{tw:[.3,2,5],sw:[.3,2,5],sm:1,edge:1,eve:2}',
         2: '{tw:[.55,3,8],sw:[.5,3,8],sm:2,edge:2,eve:3}'}

# how the ones swimming along the shore swim (their body, legs and the far side of their arms under the surface are seen through the water's tint).
# The figure (f.g, feet at its origin, facing +z) lies in a holder (h: where it is and which way it goes, along the shore and back, turning at each end) and is
# tipped forward by p (pitch about its feet) and rolled by r about its own length; its shoulders are kept at the height sh. sp: a white splash (fades and spreads),
# fm: the foam its kick leaves behind. st: the stroke's angle.
STROKE = {
    # クロール (front crawl): flat at the surface, face in the water, arms over the water in turn in big arcs, rolling with them and turning the face up to breathe every
    # third stroke on one side; a flutter kick; a splash where each hand goes in and foam at the feet
    'crawl': r'''{const H=new THREE.Group();H.userData.person=1;H.userData.swim=1;g.userData={};H.add(g);world.add(H);g.rotation.order='XYZ';
            /* the turn (「ターンの仕方がおかしい」: it used to stop and spin about its feet): it swims a long thin loop at one even pace, out along the shore, round a small half circle
               (RT) and back beside its own track, always heading the way it goes; the holder is at the middle of its body, so it turns about its waist */
            const LS=.5,RT=.045,PER=2*LS+2*Math.PI*RT,sp=splash(H),fm=foam(H);AN.push(t=>{const d=(t*.00005+ph*.3)%PER,k=d<LS?0:d<LS+Math.PI*RT?1:d<2*LS+Math.PI*RT?2:3,
                th=k===0?0:k===1?(d-LS)/RT:k===2?Math.PI:Math.PI+(d-2*LS-Math.PI*RT)/RT,a=k===0?d-LS/2:k===2?LS/2-(d-LS-Math.PI*RT):(k===1?LS/2:-LS/2)+RT*Math.sin(th),b=k===0?-RT:k===2?RT:-RT*Math.cos(th),st=t*.0048+ph,n=Math.floor(st/6.2832),br=n%3===0?.75:0,
                r=Math.sin(st)*(.35+br);H.position.set(x+e.tx*a+e.tz*b,WL,z+e.tz*a-e.tx*b);H.rotation.y=Math.atan2(e.tx*Math.cos(th)+e.tz*Math.sin(th),e.tz*Math.cos(th)-e.tx*Math.sin(th));
                g.rotation.set(Math.PI/2,r,0);g.position.set(0,-.024*s,-.05*s);
                f.arms.forEach((a,i)=>{a.rotation.x=st+i*Math.PI;a.rotation.z=0});f.legs.forEach((l,i)=>{l.rotation.x=.4*Math.sin(st*3+i*Math.PI)});
                /* a hand goes in ahead of the head as its arm comes down past the front (st+i*PI near PI) */
                let o=0,sd=0;[0,1].forEach(i=>{const u=((st+i*Math.PI)%6.2832+6.2832)%6.2832,k=u>2.9&&u<4.2?(u-2.9)/1.3:-1;if(k>=0&&1-k>o){o=1-k;sd=i?1:-1}});
                sp.position.set(sd*.03*s,.003,.14*s);sp.scale.setScalar(.5+(1-o)*.7);sp.material.opacity=.7*o;
                fm.position.set(0,.002,-.06*s);fm.scale.set(1,1,1+.3*Math.sin(st*3));fm.material.opacity=.3+.12*Math.sin(st*6)})}''',
    # 平泳ぎ (breaststroke): the arms sweep out and round under the water while the head and shoulders rise to breathe, then the arms shoot forward, the legs kick
    # out and together (frog kick) and the head dips into the water for the glide; a splash at the head as it dips and a little foam behind
    'breast': r'''{const H=new THREE.Group(),ya=Math.atan2(e.tx,e.tz);H.userData.person=1;H.userData.swim=1;g.userData={};H.add(g);world.add(H);g.rotation.order='XYZ';
            const sp=splash(H),fm=foam(H);AN.push(t=>{const c=t*.00026+ph,v=.25*Math.sin(c),u=((t*.001/1.5+ph)%1+1)%1,
                pull=u<.4?SS(u,0,.4):1-SS(u,.4,.62),kick=u>.45&&u<.8?Math.sin((u-.45)/.35*Math.PI):0,p=1.45-.5*pull;
                H.position.set(x+e.tx*v,WL,z+e.tz*v);H.rotation.y=ya+Math.PI*SS(-Math.cos(c),-.25,.25);
                g.rotation.set(p,0,0);g.position.set(0,-.01*s+.025*s*pull-.122*s*Math.cos(p),0);
                f.arms.forEach((a,i)=>{const e=i?1:-1;a.rotation.x=Math.PI-.9*pull;a.rotation.z=e*1.1*pull*(1-.5*SS(u,.4,.62))});
                f.legs.forEach((l,i)=>{const e=i?1:-1;l.rotation.x=.5*kick;l.rotation.z=e*.7*kick});
                /* the splash as the head goes down again, at the head */
                const d=u>.5&&u<.85?Math.sin((u-.5)/.35*Math.PI):0;sp.position.set(0,.003,.2*s);sp.scale.setScalar(.7+.6*d);sp.material.opacity=.6*d;
                fm.position.set(0,.002,-.01*s);fm.scale.set(1+.6*kick,1,1);fm.material.opacity=.2+.25*kick})}''',
}

# 案2 only: the beach ball and the float (placed first: they need the most room)
EXTRA2 = r'''
        /* two tossing a beach ball over the sand, .48 apart along the shore, well clear of the parasols (the ball flies .15 over their hands); the ball is carried in the first one's own frame */
        for(let k=0;k<40;k++){const [e,u,D]=at(.75,1.05),[x,z]=pt(e,u,D),ax=[e.tx*.24,e.tz*.24],A=[x-ax[0],z-ax[1]],B=[x+ax[0],z+ax[1]];
          if(![A,B,[x,z]].every(([a,b])=>onSand(a,b,.06,.62,1.6,.36))||!free(x,z,.32))continue;take(x,z,.32);
          const ps=[A,B].map(([a,b],i)=>{const s=i&&q()<.5?.6:.78+q()*.06,f=fig(s,pk(SUIT),'stand');f.g.position.set(a,topY(cellAt(a,b)),b);f.y0=f.g.position.y;f.g.rotation.y=Math.atan2(i?A[0]-B[0]:B[0]-A[0],i?A[1]-B[1]:B[1]-A[1]);world.add(f.g);return f}),
            bl=new THREE.Mesh(BGU.mergeGeometries(['#e03131','#ffffff','#fab005','#2f9e44'].map((c,i)=>cg(new THREE.SphereGeometry(.022,12,8,i*Math.PI/2,Math.PI/2),c))),SMt),Lb=.48,ph=q()*2;
          bl.castShadow=true;ps[0].g.add(bl);
          AN.push(t=>{const v=t*.001/1.3+ph,f=v%1,dir=Math.floor(v)%2,hA=.17*ps[0].s,hB=.17*ps[1].s,y=(dir?hB+(hA-hB)*f:hA+(hB-hA)*f)+.6*f*(1-f);
            bl.position.set(0,y,dir?Lb*(1-f):Lb*f);bl.rotation.set(t*.004,t*.003,0);
            ps.forEach((p,i)=>{const nr=i===dir?1-SS(f,0,.25):SS(f,.75,1);p.arms.forEach(a=>{a.rotation.x=-.3-2.4*nr});p.g.position.y=p.y0+.012*nr})});break}
        /* one lying on a float (うきマット) in the shallows, along the shore; mat and rider rise and fall together, rolling a little */
        for(let k=0;k<40;k++){const [e,u,D]=at(-.53,-.4),[x,z]=pt(e,u,D);if(!roam(e,u,D,.14,0)||!free(x,z,.2))continue;take(x,z,.2);
          const s=.78+q()*.06,f=fig(s,pk(SUIT),'lie'),g=new THREE.Group(),mc=pk(['#ff922b','#ffd43b','#ff6b6b','#38d9a9']),yw=Math.atan2(e.tx,e.tz)+(q()-.5)*.6;
          g.userData.person=1;g.userData.swim=1;g.add(f.g);f.g.position.y=.006;
          mesh([-.09,-.03,.03,.09].map((z0,i)=>cg(new THREE.BoxGeometry(.1,.012,.06),i%2?'#ffffff':mc,0,0,z0)),g);g.position.set(x,WL,z);g.rotation.y=yw;world.add(g);
          AN.push(flo(g,x,z,D,e,WL,.008,.07,yw,q()*6));break}'''

def block(v, stroke='crawl'):
    return r'''    /* [swimmers] 海水浴 (a summer bathing beach, 夏の海水浴場): on a summer morning or day the beach is busy, as its card says: people on beach towels under and beside the parasols,
       lying or sitting to face the sea, children at a sand pile and at the water's edge, and swimmers a short way out in the shallows, some in striped swim rings, rising, falling
       and tipping as each breaker passes them (the breaker's own timing), carried to and fro and drifting slowly, a few swimming along the shore and back; only their heads
       and shoulders show above the water. On a summer evening a few stay at the water's edge;
       nobody at night or in another season. Room is found by rule: on level sand (no landmark, railway, kerb or wall foot near), beyond the swash's reach (.58 from the waterline)
       and clear of the parasols' poles (standing people stay out from under the canopies); in the water .3 to .55 out from a low sandy shore only (never off a quay, a cliff or a
       road's end), .4 inside the island's edge and well clear of any boat. Each figure is one merged mesh (one shared material) with its arms apart; the towels, the pile and the
       bucket are one still mesh. Its own random stream, so nothing else in the town moves. L.swR: how many swim rings there are (the beach card's ring line) */
    yield;L.swR=0;if(T.season==='夏'&&!night){const q=rng(T.seed^0x5e1a5c),K=''' + PARAM[v] + r''',dusk=T.time==='夕方',SKIN='#f1c9a5',
        SUIT=['#e03131','#1971c2','#f08c00','#2b8a3e','#d6336c','#1098ad','#343a40','#f76707'],TOW=['#ff6b6b','#ffd43b','#4dabf7','#69db7c','#ff922b','#f783ac'],RING=[['#ff6b6b','#ffffff'],['#ffd43b','#ff922b'],['#38d9a9','#ffffff'],['#4dabf7','#ffd43b']],
        SMt=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.8,metalness:0}),pk=a=>a[Math.floor(q()*a.length)],
        /* a part: its own colour on every vertex, turned (x, then y) and set in place */
        cg=(g,c,x=0,y=0,z=0,rx=0,ry=0)=>{g=g.index?g.toNonIndexed():g;g.deleteAttribute('uv');g.rotateX(rx);g.rotateY(ry);g.translate(x,y,z);const k=new THREE.Color(c),n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)k.toArray(a,i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));return g},
        mesh=(gs,p)=>{const m=new THREE.Mesh(BGU.mergeGeometries(gs),SMt);m.castShadow=true;p.add(m);return m},
        /* a figure in a swimsuit, as tall as the town's walkers at scale s: 'stand'; 'sit' (on the ground, legs forward along +z); 'lie' (on its back along z, head to -z);
           'swim' (the water reaches its shoulders at .115 s; the body and the legs, each leg on its own hip, are under the surface and are seen through the water's tint). hat: a straw hat; cap: a swim cap's colour; ring: a swim ring's two colours, round the chest at the waterline */
        fig=(s,su,pose,o={})=>{const g=new THREE.Group(),P=[];g.userData.person=1;g.userData.swim=1;let arms=[],legs=[];
          if(pose==='lie'){P.push(cg(new THREE.CapsuleGeometry(.033*s,.045*s,3,8),su,0,.033*s,0,Math.PI/2),cg(new THREE.SphereGeometry(.032*s,10,8),SKIN,0,.032*s,-.0815*s));
            [-1,1].forEach(e=>P.push(cg(new THREE.CylinderGeometry(.012*s,.011*s,.06*s,6),SKIN,e*.014*s,.012*s,.07*s,Math.PI/2),/* the arms lie along the sides, each sunk a little into the side of the body at the shoulder so no gap shows between them */cg(new THREE.CapsuleGeometry(.009*s,.034*s,2,6),SKIN,e*.034*s,.018*s,-.005*s,Math.PI/2)))}
          else{const by=pose==='sit'?.0555*s:.085*s,sw=pose==='swim';P.push(cg(new THREE.CapsuleGeometry(.033*s,.045*s,3,8),su,0,by),cg(new THREE.SphereGeometry(.032*s,10,8),SKIN,0,by+.085*s));
            if(pose==='stand')[-1,1].forEach(e=>P.push(cg(new THREE.CylinderGeometry(.011*s,.012*s,.05*s,6),SKIN,e*.014*s,.025*s)));
            if(sw)legs=[-1,1].map(e=>{const a=new THREE.Group();a.position.set(e*.014*s,.05*s,0);mesh([cg(new THREE.CylinderGeometry(.011*s,.012*s,.055*s,6),SKIN,0,-.0275*s)],a);g.add(a);return a});
            if(pose==='sit')[-1,1].forEach(e=>P.push(cg(new THREE.CylinderGeometry(.012*s,.011*s,.07*s,6),SKIN,e*.014*s,.012*s,.04*s,Math.PI/2)));
            if(o.hat)P.push(cg(new THREE.CylinderGeometry(.046*s,.046*s,.005*s,14),'#e9d6a0',0,by+.103*s),cg(new THREE.CylinderGeometry(.026*s,.03*s,.026*s,12),'#e9d6a0',0,by+.115*s),cg(new THREE.CylinderGeometry(.0305*s,.0305*s,.006*s,12),'#c8553d',0,by+.108*s));
            if(o.cap)P.push(cg(new THREE.SphereGeometry(.034*s,10,5,0,Math.PI*2,0,Math.PI/2),o.cap,0,by+.087*s));
            if(o.ring)for(let k=0;k<8;k++)P.push(cg(new THREE.TorusGeometry(.05*s,.016*s,6,3,Math.PI/4).rotateZ(k*Math.PI/4),o.ring[k%2],0,.115*s,0,Math.PI/2));
            arms=[-1,1].map(e=>{const a=new THREE.Group();a.position.set(e*.036*s,by+.037*s,0);mesh([cg(new THREE.CapsuleGeometry(.009*s,.034*s,2,6),SKIN,0,-.024*s)],a);g.add(a);return a})}
          mesh(P,g);g.rotation.order='YXZ';return {g,arms,legs,s}};
      /* the shore: each edge between a low sand cell and the sea (e: its middle, t: along it, a/b: toward the sea) */
      const E=[],sea=c=>c&&c.t==='sea',cellAt=(x,z)=>C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],sandOK=c=>!!c&&c.t==='sand'&&!c.clear&&!c.rail&&!c.lkp&&(!c.o||c.o.k==='umb');
      L.all.forEach(c=>{if(c.t==='sand'&&topY(c)<=WY+.15)[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(sea(C[c.i+a]?.[c.j+b]))E.push({ex:WX(c.i)+.5+a*.5,ez:WX(c.j)+.5+b*.5,tx:b?1:0,tz:a?1:0,a,b})})});
      if(E.length){const seaC=L.all.filter(sea),land=L.all.filter(c=>!isW(c)),hard=land.filter(c=>!sandOK(c)),poles=L.all.filter(c=>c.o?.k==='umb').map(c=>[WX(c.i)+.5,WX(c.j)+.5]),
          boats=world.children.filter(o=>o.userData.boat||o.userData.barge||o.userData.yakata).map(o=>[o.position.x,o.position.z]),
          near=(x,z,cs)=>{let d=9,n=null;for(const c of cs){const e=Math.hypot(Math.max(Math.abs(x-WX(c.i)-.5)-.5,0),Math.max(Math.abs(z-WX(c.j)-.5)-.5,0));if(e<d){d=e;n=c}}return [d,n]},
          inCOL=(x,z,m)=>COL.some(b=>x>b[0]-m&&x<b[3]+m&&z>b[2]-m&&z<b[5]+m),
          /* on the sand: every point within r on sand of one level, nothing but sand and sea within r+.06, d0..d1 from the sea, pr clear of every parasol pole */
          onSand=(x,z,r,d0,d1,pr)=>{const c=cellAt(x,z);if(!sandOK(c)||inCOL(x,z,.05)||near(x,z,hard)[0]<r+.06)return false;
            for(const [a,b] of [[r,0],[-r,0],[0,r],[0,-r]]){const n=cellAt(x+a,z+b);if(!sandOK(n)||n.e!==c.e)return false}
            const d=near(x,z,seaC)[0];return d>=d0&&d<=d1&&poles.every(([a,b])=>Math.hypot(x-a,z-b)>=pr)},
          /* in the water: .3 to .55 out (.4 where a whale swims) from a low sandy shore with no other kind of land near, .4 inside the island's edge, 1 from any boat */
          inSea=(x,z,r)=>{if(!sea(cellAt(x,z))||Math.max(Math.abs(x),Math.abs(z))>N/2-.4-r||inCOL(x,z,.25))return false;const d=near(x,z,land)[0];
            return d>=.3&&d<=(T.cv.has('whale')?.4:.55)&&land.every(c=>near(x,z,[c])[0]>d+.45||c.t==='sand'&&(!c.o||c.o.k==='umb')&&topY(c)<=WY+.15)&&boats.every(([a,b])=>Math.hypot(x-a,z-b)>1)},
          taken=[],free=(x,z,r)=>taken.every(([a,b,rr])=>Math.hypot(x-a,z-b)>=r+rr),take=(x,z,r)=>taken.push([x,z,r]),
          at=(d0,d1)=>[pk(E),(q()-.5)*.9,d0+q()*(d1-d0)],pt=(e,u,D)=>[e.ex+e.tx*u-e.a*D,e.ez+e.tz*u-e.b*D],toSea=e=>Math.atan2(e.a,e.b),
          n=([f,a,b])=>Math.max(a,Math.min(b,Math.round(E.length*f))),
          WL=WY+.002,SP=T.cv.has('calm')?.075:.13,AMP=T.cv.has('calm')?.005:.016,
          /* where the breaker passing here is in its round (0 as its white line goes by), from the same timing as the sea's shader: the water there rises by AMP*(1+cos)/2 and tilts with sin */
          heave=(x,z,D,t)=>6.2832*(WPH(x,z)+t*.001*SP-.25-D*1.4-.1),SS=THREE.MathUtils.smoothstep,
          /* room to move in the water: every point it reaches (.045 to and from the shore, ±(w+.06) along it) is good water */
          roam=(e,u,D,r,w)=>[-1,-.5,0,.5,1].every(k=>[-.045,.045].every(o=>inSea(...pt(e,u+k*(w+.06),D+o),r))),
          /* something afloat: lifted and tipped by each breaker as it passes (in time with the sea's white line), with a shorter swell of its own over it, carried a little
             to and fro by the water and slowly drifting along the shore and turning; hv: how far it rises and falls, tl: how far it tips */
          flo=(g,x,z,D,e,y0,hv,tl,yw,ph)=>t=>{const w=heave(x,z,D,t),w2=t*.0021+ph,o=.03*Math.sin(w)+.012*Math.sin(w2*.8),v=.06*Math.sin(t*.00025+ph);
            g.position.set(x+e.a*o+e.tx*v,y0+hv*(.55*Math.cos(w)+.45*Math.sin(w2)),z+e.b*o+e.tz*v);g.rotation.set(tl*Math.sin(w2+.6)+.4*tl*Math.sin(w),yw+.25*Math.sin(t*.0003+ph),tl*.7*Math.sin(w2*.73+ph))},
          /* white water for the swimmers: a small dome of spray and a flat patch of foam on the surface, each its own see-through white, drawn over the sea */
          wh=()=>new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false}),
          splash=H=>{const m=new THREE.Mesh(new THREE.SphereGeometry(.018,10,5,0,Math.PI*2,0,Math.PI/2).scale(1,.6,1),wh());m.renderOrder=4;H.add(m);return m},
          foam=H=>{const m=new THREE.Mesh(new THREE.CircleGeometry(.016,12).rotateX(-Math.PI/2).scale(1,1,1.5),wh());m.renderOrder=4;H.add(m);return m},
          ST=[],AN=[],ring=()=>{L.swR++;return pk(RING)};
        if(!dusk){''' + (EXTRA2 if v == 2 else '') + r'''
        /* a sand pile with a bucket, a child sitting at it on the land side scooping with one hand */
        for(let k=0;k<40;k++){const [e,u,D]=at(.68,.9),[x,z]=pt(e,u,D),kx=x-e.a*.1,kz=z-e.b*.1;if(!onSand(x,z,.13,.62,1.6,.13)||!free(x,z,.13))continue;take(x,z,.13);const ty=topY(cellAt(x,z));
          ST.push(cg(new THREE.ConeGeometry(.05,.045,10),'#cfae74',x,ty+.0195,z),cg(new THREE.CylinderGeometry(.013,.011,.02,10),pk(['#e8590c','#fab005','#1c7ed6']),x+e.tx*.075,ty+.008,z+e.tz*.075));
          const f=fig(.58+q()*.04,pk(SUIT),'sit',{hat:q()<.5});f.g.position.set(kx,ty,kz);f.g.rotation.y=toSea(e);world.add(f.g);const ph=q()*6;
          AN.push(t=>{const c=.5+.5*Math.sin(t*.0042+ph);f.arms[1].rotation.x=-.25-1.3*c;f.arms[0].rotation.x=-.4-.35*(.5+.5*Math.sin(t*.0042+ph+1));f.g.rotation.x=.12*(1-c)});break}
        /* towels: first under the parasols (the towel along the way to the sea, beside the pole), then out on the open sand; on each one lying in the sun or sitting to face the sea */
        const tw=[];{const P=poles.slice();for(let i=P.length-1;i>0;i--){const j=Math.floor(q()*(i+1));[P[i],P[j]]=[P[j],P[i]]}
          const fits=(x,z,yw)=>{const ca=Math.cos(yw),sa=Math.sin(yw),c=[[-.0425,-.105],[.0425,-.105],[-.0425,.105],[.0425,.105],[0,0]].map(([a,b])=>[x+a*ca+b*sa,z-a*sa+b*ca]);
            return c.every(([a,b])=>onSand(a,b,0,.58,2.2,0))&&poles.every(([a,b])=>{const dx=a-x,dz=b-z,lx=dx*ca-dz*sa,lz=dx*sa+dz*ca;return Math.hypot(Math.max(Math.abs(lx)-.0425,0),Math.max(Math.abs(lz)-.105,0))>=.035})&&free(x,z,.115)};
          /* beside the pole on either side (the towel pointing to the sea), else on its land side (the towel along the shore) */
          for(const [px,pz] of P){const y0=toSea(E.reduce((b,e)=>Math.hypot(e.ex-px,e.ez-pz)<Math.hypot(b.ex-px,b.ez-pz)?e:b)),sd=q()<.5?1:-1;
            for(const [th,yw] of [[y0+sd*(Math.PI/2+(q()-.5)*.5),y0],[y0-sd*(Math.PI/2+(q()-.5)*.5),y0],[y0+Math.PI,y0+Math.PI/2]]){if(tw.length>=n(K.tw))break;const x=px+Math.sin(th)*.13,z=pz+Math.cos(th)*.13;if(fits(x,z,yw)){take(x,z,.115);tw.push([x,z,yw])}}}
          for(let k=0;k<80&&tw.length<n(K.tw);k++){const [e,u,D]=at(.78,1.7),[x,z]=pt(e,u,D),yw=toSea(e)+(q()-.5)*.5;if(fits(x,z,yw)){take(x,z,.115);tw.push([x,z,yw])}}}
        tw.forEach(([x,z,yw])=>{const ty=topY(cellAt(x,z)),ca=Math.cos(yw),sa=Math.sin(yw),c0=pk(TOW),c1=q()<.5?'#ffffff':pk(TOW);
          [[-.09,.03,c1],[0,.15,c0],[.09,.03,c1]].forEach(([o,l,c])=>ST.push(cg(new THREE.BoxGeometry(.085,.005,l),c,x+o*sa,ty+.0005,z+o*ca,0,yw)));
          const lie=q()<.55,f=fig(.76+q()*.08,pk(SUIT),lie?'lie':'sit',{hat:!lie&&q()<.4});f.g.position.set(x-(lie?0:.03)*sa,ty+.003,z-(lie?0:.03)*ca);f.g.rotation.y=yw+(lie?Math.PI*(q()<.5?1:0):0);world.add(f.g);
          if(!lie){const ph=q()*6,y0=f.g.rotation.y;f.arms[0].rotation.x=-.35;AN.push(t=>{f.g.rotation.y=y0+.18*Math.sin(t*.0007+ph);f.arms[1].rotation.x=-.35-1.1*Math.pow(Math.max(0,Math.sin(t*.0011+ph)),4)})}});
        /* children playing at the water's edge, just above the swash's reach, splashing with their arms */
        for(let m=0,k=0;m<K.edge&&k<60;k++){const [e,u,D]=at(.54,.6),[x,z]=pt(e,u,D);if(!onSand(x,z,.05,.54,.66,.27)||!free(x,z,.08))continue;take(x,z,.08);m++;
          const f=fig(.56+q()*.06,pk(SUIT),'stand',{hat:q()<.3}),ph=q()*6,y0=topY(cellAt(x,z));f.g.position.set(x,y0,z);f.g.rotation.y=toSea(e)+(q()-.5)*.8;world.add(f.g);
          AN.push(t=>{f.arms.forEach((a,i)=>{a.rotation.x=-.3-1.9*Math.max(0,Math.sin(t*.0075+ph+i*Math.PI))});f.g.position.y=y0+.012*Math.max(0,Math.sin(t*.015+ph))})}
        /* swimmers: heads and shoulders above the water, arms sculling under the surface, or resting on a swim ring; a child more often in a ring */
        /* K.sm of them (never in a ring) swim along the shore and back, .25 each way (STROKE; the crawl swims a thin loop, .045 to each side of that line) */
        for(let m=0,k=0,sm=0;m<n(K.sw)&&k<160;k++){const [e,u,D]=at(-.53,-.34),[x,z]=pt(e,u,D),kid=q()<.4,rg=m===0||q()<(kid?.75:.3),go=!rg&&sm<K.sm&&k<120;
          if(go?!roam(e,u,D,.07,.25)||![-1,-.5,0,.5,1].every(j=>free(x+e.tx*.25*j,z+e.tz*.25*j,.1)):!roam(e,u,D,.07,0)||!free(x,z,.16))continue;
          if(go){sm++;[-1,-.5,0,.5,1].forEach(j=>take(x+e.tx*.25*j,z+e.tz*.25*j,.1))}else take(x,z,.16);m++;
          const s=kid?.58+q()*.06:.76+q()*.08,f=fig(s,pk(SUIT),'swim',{ring:rg&&ring(),cap:!kid&&q()<.4&&pk(['#ffffff','#ffd43b','#e03131'])}),g=f.g,b0=WL-.115*s,ph=q()*6,dd=-near(x,z,land)[0];
          g.position.set(x,b0,z);world.add(g);
          if(go)''' + STROKE[stroke] + r'''
          else{const fl=flo(g,x,z,dd,e,b0,rg?.01:.022,rg?.13:.1,toSea(e)+Math.PI+(q()-.5)*2.4,ph);
            AN.push(t=>{fl(t);f.legs.forEach((l,i)=>{const k=Math.sin(t*(rg?.0018:.0032)+ph+i*Math.PI);l.rotation.x=(rg?.18:.4)*k;l.rotation.z=(i?1:-1)*.08});f.arms.forEach((a,i)=>{const e=i?1:-1;if(rg){a.rotation.x=-1.35+.3*Math.max(0,Math.sin(t*.003+ph+i*Math.PI));a.rotation.z=e*.75}
              else{a.rotation.x=-1.2+.2*Math.sin(t*.0035+ph);a.rotation.z=e*(.4+.35*Math.sin(t*.0035+ph+i))}})})}}}
        else{/* the evening: a few stay at the water's edge, looking out to sea */
          for(let m=0,k=0;m<K.eve&&k<60;k++){const [e,u,D]=at(.54,.62),[x,z]=pt(e,u,D);if(!onSand(x,z,.05,.54,.68,.27)||!free(x,z,.1))continue;take(x,z,.1);
            const kid=m===1,f=fig(kid?.58:.76+q()*.08,pk(SUIT),'stand',{hat:!kid&&q()<.5}),ph=q()*6;m++;f.g.position.set(x,topY(cellAt(x,z)),z);f.g.rotation.y=toSea(e)+(q()-.5)*.5;world.add(f.g);
            const y0=f.g.rotation.y;AN.push(t=>{f.arms.forEach((a,i)=>{a.rotation.x=kid?-.3-1.2*Math.max(0,Math.sin(t*.006+ph+i*Math.PI)):.1*Math.sin(t*.0015+ph+i)});f.g.rotation.y=y0+.15*Math.sin(t*.0006+ph)})}}
        if(ST.length){const m=new THREE.Mesh(BGU.mergeGeometries(ST),SMt);m.receiveShadow=true;world.add(m)}
        if(AN.length)anim.push(t=>AN.forEach(f=>f(t)))}}
'''

R = lambda v, st='crawl': [
    # the beach people are built after the boats, the fireworks' barges and every landmark (COL), before the town's trees are trimmed at its edge
    ("    yield;/* a landmark's tree (treeM) reaching past the island's edge",
     block(v, st) + "    yield;/* a landmark's tree (treeM) reaching past the island's edge"),
    # a tap on one of them opens their own card
    ("{const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return 'person'}}",
     "{const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return pp.userData.swim?'person_swim':'person'}}"),
    ("      person:{t:'まちの人',l:[",
     "      person_swim:{t:'海水浴の人',l:['夏の浜で、海水浴を楽しんでいる人です。',['!dusk','泳いだり、砂で遊んだり、タオルの上でひと休みしたり、みんな思い思いにすごしています。'],['dusk','日がかたむいてきました。波打ちぎわで、もう少しだけ海をながめています。']]},\n"
     "      person:{t:'まちの人',l:["),
    # the beach card: the swim rings, only where there are any (a summer morning or day with room in the water)
    ("['夏&!night','夏には、海水浴の人でにぎわいます。'],",
     "['夏&!night','夏には、海水浴の人でにぎわいます。'],['夏&!lit&ring','浮き輪につかまって、波にゆられている人もいます。'],"),
    ("return w==='lit'?tm==='夕方'||tm==='夜':",
     "return w==='lit'?tm==='夕方'||tm==='夜':w==='ring'?!!T.lay.swR:"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--stroke', choices=tuple(STROKE), default='crawl')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    h = pathlib.Path(a.src).read_text(encoding='utf-8')
    bad = 0
    for old, new in R(a.variant, a.stroke):
        k = h.count(old)
        if k != 1:
            print(f'anchor x{k}: {old[:80]!r}'); bad += 1
    if '[swimmers]' in h:
        print('already applied'); bad += 1
    if bad:
        sys.exit(1)
    print('md5 src', hashlib.md5(h.encode()).hexdigest(), f'{len(R(a.variant, a.stroke))} anchors OK')
    if a.check:
        return
    if not a.out:
        sys.exit('give -o OUT (this script never writes the main app)')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or FORBID in out.parents or out == FORBID:
        sys.exit('refusing to write under /home/user/name-town/')
    for old, new in R(a.variant, a.stroke):
        h = h.replace(old, new, 1)
    out.write_text(h, encoding='utf-8')
    print('wrote', out)


if __name__ == '__main__':
    main()
