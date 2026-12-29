#!/usr/bin/env python3
"""momo: the peach (桃) of a 桃/もも town, larger and closer to the real flower.
Main draws 桃 in two places: the 一面の花畑 (a field of generic five-pointed pale-pink blossoms on stems, the same as every spring field)
and the little trees in the flower plots (flowerK 'momo', shared with 梅: a .22 tall tree whose blossoms are only .023 across).

  --variant 1  桃の花（大きく）: the same plants, larger. The plot trees x1.3 (.22 -> .29 tall), blossoms .023 -> .042 across (x1.8); the field's
               blossoms .068 -> .085 across (x1.25). Every blossom is a real peach flower: five rounded petals, 桃色 paling to the rim over a darker
               pink eye, a ring of pink stamens tipped yellow, a small red calyx; flowers sit tight on the shoots, narrow young leaves at the tips.
               (after the flowers of a fruiting peach, e.g. 白鳳: 3-4 cm, deeper pink at the base, long stamens, leaves unfolding as they open)
  --variant 2  花桃（照手・源平）: ornamental peach shrubs. Plots and field get an upright broom-shaped shrub (.30 tall) of 5-6 shoots densely set with
               double flowers (two rings of rounded petals, .04 across) in 照手桃 pink, 照手紅 red, 照手白 white or 源平 (all three on one plant,
               whole shoots of one colour); the field becomes rows of these shrubs (as in the 花桃の里 of 月川温泉 / 昼神).
  --variant 3  花桃の花畑だけ: variant 2's field of 花桃 shrubs, and no peach in the flower plots at all. A 桃/もも town's plots get the flower main
               plants beside any other 一面の花畑 (flKind -> mkFLS().one: the season's first other flower, 菜の花 in spring; the sector flower if the town
               has no field cell), at the same spots with the same seeds, so layout and random streams are unchanged; only those plants change kind.
               flower() thins plot plants by the town's flower (T.flk||fk), so they stand one for one where main's peach trees stood
               (unthinned 菜の花 at every spot would crowd: neighbours touch). The field's seeds are ones the thinning keeps (sd%7<3).
  --variant 4  花桃の里（月川温泉郷）: the 一面の花畑 becomes rows of rounded 花桃 trees (.42 tall, crowns of blossom lumps, 紅:桃:白 about 4:3:2 and one in
               ten 源平) either side of a gravel walk down the field, crowns touching, every tree an instance; the plots as variant 3 (no peach). No peach is
               drawn through flowerK any more, so main's shared 梅/桃 block becomes the 梅 block alone.
  --variant 5  花桃の里・区画は緑だけ: variant 4, and a 桃 town's flower plots get no plants at all (they stay lawn).
  --variant 8  花桃の里（一本一色）: variant 4's 花桃の里 with no 源平: every tree is one colour, 紅, 桃 or 白, and the colours lie in drifts (a smooth
               noise over the rows seeded by the town; 白 on the band between 紅 and 桃, so white stands in short ribbons between the deeper pinks; no tree
               is alone in a drift of another colour). Crowns are one cloud of soft bulges (darker in its hollows and beneath, freckled flower by flower in the
               material); the tips of thin dark shoots show at its edges and top, and fallen petals of the tree's colour lie on the lawn round it and on the walk.
               Plots as variant 3/4 (no peach).
  --variant 9  variant 8, and a 桃 town's flower plots stay lawn (as variant 5).
  --variant 10 花桃の里（丸い樹冠）: variant 8 (one colour a tree, in drifts, freckled blossom, petals) with tidy crowns: each a smooth dome a little
               wider than tall (.23 across, .15 high), flatter and darker beneath, gently uneven (two shapes), on a longer bare trunk (.24 of it shows); a
               tree is scaled .92-1.06 with a slight tilt, and stands off its neighbours by a small gap or a darker seam, so every tree reads on its own.
  --variant 11 variant 10, and a 桃 town's flower plots stay lawn (as variant 5).
  --variant 12 花桃の里（株立ちの木）: variant 8's field, colours, drifts and petals, spaced as variant 10, with new trees after the 花桃 of 月川温泉郷: a short
               trunk (.075) that splits at hip height into three or four limbs rising out at 55-65 degrees; a large blossom cluster at each limb's end, a smaller
               one between each two limbs on a side shoot and one or two over the middle, so the crown is one thick closed mound of clusters (about .26 across,
               .18 deep, top at .35), rounded to vase-shaped, lumpy and darker in the creases, no lobe hanging below it, the limbs showing only under it and
               no twig through it. Three tree shapes. It edits only A_COL, A_FLD and A_FLD2, so it applies both to main and after fix_plots.py --variant 5/6;
               it is meant for the latter (plots lawn). On main alone use variant 13.
  --variant 13 variant 12 for main without fix_plots.py: a 桃 town's flower plots stay lawn (as variant 5) and the shared 梅/桃 tree becomes 梅 alone.
  --plain      with variant 12 or 13 (later_list 176): smooth crowns. The crown keeps its shape and its shading (darker in the creases and beneath)
               but is not freckled flower by flower: no bloom shader, a plain smooth-shaded material.
梅 keeps its own tree, unchanged (white/pale-pink round flat flowers, red buds, no leaves, a dark angular tree with upright whips).

usage:  python3 fix_momo.py [--check] --variant N [--plain] --src IN [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be the main app.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

OLD_BLOCK = r"""      if(k==='ume'||k==='momo'){/* plum: a dark, angular tree whose scaffolds end in straight upright whips, round blossoms sitting close along them, red buds between /
           peach: a spreading crown thick with deep-pink blossoms in clusters and narrow fresh leaves */
        const bark='#3a2a22',tw=k==='ume'?'#4a382c':'#6a3a2c',V3=THREE.Vector3;
        const blos=(fx,fy,fz,d)=>{const c=pc();frame(fx,fy,fz,d,q()*6);whorl(5,(k==='ume'?.0115:.013)*s,(k==='ume'?.012:.012)*s,k==='ume'?.4:.55,{c0:k==='ume'&&c==='#ffffff'?'#f3e2e6':shade(c,.28),c1:mix(c,'#ffffff',.18),cv:mix(c,'#ffffff',.3),cup:.55,curl:-.05,nu:2,nv:3},0,.001,.25);
          dot(.003,0,.003,0,'#f0c040')};
        const br=(ax,ay,az,d,len,r,dep)=>{const bx=ax+d.x*len,by=ay+d.y*len,bz=az+d.z*len;home();rodL(ax,ay,az,bx,by,bz,r,dep>1?bark:tw);
          if(dep<=1){const n=k==='momo'?(dep?1:3):(dep?0:2);for(let f=0;f<n;f++){const t=(f+.4+q()*.3)/n,px=ax+(bx-ax)*t,py=ay+(by-ay)*t,pz=az+(bz-az)*t,o=new V3(q()-.5,.2+q()*.6,q()-.5).normalize(),ox=o.x*.004,oz=o.z*.004;
              if(k==='ume'&&q()<.3){home();dot(.0035,px+ox,py+.002,pz+oz,'#b0283c');continue}blos(px+ox,py+.002,pz+oz,o.add(new V3(0,.4,0)))}
            if(k==='momo'&&!dep)for(let e=0;e<3;e++)leaf(.022*s,.006*s,q()*6,.6,bx,by,bz,{s:'point',nu:2,nv:2,c0:'#4f8a3a',c1:'#8cc46a'})}
          if(!dep)return;const kids=dep===1?(k==='ume'?3:2):2+(q()<.5?1:0);
          for(let c=0;c<kids;c++){const a=rot+c*2.4+dep+(q()-.5),sp=dep===1&&k==='ume'?.25:.75,nd=new V3(d.x*.5+Math.cos(a)*sp,(dep===1&&k==='ume'?1.4:.55)+q()*.3,d.z*.5+Math.sin(a)*sp).normalize();
            br(bx,by,bz,nd,len*(dep===1&&k==='ume'?.85:.7)*(.85+q()*.3),r*.62,dep-1)}};
        br(0,0,0,new V3((q()-.5)*.35,1,(q()-.5)*.35).normalize(),.09*s,.012,3);home();return}
