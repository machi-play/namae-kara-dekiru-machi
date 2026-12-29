      /* [wintercamellia] the winter bed plants (see wcPlot); a berry is a little octahedron turned its own way, so no two in a cluster share a face plane */
      const berry=(r,px,py,pz,c)=>{home();put(W(new THREE.OctahedronGeometry(r,0).rotateX(q()*3.14).rotateY(q()*3.14).rotateZ(q()*3.14),px,py,pz),c,{flatShading:false,roughness:.5},false)};
      /*@K1*/if(k==='wcAza'){/* a clipped azalea (ツツジ・サツキの刈り込み) in winter leaf: a low dome clipped tight, small dark oval leaves lying close all over it, some bronzed by the cold; the snow lies on the dome's crown between them */
        const R=.085*s,H=.08*s,b=H*.72;put(W(SPH(R*.94,24,12).scale(1,b/(R*.94),1),0,H*.28,0),'#26401f',{roughness:.9},false);
        for(let i=0,n=120;i<n;i++){const th=rot+i*2.39996,ph=Math.acos(1-(i+.5)/n*1.35),sx=Math.sin(ph)*Math.cos(th),sz=Math.sin(ph)*Math.sin(th),py=H*.28+Math.cos(ph)*b*.97;if(py<.012||ph<.5&&i%3)continue;
          leaf(.024*s*(.85+q()*.3),.015*s,-th,.25-ph*.85,sx*R*.9,py,sz*R*.9,{s:'round',c0:'#1a3216',c1:'#2f4c24',cv:i%4?'#3f5a2a':'#6a3a22',gl:1,fold:.2,curl:-.1})}return}/*@Kend*/
      /*@K12*/if(k==='wcNan'){/* nandina (南天): upright canes, a tuft of narrow pointed leaflets reddened by the cold at each tip, and a cluster of red berries hanging from a short stalk under most tufts */
        const n=4+Math.floor(q()*2);for(let i=0;i<n;i++){const a=rot+i*2.4,lean=.06+q()*.14,H=(.15+q()*.08)*s,tx=Math.sin(lean)*H*Math.cos(a),th=H*Math.cos(lean),tz=Math.sin(lean)*H*Math.sin(a);
          const bx=Math.cos(a)*.007,bz=Math.sin(a)*.007;rodL(bx,0,bz,bx+tx,th,bz+tz,.004,'#7a6a44');for(let l=0;l<11;l++){const lv=l<6?0:.035;leaf(.042*s,.013*s,-(a+l*1.7+q()*.3),.15+q()*.4-(l<6?0:.25),bx+tx*(1-lv/H),th-.004-lv,bz+tz*(1-lv/H),{c0:l%2?'#7a2a1c':'#3f5a2c',c1:l%3?'#b0422a':'#5a7a3a',cv:'#c06040',fold:.2})}
          if(i<3){const cx=bx+tx+Math.cos(a)*.016,cy=th-.03,cz=bz+tz+Math.sin(a)*.016;rodL(bx+tx,th-.006,bz+tz,cx,cy+.008,cz,.002,'#6a5a3a');
            for(let b=0;b<14;b++){const ba=b*2.4+q(),rr=b?.006+q()*.007:0;berry(.0072,cx+Math.cos(ba)*rr,cy-(b?q()*.016:0),cz+Math.sin(ba)*rr,b%4?'#d42a1e':'#b81e18')}}}home();return}/*@Kend*/
      /*@K2*/if(k==='wcSen'){/* senryo (千両): a bushy clump of short stems, each crowned by a whorl of broad glossy toothed leaves with the berries in a tight cluster sitting right on top (one template in four the yellow-berried 黄実千両) */
        const n=3+Math.floor(q()*2),BC=sd===3*977+13?['#f2b51e','#e8a010']:['#e0261e','#c81c16'];for(let i=0;i<n;i++){const a=rot+i*6.283/n+q()*.4,lean=.2+q()*.15,H=(.07+q()*.03)*s,tx=Math.sin(lean)*H*Math.cos(a),th=H*Math.cos(lean),tz=Math.sin(lean)*H*Math.sin(a);
          const bx=Math.cos(a)*.006,bz=Math.sin(a)*.006;rodL(bx,0,bz,bx+tx,th,bz+tz,.0035,'#3f6a34');for(let l=0;l<6;l++)leaf(.058*s,.026*s,-(a+l*1.05+q()*.2),.1+q()*.25,bx+tx,th-.003,bz+tz,{c0:'#163a1a',c1:'#28602a',cv:'#4a8a4a',gl:1,fold:.3});
          for(let b=0;b<9;b++){const ba=b*2.4+q(),rr=b?.006+q()*.005:0;berry(.0068,bx+tx+Math.cos(ba)*rr,th+.007+(b?0:.005),bz+tz+Math.sin(ba)*rr,BC[b%2])}}home();return}/*@Kend*/
      /*@K2*/if(k==='wcHab0'||k==='wcHab1'){/* ornamental cabbage (葉牡丹): a flat rosette of broad grey-green frilled leaves opening out to a cupped heart, white (wcHab0) or rose (wcHab1) */
        const IN=k==='wcHab1'?['#9a1f56','#d4588e']:['#e8e8dc','#fbfaf4'],MD=k==='wcHab1'?['#4a5f52','#b0507e']:['#4f7a64','#d8e2d0'];home();
        whorl(7,.05*s,.042*s,.22,{s:'wide',c0:'#1f4a3a',c1:'#3f6f5a',cv:'#8fb0a0',cup:.35,curl:-.1,fold:.15},rot,0,.3,.004);
        whorl(6,.038*s,.034*s,.6,{s:'wide',c0:MD[0],c1:MD[1],cup:.5,curl:-.05},rot+.5,.004,.3,.009);
        whorl(5,.026*s,.024*s,1,{c0:IN[0],c1:IN[1],cup:.8},rot+.2,.002,.3,.014);whorl(4,.016*s,.016*s,1.25,{c0:IN[0],c1:IN[1],cup:1},rot+.9,0,.2,.019);home();return}/*@Kend*/
      /*@K3*/if(k==='wcRose0'){/* a rose cut back for the winter: a knobbly crown at the soil, four or five stout canes pruned to a hand's height, each with a pale cut end, a red bud swelling below it, and a dried hip on one */
        ball(.012*s,0,.004,0,'#5a4030',{roughness:.9},1,.7,1);const n=4+Math.floor(q()*2);
        for(let i=0;i<n;i++){const a=rot+i*6.283/n+(q()-.5)*.5,lean=.25+q()*.2,L=(.06+q()*.04)*s,tx=Math.sin(lean)*L*Math.cos(a),th=.004+Math.cos(lean)*L,tz=Math.sin(lean)*L*Math.sin(a);
          rodL(0,.004,0,tx,th,tz,.0055,i%2?'#4f4a30':'#6a4a32');home();dot(.0034,tx,th,tz,'#c9b89a');dot(.0032,tx*.82+Math.cos(a)*.004,.004+(th-.004)*.82,tz*.82+Math.sin(a)*.004,'#a8323a');
          if(i===1)dot(.0062,tx*.6+Math.cos(a)*.006,.004+(th-.004)*.6,tz*.6+Math.sin(a)*.006,'#b0401e')}home();return}/*@Kend*/
      /*@K3*/if(k==='wcMulch'){/* bark mulch over a resting bed: a low rounded-off sheet of bark chips that dips under the ground at its edge, chips in a few dark browns, a little snow lying on it in soft patches (its own colours: the snow shader leaves it alone) */
        const g=new THREE.PlaneGeometry(.62,.62,26,26).rotateX(-Math.PI/2),p=g.attributes.position,cl=[],BR=['#4a3526','#5a4030','#3e2c20','#634632'],c=new THREE.Color(),o=q()*9,
          nz=(x,z)=>Math.sin(x*9.1+o)*Math.sin(z*7.7+o*.7)+.5*Math.sin((x+z)*13.3+o*1.3)+.3*Math.sin((x-z)*21.1);
        for(let i=0;i<p.count;i++){const px=p.getX(i),pz=p.getZ(i),rr=Math.pow(Math.pow(Math.abs(px)/.29,4)+Math.pow(Math.abs(pz)/.29,4),.25),ins=(1-rr)*.29,n=nz(px,pz);
          p.setY(i,ins<=0?-.006:Math.min(1,ins/.05)*.014+n*.0015);c.set(n>.85&&ins>.03?'#e6eaee':BR[Math.floor(q()*4)]);cl.push(c.r,c.g,c.b)}
        g.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));g.computeVertexNormals();put(W(g,0,0,0),'#ffffff',{vertexColors:true,roughness:.95},false);return}/*@Kend*/
