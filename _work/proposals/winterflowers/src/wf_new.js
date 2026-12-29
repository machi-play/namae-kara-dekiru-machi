    /* [winterflowers] the one 一面 field in winter, when its flower is not one the name gives that blooms now (a name's own 椿 or 梅 keeps its field):
       1 水仙郷 (越前海岸・爪木崎): clumps of Japanese daffodils, upright blue-green leaves and nodding white flowers with a yellow cup, all over the snow;
       2 雪の下で休む花畑 (ファーム富田の冬の畝): the planted rows lie under snow as low white ridges, the dry stems and seed heads of last season poking out along them
         and straw from the mulch (敷き藁) showing in the furrows;
       3 早咲きの菜の花 (吾妻山公園・房総): rapeseed in early bloom coming up through thin snow, rosettes of steep leaves under clusters of yellow buds.
       Every plant is an instance of a few templates (FLI), one geometry at every distance; leaves, petals and buds stand steep enough that the town's snow does not whiten them,
       while what faces the sky (seed heads, ridge tops) takes it like everything else. Own random stream per cell, so the layout and the rest of the town are unchanged */
    function wfOn(){return winter/*@on*/&&wfRest(T)}
    function winterField(x0,ty,z0,sd,cc){/* the field runs on into a neighbouring field plot on its own level, and stops short of anything else (a drop or a rise included) */const FE=(c,a,b)=>{const n=C[c.i+a]?.[c.j+b];return n&&n.fld&&topY(n)===topY(c)?.5:.36},xl=-FE(cc,-1,0),xh=FE(cc,1,0),zl=-FE(cc,0,-1),zh=FE(cc,0,1),q=rng(sd*7+11),V3=THREE.Vector3,/*@wfv*/
        tpl=(k,mk)=>{let e=FLI.get(k);if(e)return e;const P=new Map(),add=(g,c,o={})=>{const kk=c+JSON.stringify(o);if(!P.has(kk))P.set(kk,{m:mat(c,o),g:[]});P.get(kk).g.push(clean(g))};mk(add);
          e={parts:[...P.values()].map(p=>({m:p.m,g:BGU.mergeGeometries(p.g,false)})),list:[]};FLI.set(k,e);return e},
        put1=(e,x,y,z,ry,s)=>e.list.push(new THREE.Matrix4().compose(new V3(x,y,z),new THREE.Quaternion().setFromAxisAngle(new V3(0,1,0),ry),new V3(s,s,s))),
        /* a strap: a tapered blade from (0,0,0) up to height L, width w at its foot, w*tp at its tip, leaning by lean toward yaw a */
        strap=(L,w,tp,lean,a)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-w/2,0,0,w/2,0,0,w*tp/2,L,0,-w/2,0,0,w*tp/2,L,0,-w*tp/2,L,0],3));
          g.computeVertexNormals();g.rotateZ(lean);g.rotateY(a);return g},
        rod=(r,L,lean,a,n=3)=>new THREE.CylinderGeometry(r*.8,r,L,n,1).translate(0,L/2-.006,0).rotateZ(lean).rotateY(a),
        grid=(sp,f)=>{for(let u=xl+sp/2;u<xh-sp*.2;u+=sp)for(let v=zl+sp/2;v<zh-sp*.2;v+=sp){const x=Math.min(xh-.03,Math.max(xl+.03,u+(q()-.5)*sp*.8)),z=Math.min(zh-.03,Math.max(zl+.03,v+(q()-.5)*sp*.8));f(x0+x,z0+z)}};
      /*@1*/{/* 水仙: three clump templates; six leaves and two scapes each, every scape topped by three nodding flowers (a six-pointed white star round a yellow cup) */
        const E=[0,1,2].map(t=>tpl('wf1|'+t,add=>{const r=rng(t*131+7),LF='#5e8c70',DS={side:THREE.DoubleSide};
          for(let i=0;i<6;i++){const a=i/6*Math.PI*2+r()*.5;add(strap(.11+r()*.05,.013,.25,.12+r()*.2,a),LF,DS)}
          for(let s=0;s<2;s++){const a=s*Math.PI+r()*1.2,lean=.08+r()*.1,H=.13+r()*.04+s*.015,tx=-Math.sin(lean)*H*Math.cos(a),tz=Math.sin(lean)*H*Math.sin(a);add(rod(.0028,H+.006,lean,a),'#6a9a64');
            for(let f=0;f<3;f++){const fa=a+f*2.1+r()*.4,o=new THREE.Object3D();o.position.set(tx+Math.cos(fa)*.007,H*Math.cos(lean)-.002,tz-Math.sin(fa)*.007);o.rotation.set(0,fa,0);o.rotateZ(-1.15-r()*.2);o.updateMatrix();
              const st=new THREE.CircleGeometry(.017,12);{const p=st.attributes.position;for(let k=1;k<p.count;k++){const ang=Math.atan2(p.getY(k),p.getX(k)),rr=.55+.45*Math.pow(Math.abs(Math.cos(ang*3)),.7);p.setXY(k,p.getX(k)*rr,p.getY(k)*rr)}}
              st.rotateX(-Math.PI/2).translate(0,.004,0).applyMatrix4(o.matrix);add(st,'#fbfaf1',{side:THREE.DoubleSide,flatShading:false,roughness:.7});
              add(new THREE.CylinderGeometry(.0068,.0045,.009,7,1,true).translate(0,.0085,0).applyMatrix4(o.matrix),'#f2b42c',{side:THREE.DoubleSide,flatShading:false,roughness:.6})}}}));
        grid(.135,(x,z)=>put1(E[Math.floor(q()*3)],x,ty,z,q()*6.283,.85+q()*.35));return}/*@1end*/
      /*@2*/{/* the rows run along x on the island's own grid, so they line up from cell to cell: a snow ridge each .2, with last season's dry stems along its crest */
        /* the ridge: a prism one unit long (stretched to the cell), steep flanks in the blue-grey of snow in shade, a flat crown the town's snow lies on */
        const ridge=tpl('wf2|ridge',add=>{const Pz=[[-.065,-.012],[-.048,.022],[-.016,.034],[.016,.034],[.048,.022],[.065,-.012]],a=[];
            for(let i=0;i+1<Pz.length;i++){const [z1,y1]=Pz[i],[z2,y2]=Pz[i+1];a.push(-.5,y1,z1,-.5,y2,z2,.5,y2,z2,-.5,y1,z1,.5,y2,z2,.5,y1,z1)}
            for(let i=1;i+1<Pz.length;i++)[-.5,.5].forEach(x=>{const t=[[x,Pz[0][1],Pz[0][0]],[x,Pz[i][1],Pz[i][0]],[x,Pz[i+1][1],Pz[i+1][0]]];if(x>0)t.reverse();t.forEach(v=>a.push(...v))});
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(a,3));g.computeVertexNormals();add(g,'#cdd6e0',{roughness:.9})}),
          dry=[0,1,2].map(t=>tpl('wf2|dry'+t,add=>{const r=rng(t*71+3);for(let i=0;i<4;i++){const a=i*1.57+r(),lean=.1+r()*.25,L=.045+r()*.035;add(rod(.002,L,lean,a),'#8a7058');
              if(i%2===0)add(new THREE.IcosahedronGeometry(.006,0).scale(1,.8,1).translate(-Math.sin(lean)*L*Math.cos(a),L-.004,Math.sin(lean)*L*Math.sin(a)),'#5c4330')}})),
          straw=tpl('wf2|straw',add=>{const r=rng(5);for(let i=0;i<7;i++){const a=r()*6.283;add(rod(.0024,.026+r()*.014,.3+r()*.3,a,4),i%2?'#cfae6a':'#bf9d58')}});
        /* one ridge runs unbroken along a row through every field plot it fits on that level; it is laid by the plot where the run starts, and where a run ends at a plot edge with more field beyond, it stops a little short */
        const fits=(c,z)=>!!c&&!!c.fld&&topY(c)===ty&&z-.055>=WX(c.j)+.5-FE(c,0,-1)&&z+.055<=WX(c.j)+.5+FE(c,0,1),end=(c,a)=>FE(c,a,0)>.4?.47:.36;
        for(let k=Math.ceil((z0+zl-.1)/.2-1e-6);k<=Math.floor((z0+zh-.1)/.2+1e-6);k++){const z=k*.2+.1;if(!fits(cc,z))continue;
          if(!fits(C[cc.i-1]?.[cc.j],z)){let e=cc;while(fits(C[e.i+1]?.[e.j],z))e=C[e.i+1][e.j];const xa=x0-end(cc,-1),xb=WX(e.i)+.5+end(e,1);
            ridge.list.push(new THREE.Matrix4().compose(new V3((xa+xb)/2,ty,z),new THREE.Quaternion(),new V3(xb-xa,1,1)))}
          for(let u=(fits(C[cc.i-1]?.[cc.j],z)?xl:-end(cc,-1))+.05;u<(fits(C[cc.i+1]?.[cc.j],z)?xh:end(cc,1))-.04;u+=.11+q()*.06)put1(dry[Math.floor(q()*3)],x0+u,ty+.03,z+(q()-.5)*.016,q()*6.283,.85+q()*.4);
          if(z+.1<z0+zh-.02)for(let u=xl+.05;u<xh-.04;u+=.07+q()*.07)put1(straw,x0+u,ty,z+.1+(q()-.5)*.04,q()*6.283,.8+q()*.4)}return}/*@2end*/
      /*@3*/{/* 菜の花: three plant templates; four steep leaves and two or three stems, each topped by a cluster of yellow buds and open flowers */
        const E=[0,1,2].map(t=>tpl('wf3|'+t,add=>{const r=rng(t*53+29),DS={side:THREE.DoubleSide};
        for(let i=0;i<6;i++){const a=i/6*Math.PI*2+r()*.5,g=new THREE.ShapeGeometry(petal('round'),3);g.scale(.06+r()*.02,.034,1).rotateX(-Math.PI/2).rotateZ(.98+r()*.25).rotateY(a);add(g,i%2?'#4f8f4a':'#5b9a50',DS)}
        const n=3+(t%2);for(let s=0;s<n;s++){const a=s/n*Math.PI*2+r(),lean=.15+r()*.2,H=.06+r()*.035,tx=-Math.sin(lean)*H*Math.cos(a),tz=Math.sin(lean)*H*Math.sin(a);add(rod(.0028,H,lean,a),'#6aa24c');
          for(let b=0;b<7;b++){const ba=b*2.4+r(),rr=b?.008+r()*.008:0;add(new THREE.OctahedronGeometry(b<3?.0062:.0075,0).rotateX(b*.9+t*.4+s*.7).rotateY(b*.37)/* each bud tipped and turned its own way, so no two (in one plant or in neighbouring plants) share a face plane */.translate(tx+Math.cos(ba)*rr,H*Math.cos(lean)-(b?.002+r()*.009:0),tz+Math.sin(ba)*rr),b%3?'#ffdd33':'#f2c21b')}}}));
        grid(.115,(x,z)=>put1(E[Math.floor(q()*3)],x,ty,z,q()*6.283,.85+q()*.35))}/*@3end*/}