"""

# 梅 alone: the same tree, draw for draw (the same random sequence), without the peach's branches
UME_BLOCK = r"""      if(k==='ume'){/* plum: a dark, angular tree whose scaffolds end in straight upright whips, round blossoms sitting close along them, red buds between */
        const bark='#3a2a22',tw='#4a382c',V3=THREE.Vector3;
        const blos=(fx,fy,fz,d)=>{const c=pc();frame(fx,fy,fz,d,q()*6);whorl(5,.0115*s,.012*s,.4,{c0:c==='#ffffff'?'#f3e2e6':shade(c,.28),c1:mix(c,'#ffffff',.18),cv:mix(c,'#ffffff',.3),cup:.55,curl:-.05,nu:2,nv:3},0,.001,.25);
          dot(.003,0,.003,0,'#f0c040')};
        const br=(ax,ay,az,d,len,r,dep)=>{const bx=ax+d.x*len,by=ay+d.y*len,bz=az+d.z*len;home();rodL(ax,ay,az,bx,by,bz,r,dep>1?bark:tw);
          if(!dep)for(let f=0;f<2;f++){const t=(f+.4+q()*.3)/2,px=ax+(bx-ax)*t,py=ay+(by-ay)*t,pz=az+(bz-az)*t,o=new V3(q()-.5,.2+q()*.6,q()-.5).normalize(),ox=o.x*.004,oz=o.z*.004;
            if(q()<.3){home();dot(.0035,px+ox,py+.002,pz+oz,'#b0283c');continue}blos(px+ox,py+.002,pz+oz,o.add(new V3(0,.4,0)))}
          if(!dep)return;const kids=dep===1?3:2+(q()<.5?1:0);
          for(let c=0;c<kids;c++){const a=rot+c*2.4+dep+(q()-.5),sp=dep===1?.25:.75,nd=new V3(d.x*.5+Math.cos(a)*sp,(dep===1?1.4:.55)+q()*.3,d.z*.5+Math.sin(a)*sp).normalize();
            br(bx,by,bz,nd,len*(dep===1?.85:.7)*(.85+q()*.3),r*.62,dep-1)}};
        br(0,0,0,new V3((q()-.5)*.35,1,(q()-.5)*.35).normalize(),.09*s,.012,3);home();return}
"""

# ---- variant 1: 桃の花（大きく） ----
MOMO1 = r"""      if(k==='momo'){/* peach (桃, after the flowers of a fruiting peach such as 白鳳): a low spreading tree, its shoots set close with cup-shaped blossoms of five
           rounded petals, 桃色 paling to the rim over a darker pink eye, a ring of pink stamens tipped yellow and a red calyx; narrow fresh leaves unfold at the
           shoot tips as the flowers open. part 'sprig': one flowering tip for the 一面の花畑 (its head at the origin; the field gives it its shoot) */
        const V3=THREE.Vector3,S=1.3*s,bark='#4a2c26',tw='#7a3a2c',YL={s:'point',nu:2,nv:1,fold:.15,c0:'#5f9a3a',c1:'#a8d46c',cv:'#c4e48a'},
          /* one blossom, petals R long, in the current frame, facing +y */
          /* a rounded petal L long, W wide (obovate, widest two thirds out, a round tip), c0 at the base paling to c1 at the rim, cupped across and
             curled back a little at the tip; yawed a, tilted up t, set out r0 (and dy up) in the current frame. fine: a ring of points between base and
             rim (8 triangles), else a fan from the base (4) */
          rp=(L,W,c0,c1,a,t,r0,cup,dy,fine)=>{const A=new THREE.Color(c0),B=new THREE.Color(c1),M=A.clone().lerp(B,.45),pos=[],col=[],ix=[],
              pt=(x,z,c)=>{pos.push(x,cup*W*2*(z/W)*(z/W)-.08*L*(x/L)*(x/L),z);col.push(c.r,c.g,c.b)};
            pt(0,0,A);if(fine)[-.42,0,.42].forEach(z=>pt(.45*L,z*W,M));for(let j=0;j<5;j++){const th=(-80+40*j)*Math.PI/180;pt(.55*L+.45*L*Math.cos(th),.5*W*Math.sin(th),B)}
            if(fine)ix.push(0,2,1,0,3,2,1,5,4,1,2,5,2,6,5,2,7,6,2,3,7,3,8,7);else for(let j=1;j<5;j++)ix.push(0,j+1,j);
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(ix);
            g.rotateZ(t);g.translate(r0*Math.cos(t),dy+r0*Math.sin(t),0);g.rotateY(a);g.computeVertexNormals();em(g,'#ffffff',VC)},
          pb=(R,c)=>{const ph=q()*6,c0=shade(c,.3),c1=mix(c,'#ffffff',.18);for(let i=0;i<5;i++)rp(R*(1+(q()-.5)*.12),R*.9,c0,c1,ph+i*1.2566+(q()-.5)*.08,[.44,.52,.4,.48,.36][i],R*.04,.12,0,1);
            /* the stamens, each a pink filament and a yellow anther in planes of their own */
            const pos=[],col=[],F=new THREE.Color(winter?mix('#f6a0bd','#ffffff',.2):'#f6a0bd'),Y=new THREE.Color('#f2b632');
            for(let i=0;i<8;i++){const a=i/8*Math.PI*2+q()*.3,ca=Math.cos(a),sa=Math.sin(a),w=R*.035,bx=ca*R*.07,bz=sa*R*.07,ex=ca*R*.4,ez=sa*R*.4,ey=R*.46;
              pos.push(bx+sa*w,R*.03,bz-ca*w,ex,ey,ez,bx-sa*w,R*.03,bz+ca*w,ex+sa*w*1.3,ey,ez-ca*w*1.3,ex+ca*R*.03,ey+R*.05,ez+sa*R*.03,ex-sa*w*1.3,ey,ez+ca*w*1.3);
              [F,Y,F,Y,Y,Y].forEach(v=>col.push(v.r,v.g,v.b))}
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();em(g,'#ffffff',VC);
            /* the calyx: a small red cup under the petals */
            em(new THREE.ConeGeometry(R*.2,R*.26,5,1,true).rotateX(Math.PI).translate(0,-R*.11,0),'#a03a44',{flatShading:true,roughness:.7})};
        if(part==='sprig'){const c=pc(),R=.039*s;frame(0,0,0,new V3((q()-.5)*.4,1,(q()-.5)*.4),q()*6);pb(R,c);
          /* odd seeds: a second blossom sitting tight against the shoot below the first */
          if(sd%2){const a=q()*6;frame(Math.cos(a)*.009,-.03,Math.sin(a)*.009,new V3(Math.cos(a),.45,Math.sin(a)),q()*6);pb(R*.75,pc())}
          for(let e=0;e<2;e++)leaf(.032*s,.008*s,rot+e*Math.PI+.8,.75,0,-.01,0,YL);home();return}
        const br=(ax,ay,az,d,len,r,dep)=>{const bx=ax+d.x*len,by=ay+d.y*len,bz=az+d.z*len;home();rodL(ax,ay,az,bx,by,bz,r,dep>1?bark:tw);
          if(dep<=1){const n=dep?1:3;for(let f=0;f<n;f++){const t=(f+.45+q()*.3)/(n+.2),o=new V3(q()-.5,.25+q()*.5,q()-.5).normalize();
              frame(ax+(bx-ax)*t+o.x*r*1.3,ay+(by-ay)*t+o.y*r*.6,az+(bz-az)*t+o.z*r*1.3,o.add(new V3(0,.4,0)),q()*6);pb(.02*s,pc())}
            if(!dep){const la=Math.atan2(bz,bx)*3+by*40;for(let e=0;e<3;e++)leaf(.03*S,.0075*S,la+e*2.1,.65,bx,by,bz,YL);home();dot(.004*S,bx,by+.003,bz,'#e0507f')}}
          if(!dep)return;const kids=dep===1?2:2+(q()<.5?1:0);
          for(let c=0;c<kids;c++){const a=rot+c*2.4+dep+(q()-.5),nd=new V3(d.x*.5+Math.cos(a)*.75,.55+q()*.3,d.z*.5+Math.sin(a)*.75).normalize();br(bx,by,bz,nd,len*.7*(.85+q()*.3),r*.62,dep-1)}};
        br(0,0,0,new V3((q()-.5)*.35,1,(q()-.5)*.35).normalize(),.09*S,.012*1.3,3);home();return}
"""
FIELD1 = r"""    /* the 一面の花畑 of peach: flowering peach tips (flowerK part 'sprig') on thin red-brown shoots, 100 a full cell, four templates, every tip an instance;
       a third nestle low among the others with no shoot of their own (single blossoms only, so no blossom hangs below a missing shoot) */
    function momoField(x0,ty,z0,xl,xh,zl,zh,q){const E=[0,1,2,3].map(v=>{const key='momoF|'+v;let e=FLI.get(key);if(e)return e;const parts=new Map();
        CAP=(g,c,o)=>{const kk=c+JSON.stringify(o);if(!parts.has(kk))parts.set(kk,{m:mat(c,o),g:[]});parts.get(kk).g.push(clean(g))};try{flowerK('momo',0,0,0,v*977+13,'sprig')}finally{CAP=null}
        e={parts:[...parts.values()].map(p=>({m:p.m,g:BGU.mergeGeometries(p.g,false)})).concat({g:new THREE.CylinderGeometry(.0024,.003,1,4,1,true).translate(0,-.5,0),m:mat(winter?'#7a6a52':'#7a4a34',{roughness:.8}),stem:1}),list:[],stemL:[],lod:1};
        FLI.set(key,e);return e});
      for(let k=0;k<100;k++){const x=x0+xl+q()*(xh-xl),z=z0+zl+q()*(zh-zl),h=.07+q()*.06,ns=k%3===2,e=E[ns?1+2*(k%2):k%4],tl=q()*.3,az=q()*Math.PI*2,s=.85+q()*.3,
          head=new THREE.Vector3(x,ns?ty+.03+h*.15:ty+h,z);
        e.list.push(new THREE.Matrix4().compose(head,new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.cos(az)*tl,q()*6.28,Math.sin(az)*tl)),new THREE.Vector3(s,s,s)));
        if(!ns)e.stemL.push(new THREE.Matrix4().compose(head,new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),az),new THREE.Vector3(1,h,1)))}}
"""

# ---- variant 2: 花桃（照手・源平） ----
MOMO2 = r"""      if(k==='momo'){/* 花桃 (ornamental peach), after the upright broom-shaped 照手 peaches (照手桃 pink, 照手紅 red, 照手白 white) and the 源平 peach that bears
           all three on one plant, whole shoots of one colour: a short trunk splitting into upright shoots densely set with double blossoms (two rings of rounded
           petals round a small gold eye), a few narrow young leaves at the tips */
        const V3=THREE.Vector3,G=[P,[P[0]],[P[1]],[P[2]]],pal=G[Math.floor(q()*G.length)],YL={s:'point',nu:2,nv:1,fold:.15,c0:'#5f9a3a',c1:'#a8d46c',cv:'#c4e48a'},
          /* a rounded petal L long, W wide (obovate, widest two thirds out, a round tip), c0 at the base paling to c1 at the rim, cupped across and
             curled back a little at the tip; yawed a, tilted up t, set out r0 (and dy up) in the current frame. fine: a ring of points between base and
             rim (8 triangles), else a fan from the base (4) */
          rp=(L,W,c0,c1,a,t,r0,cup,dy,fine)=>{const A=new THREE.Color(c0),B=new THREE.Color(c1),M=A.clone().lerp(B,.45),pos=[],col=[],ix=[],
              pt=(x,z,c)=>{pos.push(x,cup*W*2*(z/W)*(z/W)-.08*L*(x/L)*(x/L),z);col.push(c.r,c.g,c.b)};
            pt(0,0,A);if(fine)[-.42,0,.42].forEach(z=>pt(.45*L,z*W,M));for(let j=0;j<5;j++){const th=(-80+40*j)*Math.PI/180;pt(.55*L+.45*L*Math.cos(th),.5*W*Math.sin(th),B)}
            if(fine)ix.push(0,2,1,0,3,2,1,5,4,1,2,5,2,6,5,2,7,6,2,3,7,3,8,7);else for(let j=1;j<5;j++)ix.push(0,j+1,j);
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(ix);
            g.rotateZ(t);g.translate(r0*Math.cos(t),dy+r0*Math.sin(t),0);g.rotateY(a);g.computeVertexNormals();em(g,'#ffffff',VC)},
          dbl=(R,c)=>{const w=c==='#ffffff',c0=w?'#ecd3dc':shade(c,.3),c1=w?'#ffffff':mix(c,'#ffffff',.22),cc=winter?mix(c1,'#ffffff',.25):c1,ph=q()*6;
            for(let i=0;i<5;i++)rp(R*(1+(q()-.5)*.1),R*.95,c0,cc,ph+i*1.2566,.45,R*.06,.2,0,0);for(let i=0;i<5;i++)rp(R*.68,R*.72,c0,mix(cc,c0,.25),ph+.628+i*1.2566,.95,R*.04,.2,R*.06,0);
            dot(R*.16,0,R*.16,0,w?'#e8d56a':'#f2c040')};
        const h0=.04*s,ns=5+Math.floor(q()*2);home();rodL(0,0,0,0,h0,0,.011,'#4a2c26');
        for(let i=0;i<ns;i++){const a=rot+i*6.2832/ns+(q()-.5)*.4,sp=.1+q()*.16,L=(.21+q()*.07)*s,c=pal[i%pal.length],d=new V3(Math.sin(sp)*Math.cos(a),Math.cos(sp),Math.sin(sp)*Math.sin(a)),
            A=new V3(d.x*.007,h0-.005,d.z*.007),T=A.clone().addScaledVector(d,L);
          home();rodL(A.x,A.y,A.z,T.x,T.y,T.z,.0055,i%2?'#5a2e28':'#6a3428');
          for(let f=0;f<6;f++){const t=.18+f*.14+q()*.05,Q=A.clone().lerp(T,t),b=a+f*2.4+q(),o=new V3(Math.cos(b),.35+q()*.5,Math.sin(b)).normalize();
            frame(Q.x+o.x*.006,Q.y+o.y*.003,Q.z+o.z*.006,o,q()*6);dbl(.022*s,pal.length>1&&q()<.2?pal[Math.floor(q()*pal.length)]:c)}
          for(let e=0;e<2;e++)leaf(.03*s,.0075*s,a+e*2.2+q(),.85,T.x,T.y,T.z,YL)}
        home();return}
"""
FIELD2 = r"""    /* the 一面の花畑 of 花桃: rows of the upright shrubs (flowerK 'momo', each an instance through flower) .25 apart, .2 apart along a row, every other row
       shifted half a step; the lattice runs on unbroken from cell to cell, as in the 花桃の里 of 月川温泉. The seeds are those flower keeps (sd%7<3) */
    function momoField(x0,ty,z0,xl,xh,zl,zh,q){for(let r=0;r<4;r++){const z=-.375+r*.25;if(z<zl+.1||z>zh-.1)continue;
        for(let x=-.5+.1*(r%2);x<.5;x+=.2){if(x<xl+.09||x>xh-.09)continue;const k=Math.floor(q()*1e5);flower(x0+x+(q()-.5)*.03,ty,z0+z+(q()-.5)*.03,null,k*7+k%3,'momo')}}}
"""

# ---- variant 3: 花桃の花畑だけ (the plots never grow a peach) ----
A_FLK = "    function flKind(x,z){if(T.flk)return T.flk;"
FLK3 = "    /* a 桃 town's peach grows only as its 一面 field of 花桃: its plots get the flower planted beside any other field */\n    function flKind(x,z){if(T.flk&&T.flk!=='momo')return T.flk;"
A_THIN = "|fuji|ume|momo|lotus|sun|hagi)$/.test(fk)&&sd%7>2)return;"
THIN3 = "|fuji|ume|momo|lotus|sun|hagi)$/.test(T.flk||fk)&&sd%7>2)return;"

# ---- variants 4 and 5: 花桃の里 ----
FIELD4 = r"""    /* the 一面の花畑 of a 桃 town is a 花桃の里 (after 月川温泉郷 and 昼神 in April): rounded 花桃 trees about .42 tall (well under a house's eaves, a little over
       half the town's other trees), each crown a billowing cloud of blossom so dense no branch or leaf shows, on a short dark trunk (its foot 3 mm into the lawn); each tree one colour, 紅, 桃
       or 白 (P, about 4:3:2), one in ten 源平 (red and white shoots on one crown). They stand in staggered rows .26 apart either side of a gravel walk down
       the middle of the field along its longer side, crowns touching and reaching over the walk's edges; the rows run on from cell to cell, and their trunks
       stay RC in from a field's outer edge, so every crown stays inside its own cell. Every tree is two instances (FLI): a crown (two shapes tinted per tree, or one of two 源平 crowns) and a trunk */
    function momoField(x0,ty,z0,xl,xh,zl,zh,q,cc,P){const RC=.17,SP=.26,PW=.07,
        /* crown k (0, 1: tinted per tree; 2, 3: 源平) or the trunk (4), its foot at the origin: lumps of blossom (smooth low spheres) round a central mass,
           shaded lighter on top and mottled; 源平 lumps are white or 紅 whole */
        E=k=>{const key='momoT|'+k;let e=FLI.get(key);if(e)return e;const r=rng(k*131+7);
          if(k===4){e={parts:[{g:new THREE.CylinderGeometry(.015,.022,.195,6,1,true).translate(0,.0945,0),m:mat('#4a3430',{roughness:.9})}],list:[]};FLI.set(key,e);return e}
          const L=[[0,.27,0,.13]],a0=r()*6.28;for(let i=0;i<6;i++){const a=a0+i*1.047+(r()-.5)*.4,o=.075+r()*.03;L.push([Math.cos(a)*o,.21+r()*.05,Math.sin(a)*o,.085+r()*.015])}
          for(let i=0;i<3;i++){const a=a0+.5+i*2.09+(r()-.5)*.5;L.push([Math.cos(a)*.05,.33+r()*.03,Math.sin(a)*.05,.07+r()*.012])}
          /* each lump a low sphere with a knobbly surface and a mottled shade, both from a hash of the corner (the same at a shared corner, so the lump stays
             closed and smooth): soft lit and shadowed clusters of blossom, lighter on top, darker beneath */
          const hs=(a,b,d)=>{let h=Math.imul(a,73856093)^Math.imul(b,19349663)^Math.imul(d,83492791);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296},
            gs=L.map(([x,y,z,R],i)=>{const g=new THREE.IcosahedronGeometry(R,1),Pp=g.attributes.position,N=g.attributes.normal,cl=[],c=new THREE.Color(k<2?'#ffffff':i%3===1?P[0]:P[2]);
            for(let v=0;v<Pp.count;v++){const X=Math.round(Pp.getX(v)*1e4),Y=Math.round(Pp.getY(v)*1e4),Z=Math.round(Pp.getZ(v)*1e4)+k,f=1+(hs(X,Y,Z)-.5)*.2,w=hs(Z,X,Y),
                s2=(w<.18?.8:.92+w*.08)*(.82+.18*(N.getY(v)*.5+.5));Pp.setXYZ(v,Pp.getX(v)*f,Pp.getY(v)*f,Pp.getZ(v)*f);cl.push(c.r*s2,c.g*s2,c.b*s2)}
            g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));return g.scale(1,.86,1).translate(x,y,z)});
          e={parts:[{g:BGU.mergeGeometries(gs,false),m:mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.8,emissive:'#2a1a1e'})}],list:[]};if(k<2)e.cl=[];FLI.set(key,e);return e},
        F=T.lay.all.filter(c=>c.fld),ox=x0-cc.i,oz=z0-cc.j,I=F.map(c=>c.i),J=F.map(c=>c.j),ax=Math.max(...I)-Math.min(...I)>=Math.max(...J)-Math.min(...J),
        /* s along the walk, t across it, in this cell's own coordinates */
        pc=ax?(Math.min(...J)+Math.max(...J))/2+oz-z0:(Math.min(...I)+Math.max(...I))/2+ox-x0,[sl,sh,tl,th]=ax?[xl,xh,zl,zh]:[zl,zh,xl,xh],
        lo=v=>v>-.5?v+RC:-.5,hi=v=>v<.5?v-RC:.5,s0=ax?x0:z0,
        /* a trunk stays 3 cm off a cell's side, so its foot never meets the face between two cells' ground */
        cl=(v,l,h)=>Math.min(h<.5?h-RC:.47,Math.max(l>-.5?l+RC:-.47,v));
      /* the walk: a gravel strip 6 mm proud of the lawn, this cell's part of it */
      {const a=Math.max(tl,pc-PW),b=Math.min(th,pc+PW);if(b>a){const w=sh-sl,d=b-a,u=(sl+sh)/2,v=(a+b)/2;ax?box(w,.006,d,x0+u,ty,z0+v,'#d6c9ad',{},0,false):box(d,.006,w,x0+v,ty,z0+u,'#d6c9ad',{},0,false)}}
      for(const sd of [-1,1])for(let k=0;k<9;k++){const t=pc+sd*(.26+k*SP);if(t<lo(tl)||t>=hi(th))continue;
        for(let a=Math.ceil((s0+sl)/SP)-1;a*SP<s0+sh+SP;a++){const s=a*SP+(k%2)*SP/2-s0;if(s<lo(sl)||s>=hi(sh))continue;
          const ss=cl(s+(q()-.5)*.05,sl,sh),tt=cl(t+(q()-.5)*.05,tl,th),w=q(),g=w<.1,c=g?0:(w-.1)/.9,m=new THREE.Matrix4().compose(
              new THREE.Vector3(x0+(ax?ss:tt),ty,z0+(ax?tt:ss)),new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),q()*6.28),new THREE.Vector3().setScalar(.88+q()*.24)),
            e=E(g?2+(q()<.5?1:0):q()<.5?0:1);
          e.list.push(m);if(!g)e.cl.push(new THREE.Color(P[c<4/9?0:c<7/9?1:2]).lerp(new THREE.Color('#ffffff'),q()*.08));E(4).list.push(m.clone())}}}
"""
HOOK4 = "      if(fk==='momo'){momoField(x0,ty,z0,xl,xh,zl,zh,q,cc,P);return}\n"
A_FLW = "    function flower(x,y,z,col,sd,fd){const fk=fd||flKind(x,z);"
FLW5 = "    function flower(x,y,z,col,sd,fd){if(T.flk==='momo')return;/* a 桃 town's plots stay lawn: its peach is its 花桃の里 alone */const fk=fd||flKind(x,z);"

# ---- variants 8 and 9: 花桃の里, one colour a tree, in drifts ----
FIELD8 = r"""    /* the 一面の花畑 of a 桃 town is a 花桃の里 (after 月川温泉郷 and 昼神 in April): rounded 花桃 trees about .42 tall (well under a house's eaves, a little over
       half the town's other trees) in staggered rows .26 apart either side of a gravel walk down the middle of the field along its longer side, crowns touching
       and reaching over the walk's edges; the rows run on from cell to cell, and their trunks stay RC in from a field's outer edge, so every crown stays inside
       its own cell. Each tree is one colour, 紅, 桃 or 白 (P), in drifts: neighbours mostly share a colour, and 白 stands in short ribbons between the deeper
       pinks. Its crown is a dense cloud of blossom, freckled flower by flower, the tips of a few thin dark shoots showing at its edges; its fallen petals lie on the lawn round it and on the walk.
       Every tree is three instances (FLI): a crown (one of two shapes, tinted per tree), its trunk and shoots, and its petals */
    function momoField(x0,ty,z0,xl,xh,zl,zh,q,cc,P){const RC=.17,SP=.26,PW=.07,RX=.155,RY=.135,CY=.27,V=THREE.Vector3,
        hs=(a,b,d)=>{let h=Math.imul(a,73856093)^Math.imul(b,19349663)^Math.imul(d,83492791);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296},
        /* crown k (0, 1), trunk and shoots (2), petals under a tree (3) or on the walk (4), each at the origin */
        E=k=>{const key='momoH|'+k;let e=FLI.get(key);if(e)return e;const r=rng(k*131+11);
          if(k===2){/* the trunk (its foot 3 mm into the lawn) and five thin dark shoots from its top out through the crown's lower side, seen beneath it,
               their tips just outside it */
            const o=new V(0,.18,0),gs=[new THREE.CylinderGeometry(.015,.022,.195,6,1,true).translate(0,.0945,0)];
            for(let i=0;i<5;i++){const a=i*1.257+r()*.5,el=.12+r()*.3,d=new V(Math.cos(el)*Math.cos(a),Math.sin(el),Math.cos(el)*Math.sin(a)),
                A=(d.x/RX)**2+(d.y/RY)**2+(d.z/RX)**2,B=2*(o.y-CY)*d.y/RY**2,C=((o.y-CY)/RY)**2-1,l=(-B+Math.sqrt(B*B-4*A*C))/(2*A)+.012;
              gs.push(new THREE.CylinderGeometry(.002,.005,l,3,1,true).translate(0,l/2,0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new V(0,1,0),d)).translate(o.x,o.y,o.z))}
            e={parts:[{g:BGU.mergeGeometries(gs,false),m:mat('#3e2c28',{roughness:.9})}],list:[]}}
          else if(k>2){/* fallen petals: small diamonds tilted 6 to 20 degrees, their lowest corner 1.2 mm above the ground, none touching another; under a tree
               in a ring round its trunk (out to .11), on the walk over a stretch .24 long and .1 wide */
            const n=k===3?12:9,ps=[];for(let t=0;ps.length<n&&t<500;t++){const a=r()*6.28,d=.032+Math.sqrt(r())*.07,p=k===3?[Math.cos(a)*d,Math.sin(a)*d]:[(r()-.5)*.22,(r()-.5)*.09];
              if(ps.every(o=>Math.hypot(o[0]-p[0],o[1]-p[1])>.017))ps.push(p)}
            const gs=ps.map(([x,z])=>{const b=r()*6.28,g=new THREE.PlaneGeometry(.0055,.0055).rotateZ(.785).scale(1.5,1,1).rotateX(-Math.PI/2).rotateY(r()*6.28)
                .applyQuaternion(new THREE.Quaternion().setFromAxisAngle(new V(Math.cos(b),0,Math.sin(b)),.1+r()*.25));g.computeBoundingBox();return g.translate(x,.0012-g.boundingBox.min.y,z)});
            e={parts:[{g:BGU.mergeGeometries(gs,false),m:mat('#ffffff',{roughness:.85})}],list:[],cl:[]}}
          else{/* the crown: one cloud of blossom, a sphere pushed out by 40 soft bulges, flatter beneath. Each corner gets a grey shade, so the tree's own colour (its instance colour) is only darkened, never changed: darker in the
               hollows between bulges, deep inside and beneath, lighter on top; the material freckles it with single flowers (bloom) */
            let g=new THREE.IcosahedronGeometry(1,6);g.deleteAttribute('normal');g.deleteAttribute('uv');g=BGU.mergeVertices(g);
            const B=[];for(let i=0;i<40;i++){const y=r()*1.75-.8,h=Math.sqrt(1-y*y),a=r()*6.28;B.push([Math.cos(a)*h,y,Math.sin(a)*h,.014+r()*.024,.24+r()*.14])}
            const Pp=g.attributes.position,cl=[],lop=1+(r()-.5)*.12;
            for(let v=0;v<Pp.count;v++){const x=Pp.getX(v),y=Pp.getY(v),z=Pp.getZ(v);let b=0;for(const[bx,by,bz,am,w]of B){const c=x*bx+y*by+z*bz;if(c>.6){const a=Math.acos(Math.min(1,c));b+=am*Math.exp(-a*a/(w*w))}}
              let X=x*(RX*.82*lop+b),Z=z*(RX*.82+b);const h=Math.hypot(X,Z);if(h>.19){X*=.19/h;Z*=.19/h}
              Pp.setXYZ(v,X,CY+y*(RY*.82*(y<0?.8:1)+b),Z);const s=(.68+.32*Math.min(1,b/.03))*(.8+.2*(y*.5+.5))*(.95+.05*hs(v,k,7));cl.push(s,s,s)}
            g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));g.computeVertexNormals();
            /* bloom: in the crown's own space, a 3-d cell pattern ~1 cm across (the nearest of 8 jittered points): each cell one flower, light at its heart, a
               shadow between flowers; it fades to its mean where cells shrink under two pixels, so it never shimmers far away */
            const m=new THREE.MeshStandardMaterial({color:'#ffffff',vertexColors:true,roughness:.85,metalness:0,emissive:'#1e1416'});m.customProgramCacheKey=()=>'momoBloom';
            m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vBl;').replace('#include <begin_vertex>','#include <begin_vertex>\nvBl=position;');
              sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vBl;\nvec3 bhs(vec3 p){p=fract(p*vec3(.1031,.103,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}')
                .replace('#include <color_fragment>',`#include <color_fragment>
              {vec3 p=vBl*95.,i=floor(p),f=fract(p),o=step(.5,f)-1.;float d=9.,h=0.;
                for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++){vec3 g=o+vec3(a,b,c),j=bhs(i+g);float e=length(g+j-f);if(e<d){d=e;h=j.x;}}
                float k=1.-smoothstep(.35,1.,length(fwidth(p)));diffuseColor.rgb*=mix(.93,(.83+.2*smoothstep(.7,.2,d))*(.95+.07*h),k);}`)};
            e={parts:[{g,m}],list:[],cl:[]}}
          FLI.set(key,e);return e},
        F=T.lay.all.filter(c=>c.fld),ox=x0-cc.i,oz=z0-cc.j,I=F.map(c=>c.i),J=F.map(c=>c.j),ax=Math.max(...I)-Math.min(...I)>=Math.max(...J)-Math.min(...J),
        /* s along the walk, t across it, in this cell's own coordinates */
        pc=ax?(Math.min(...J)+Math.max(...J))/2+oz-z0:(Math.min(...I)+Math.max(...I))/2+ox-x0,[sl,sh,tl,th]=ax?[xl,xh,zl,zh]:[zl,zh,xl,xh],
        lo=v=>v>-.5?v+RC:-.5,hi=v=>v<.5?v-RC:.5,s0=ax?x0:z0,
        /* a trunk stays 3 cm off a cell's side, so its foot never meets the face between two cells' ground */
        cl=(v,l,h)=>Math.min(h<.5?h-RC:.47,Math.max(l>-.5?l+RC:-.47,v)),
        /* the colour of the tree in row k (0 by the walk) on side sd at place a along it: a smooth noise over the rows, seeded by the town, is 紅 where low,
           桃 where high and 白 on the band between, so neighbours mostly share a colour; twice over, a tree none of whose neighbours (those of the six round
           it that stand in the field, has) shares its colour takes their commonest one, so no tree stands alone in a drift of another colour. P is 紅, 桃, 白;
           紅:白:桃 about 4:2:3 over many towns */
        rS=(a,k)=>a*SP+(k%2)*SP/2,
        vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=(x-i)*(x-i)*(3-2*(x-i)),v=(y-j)*(y-j)*(3-2*(y-j)),h=(a,b)=>hs(a,b,T.seed|0);return(h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v},
        raw=(sd,k,a)=>{const x=rS(a,k),y=sd*(.26+k*SP),n=vn(x/1.2,y/1.2)*.8+vn(x/.55+17,y/.55+5)*.2;return n<.472?0:n<.586?2:1},
        FS=new Set(F.map(c=>c.i+','+c.j)),isF=(i,j)=>FS.has(i+','+j),pw=pc+(ax?z0:x0),
        has=(sd,k,a)=>{if(k<0||k>8)return false;const S=rS(a,k),U=pw+sd*(.26+k*SP),X=ax?S:U,Z=ax?U:S,i=Math.round(X-ox),j=Math.round(Z-oz);if(!isF(i,j))return false;
          const in1=(v,m,p)=>v>=(m?-.5:RC-.36)&&v<(p?.5:.36-RC);return in1(X-i-ox,isF(i-1,j),isF(i+1,j))&&in1(Z-j-oz,isF(i,j-1),isF(i,j+1))},
        fix=(f,sd,k,a)=>{const c=f(sd,k,a),m=[0,0,0];let n=0;for(const[dk,da]of[[0,-1],[0,1],[-1,0],[1,0],[-1,k%2?1:-1],[1,k%2?1:-1]]){if(!has(sd,k+dk,a+da))continue;n++;const o=f(sd,k+dk,a+da);if(o===c)return c;m[o]++}
          return n?m.indexOf(Math.max(...m)):c},
        col1=(sd,k,a)=>fix(raw,sd,k,a),col=(sd,k,a)=>fix(col1,sd,k,a),
        tint=i=>new THREE.Color(P[i]).lerp(new THREE.Color('#ffffff'),q()*.05),one=new V(1,1,1),Q=y=>new THREE.Quaternion().setFromAxisAngle(new V(0,1,0),y);
      /* the walk: a gravel strip 6 mm proud of the lawn, this cell's part of it, with petals fallen from the trees beside it */
      {const a=Math.max(tl,pc-PW),b=Math.min(th,pc+PW);if(b>a){const w=sh-sl,d=b-a,u=(sl+sh)/2,v=(a+b)/2;ax?box(w,.006,d,x0+u,ty,z0+v,'#d6c9ad',{},0,false):box(d,.006,w,x0+v,ty,z0+u,'#d6c9ad',{},0,false);
        if(a<=pc-.06&&b>=pc+.06)for(let i=Math.ceil((s0+sl)/SP)-1;i*SP<s0+sh+SP;i++){const s=rS(i,0)+SP/4-s0;if(s-.12<sl||s+.12>sh)continue;
          E(4).list.push(new THREE.Matrix4().compose(new V(x0+(ax?s:pc),ty+.006,z0+(ax?pc:s)),Q(ax?0:Math.PI/2),one));E(4).cl.push(tint(col(i%2?1:-1,0,i)))}}}
      for(const sd of [-1,1])for(let k=0;k<9;k++){const t=pc+sd*(.26+k*SP);if(t<lo(tl)||t>=hi(th))continue;
        for(let a=Math.ceil((s0+sl)/SP)-1;a*SP<s0+sh+SP;a++){const s=rS(a,k)-s0;if(s<lo(sl)||s>=hi(sh))continue;
          const ss=cl(s+(q()-.5)*.05,sl,sh),tt=cl(t+(q()-.5)*.05,tl,th),m=new THREE.Matrix4().compose(new V(x0+(ax?ss:tt),ty,z0+(ax?tt:ss)),Q(q()*6.28),new V().setScalar(.88+q()*.24)),
            c=tint(col(sd,k,a)),e=E(q()<.5?0:1);
          e.list.push(m);e.cl.push(c);E(2).list.push(m.clone());
          /* its petals: within its own cell and off the walk, else none */
          const ps=Math.min(.385,Math.max(-.385,ss)),pt=Math.min(.385,Math.max(-.385,tt));
          if(sd*(pt-pc)>=.185){E(3).list.push(new THREE.Matrix4().compose(new V(x0+(ax?ps:pt),ty,z0+(ax?pt:ps)),Q(q()*6.28),one));E(3).cl.push(c)}}}}
"""

# ---- variants 10 and 11: variant 8's 花桃の里 with tidy dome crowns, each tree on its own ----
CROWN10 = r"""          else{/* the crown: a tidy dome of blossom, a ball a little wider than tall and flatter beneath, gently uneven (six broad, low swells; the two crowns
               differ only in these). Each corner gets a grey shade, so the tree's own colour (its instance colour) is only darkened, never changed: lighter on
               top, darker towards and under its rim, so neighbouring crowns keep a darker seam between them; the material freckles it with single flowers (bloom) */
            let g=new THREE.IcosahedronGeometry(1,5);g.deleteAttribute('normal');g.deleteAttribute('uv');g=BGU.mergeVertices(g);
            const B=[];for(let i=0;i<6;i++){const y=r()*1.4-.4,h=Math.sqrt(1-y*y),a=i*1.05+r()*.6;B.push([Math.cos(a)*h,y,Math.sin(a)*h,.004+r()*.005,.7+r()*.3])}
            const Pp=g.attributes.position,cl=[];
            for(let v=0;v<Pp.count;v++){const x=Pp.getX(v),y=Pp.getY(v),z=Pp.getZ(v);let b=0;for(const[bx,by,bz,am,w]of B){const a=Math.acos(Math.max(-1,Math.min(1,x*bx+y*by+z*bz)));b+=am*Math.exp(-a*a/(w*w))}
              Pp.setXYZ(v,x*(RX+b),CY+y*(RY*(y<0?.7:1)+b),z*(RX+b));const u=Math.min(1,Math.max(0,(y+.55)/1.1)),s=(.5+.5*u*u*(3-2*u))*(.95+.05*hs(v,k,7));cl.push(s,s,s)}
"""


def _field10(s):
    """variant 8's field with variant 10's trees: a tidy dome crown (CROWN10) .23 wide on a longer trunk, a gap or a darker seam to each neighbour"""
    i, j = s.index("          else{/* the crown"), s.index("            g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));g.computeVertexNormals();")
    s = s[:i] + CROWN10 + s[j:]
    for a, b in [
        ("""(well under a house's eaves, a little over
       half the town's other trees) in staggered rows""", """(well under a house's eaves, a little over
       half the town's other trees), each a tidy dome of blossom .23 across on a bare trunk, in staggered rows"""),
        ("crowns touching\n       and reaching over the walk's edges;", "each crown\n       apart from its neighbours by a small gap or a darker seam;"),
        ("Its crown is a dense cloud of blossom, freckled flower by flower, the tips of a few thin dark shoots showing at its edges;",
         "Its crown is freckled flower by flower, a few thin dark shoots showing under its rim;"),
        ("RX=.155,RY=.135,CY=.27,", "RX=.115,RY=.09,CY=.3,"),
        ("key='momoH|'", "key='momoD|'"),
        ("five thin dark shoots from its top out through the crown's lower side", "five thin dark shoots from high on it out through the crown's lower side"),
        ("new THREE.CylinderGeometry(.015,.022,.195,6,1,true).translate(0,.0945,0)", "new THREE.CylinderGeometry(.014,.02,.255,6,1,true).translate(0,.1245,0)"),
        ("const o=new V(0,.18,0)", "const o=new V(0,.25,0)"),
        ("ss=cl(s+(q()-.5)*.05,sl,sh),tt=cl(t+(q()-.5)*.05,tl,th)", "ss=cl(s+(q()-.5)*.024,sl,sh),tt=cl(t+(q()-.5)*.024,tl,th)"),
        ("Q(q()*6.28),new V().setScalar(.88+q()*.24))", "Q(q()*6.28).multiply(new THREE.Quaternion().setFromAxisAngle(new V(1,0,0),(q()-.5)*.06)),(h=>new V(h,.92+q()*.14,h))(.92+q()*.12))"),
    ]:
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    return s


FIELD10 = _field10(FIELD8)

# ---- variants 12 and 13: 花桃の里, trees that branch low into limbs under a crown of blossom clusters ----
E12 = r"""        /* tree shape i (0, 1, 2), from its own seed, at the origin: a short trunk that splits at hip height (Y0) into three or four limbs rising out at 55 to 65
           degrees; a large cluster of blossom at each limb's end, a smaller one between each two limbs on a side shoot, and one or two over the middle on a
           leader, so the crown is a thick mound of clusters, rounded to vase-shaped; the side clusters sit nearly as high as the end ones, so no lobe hangs
           below the mound, and the limbs show only beneath it. Every limb and shoot ends inside a cluster. limbs: [from, to, radius]; clusters: [centre, radius] */
        TS=i=>{const r=rng(i*977+5),n=i===1?4:3,a0=r()*6.28,A=new V(0,Y0-.012,0),L=[],C=[];
          for(let l=0;l<n;l++){const a=a0+l*6.283/n+(r()-.5)*.4,el=1.04+r()*.13,len=.14+r()*.02,o=new V(Math.cos(a),0,Math.sin(a)),d=o.clone().multiplyScalar(Math.cos(el)).setY(Math.sin(el)),
              B=A.clone().addScaledVector(d,len),sa=a+3.1416/n,S=A.clone().addScaledVector(d,len*.45),M=new V(Math.cos(sa)*.058,.205+r()*.02,Math.sin(sa)*.058),R=.07+r()*.006,P=B.clone().add(new V(0,.03,0));
            L.push([A,B,.0105],[S,M,.0062]);C.push([P,R],[M,.06+r()*.006])}
          const tp=[];for(let t=0;t<(i===2?2:1);t++){const a=a0+.9+t*3.1,o=i===2?.03:.01;tp.push(new V(Math.cos(a)*o,.27+r()*.015-(i===2?.01:0),Math.sin(a)*o))}
          tp.forEach(p=>C.push([p,(i===2?.068:.078)+r()*.006]));L.push([A,tp.reduce((s,p)=>s.add(p),new V()).divideScalar(tp.length),.008]);return{L,C}},
        /* a tapering rod from a to b, its foot r0 across */
        rod=(a,b,r0,r1,sg)=>{const d=b.clone().sub(a),l=d.length();return new THREE.CylinderGeometry(r1,r0,l,sg,1,true).translate(0,l/2,0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new V(0,1,0),d.normalize())).translate(a.x,a.y,a.z)},
        /* crown shape k (0-2), the wood of shape k-5 (5-7), petals under a tree (3) or on the walk (4), each at the origin */
        E=k=>{const key='momoV|'+k;let e=FLI.get(key);if(e)return e;const r=rng(k*131+11);
          if(k>4){/* the trunk (its foot 3 mm into the lawn, closed on top), the limbs and side shoots */
            const{L}=TS(k-5),gs=[new THREE.CylinderGeometry(.016,.022,Y0+.003,7,1,false).translate(0,(Y0-.003)/2,0)];
            for(const[a,b,w]of L)gs.push(rod(a,b,w,w*.55,5));
            e={parts:[{g:BGU.mergeGeometries(gs,false),m:mat('#3e2c28',{roughness:.9})}],list:[]}}
          else if(k>2){PETALS}
          else{/* the crown: the clusters, each a ball pushed out into nine soft lobes of blossom and a little flatter beneath, with what lies inside another
               cluster's own lobed surface left out (ins: the clusters a point lies in, the point taken back through each one's flattening and set against its
               mean radius that way, less 1% for the facets; a triangle goes only when one cluster holds all three of its corners), so the clusters
               always close on each other and the crown is one closed mass. Each corner gets a grey shade, so the tree's own colour (its instance colour)
               is only darkened, never changed: lighter on top and outside, darker in the creases where clusters meet and towards the crown's underside; the material freckles it with single flowers (bloom) */
            const{C}=TS(k),gs=[],y0=Y0+.03,y1=.37,p=new V(),u=new V(),
              BS=C.map(()=>{const B=[];for(let b=0;b<9;b++){const y=r()*1.6-.6,h=Math.sqrt(1-y*y),a=r()*6.28;B.push([Math.cos(a)*h,y,Math.sin(a)*h,.08+r()*.1])}return B}),
              lob=(B,x,y,z)=>{let b=0;for(const[bx,by,bz,am]of B){const a=Math.acos(Math.max(-1,Math.min(1,x*bx+y*by+z*bz)));b+=am*Math.exp(-a*a/.09)}return b},
              ins=(p,j)=>C.reduce((m,[c,R],i)=>{if(i===j)return m;u.subVectors(p,c);u.y/=u.y<0?.72:.92;const l=u.length();u.divideScalar(l);return l<R*(.9+lob(BS[i],u.x,u.y,u.z))*.99?m|1<<i:m},0);
            C.forEach(([c,R],j)=>{let g=new THREE.IcosahedronGeometry(1,3);g.deleteAttribute('normal');g.deleteAttribute('uv');g=BGU.mergeVertices(g);
              const Pp=g.attributes.position,cl=[],inn=[];
              for(let v=0;v<Pp.count;v++){const x=Pp.getX(v),y=Pp.getY(v),z=Pp.getZ(v);
                const f=R*(.9+lob(BS[j],x,y,z)+(hs(v,j,k)-.5)*.05);p.set(c.x+x*f,c.y+y*f*(y<0?.72:.92),c.z+z*f);Pp.setXYZ(v,p.x,p.y,p.z);inn.push(ins(p,j));
                let o=1;for(const[c2,R2]of C)if(c2!==c){const d=p.distanceTo(c2)/R2;o=Math.min(o,.74+.26*Math.min(1,Math.max(0,(d-.95)/.5)))}
                const h=Math.min(1,Math.max(0,(p.y-y0)/(y1-y0))),s=o*(.78+.22*(y*.5+.5))*(.7+.3*h)*(.94+.06*Math.hypot(p.x,p.z)/.13);cl.push(s,s,s)}
              const ix=g.index.array,ni=[];for(let t=0;t<ix.length;t+=3)if(!(inn[ix[t]]&inn[ix[t+1]]&inn[ix[t+2]]))ni.push(ix[t],ix[t+1],ix[t+2]);g.setIndex(ni);
              g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));g.computeVertexNormals();gs.push(g)});
            const g=BGU.mergeGeometries(gs,false);
BLOOM
"""


def _field12(s):
    """variant 8's field with variant 12's trees (E12, its petals and bloom kept), spaced and varied as in variant 10"""
    i, j = s.index("        /* crown k (0, 1), trunk and shoots (2)"), s.index("        F=T.lay.all.filter")
    old = s[i:j]
    pet = old[old.index("          else if(k>2){") + len("          else if(k>2){"):old.index("          else{/* the crown")]
    s = s[:i] + E12.replace("PETALS}\n", pet).replace("BLOOM\n", old[old.index("            /* bloom:"):]) + s[j:]
    for a, b in [
        ("""(well under a house's eaves, a little over
       half the town's other trees) in staggered rows""", """(well under a house's eaves, a little over
       half the town's other trees), each a short trunk splitting low into limbs under a thick mound of blossom clusters, in staggered rows"""),
        ("crowns touching\n       and reaching over the walk's edges;", "each crown\n       apart from its neighbours by a small gap or a darker seam;"),
        ("Its crown is a dense cloud of blossom, freckled flower by flower, the tips of a few thin dark shoots showing at its edges;",
         "Its crown is freckled flower by flower, its limbs showing only beneath it;"),
        ("a crown (one of two shapes, tinted per tree), its trunk and shoots, and its petals", "a crown (one of three shapes, tinted per tree), the wood of that shape, and its petals"),
        ("RX=.155,RY=.135,CY=.27,", "Y0=.075,"),
        ("ss=cl(s+(q()-.5)*.05,sl,sh),tt=cl(t+(q()-.5)*.05,tl,th)", "ss=cl(s+(q()-.5)*.024,sl,sh),tt=cl(t+(q()-.5)*.024,tl,th)"),
        ("Q(q()*6.28),new V().setScalar(.88+q()*.24))", "Q(q()*6.28).multiply(new THREE.Quaternion().setFromAxisAngle(new V(1,0,0),(q()-.5)*.06)),(h=>new V(h,.92+q()*.14,h))(.92+q()*.1))"),
        ("c=tint(col(sd,k,a)),e=E(q()<.5?0:1);\n          e.list.push(m);e.cl.push(c);E(2).list.push(m.clone());",
         "c=tint(col(sd,k,a)),f=Math.floor(q()*3),e=E(f);\n          e.list.push(m);e.cl.push(c);E(5+f).list.push(m.clone());"),
    ]:
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    return s


FIELD12 = _field12(FIELD8)

VARIANTS = {
    1: dict(name='桃の花（大きく）', ref='果樹の桃（白鳳など）の花: 一重5弁・基部が濃い桃色・長い雄しべ・赤い萼・開花と同時に細い若葉',
            colors="momo:['#f27aa6','#f590b6','#ea6496']", block=MOMO1, field=FIELD1, sprig=True),
    2: dict(name='花桃（照手・源平）', ref='花桃の照手桃・照手紅・照手白（ほうき立性）と源平桃（咲き分け）、月川温泉 花桃の里',
            colors="momo:['#f06a9a','#d8245a','#ffffff']", block=MOMO2, field=FIELD2, sprig=False),
    3: dict(name='花桃の花畑だけ', ref='月川温泉・昼神の花桃の里: 花桃は畑一面の株の列として見る。区画には桃を植えない',
            colors="momo:['#f06a9a','#d8245a','#ffffff']", block=MOMO2, field=FIELD2, sprig=False, plots=False),
    4: dict(name='花桃の里（月川温泉郷）', ref='月川温泉郷・昼神の花桃の里: 丸く大きな樹冠が花で埋まる木（紅・桃・白、源平）が道の両側に並び、樹冠がつながる',
            colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD4, hook=HOOK4, sprig=False, plots=False),
    5: dict(name='花桃の里・区画は緑だけ', ref='4と同じ花桃の里。区画には何も植えない（芝生のまま）',
            colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD4, hook=HOOK4, sprig=False, plots='lawn'),
    8: dict(name='花桃の里（一本一色）', ref='月川温泉郷の花桃: 一本の木は一色（紅・桃・白）、同じ色の木がまとまって並び、白は濃い桃色の間に。細い枝に小さな八重の花が雲のように密につく',
            colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD8, hook=HOOK4, sprig=False, plots=False),
    9: dict(name='花桃の里（一本一色）・区画は緑だけ', ref='8と同じ花桃の里。区画には何も植えない（芝生のまま）',
            colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD8, hook=HOOK4, sprig=False, plots='lawn'),
    10: dict(name='花桃の里（丸い樹冠）', ref='月川温泉郷の花桃: 手入れされた木の丸くまとまった樹冠（横に少し広いドーム形）が一本ずつ並ぶ。一本一色、同じ色がまとまる',
             colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD10, hook=HOOK4, sprig=False, plots=False),
    11: dict(name='花桃の里（丸い樹冠）・区画は緑だけ', ref='10と同じ花桃の里。区画には何も植えない（芝生のまま）',
             colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD10, hook=HOOK4, sprig=False, plots='lawn'),
    12: dict(name='花桃の里（株立ちの木）', ref='月川温泉郷の花桃: 低い位置で3〜4本の太い枝に分かれ、枝に沿って花の房が重なり、こんもりした丸〜杯形の樹冠になる。一本一色、同じ色がまとまる',
             colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block=None, field=FIELD12, hook=HOOK4, sprig=False),
    13: dict(name='花桃の里（株立ちの木）・区画は緑だけ', ref='12と同じ花桃の里。区画には何も植えない（芝生のまま）',
             colors="momo:['#d8336b','#f28bb3','#fbf3f5']", block='', field=FIELD12, hook=HOOK4, sprig=False, plots='lawn'),
}

A_COL = "momo:['#ff9ec4','#ffb8d4']"
A_SIG = "function flowerK(k,x,y,z,sd){const q=rng(sd),"
A_FLD = "    function fieldRows(x0,ty,z0,fk,sd,cc){"
A_FLD2 = "const P=FLC[fk]||['#ff8fb1'],q=rng(sd*5+1),np=/^(sun|cosmos|nano|daisy)$/.test(fk)?8:fk==='white'?6:5;\n"


def edits(v):
    V = VARIANTS[v]
    E = [(A_COL, V['colors'])]
    if V['block'] is not None:  # variant 12 leaves the plots to fix_plots.py (variant 5 removes flowerK, so OLD_BLOCK is gone)
        E.append((OLD_BLOCK, V['block'] + UME_BLOCK))
    E += [(A_FLD, V['field'] + A_FLD),
         (A_FLD2, A_FLD2 + V.get('hook', "      if(fk==='momo'){momoField(x0,ty,z0,xl,xh,zl,zh,q);return}\n"))]
    if V.get('plots') is False:
        E += [(A_FLK, FLK3), (A_THIN, THIN3)]
    elif V.get('plots') == 'lawn':
        E.append((A_FLW, FLW5))
    if V['sprig']:
        E.append((A_SIG, "function flowerK(k,x,y,z,sd,part){const q=rng(sd),"))
    return E


def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
    for a, b in edits(v):
        t = t.replace(a, b)
    return t


PLAIN_VARIANTS = (12, 13)


def plain(t):
    """--plain (later_list 176, 「つぶつぶの表面の質感の表現が嫌い」), for variants 12 and 13: the crown keeps its shape and its vertex-colour shading
    (darker in the creases and beneath), but its material no longer freckles it flower by flower: the bloom shader goes, with its cache key and the
    comments that describe it, and the crown takes a plain smooth-shaded material from mat(). Every replaced string must occur exactly once."""
    mo = "            /* bloom: in the crown's own space"
    a, b = t.find(mo), t.find("            e={parts:[{g,m}],list:[],cl:[]}}", t.find(mo))
    if t.count(mo) != 1 or b < 0:
        raise SystemExit('--plain: the bloom block is not there exactly once')
    t = t[:a] + "            const m=mat('#ffffff',{vertexColors:true,flatShading:false,emissive:'#1e1416'});\n" + t[b:]
    for o, n in (("Its crown is freckled flower by flower, its limbs showing only beneath it;", "Its limbs show only beneath its crown;"),
                 ("towards the crown's underside; the material freckles it with single flowers (bloom) */", "towards the crown's underside */")):
        if t.count(o) != 1:
            raise SystemExit('--plain: found %d times (need exactly 1): %r' % (t.count(o), o))
        t = t.replace(o, n)
    if any(s in t for s in ('momoBloom', 'vBl', 'freckle')):
        raise SystemExit('--plain: something of the bloom is left')
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--check', action='store_true', help='only verify every anchor occurs exactly once (every variant if --variant is omitted); writes nothing')
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--plain', action='store_true', help='variant 12/13 only: smooth crowns, no freckled bloom (later_list 176)')
    a = ap.parse_args()
    if a.plain and a.variant not in PLAIN_VARIANTS:
        raise SystemExit('--plain needs --variant 12 or 13')
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in ([a.variant] if a.variant else sorted(VARIANTS)):
            r = apply(t, v)
            if a.plain: plain(r)
            print('check ok: variant %d (%s), %d anchors each exactly once in %s' % (v, VARIANTS[v]['name'], len(edits(v)), a.src))
        return
    if not a.variant or not a.out:
        raise SystemExit('need --variant N and -o OUT (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app (%s): write a copy' % MAIN)
    out = apply(t, a.variant)
    if a.plain: out = plain(out)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('wrote %s (variant %d: %s)' % (a.out, a.variant, VARIANTS[a.variant]['name']))


if __name__ == '__main__':
    main()
