        /* [pitch] the lime lines (石灰の白線) of a junior football pitch (少年サッカー・8人制) on the yard: touchlines and goal lines (the goals stand on them), the halfway line, the centre circle and spot,
           penalty and goal areas, penalty spots and arcs, corner arcs__TRACKDOC__; drawn on one see-through sheet just above the earth, not in snow (the snow covers them, as it covered the old lines) */
        if(!winter){const TR=__TRACK__,X0=TR?-.95:-.66,X1=-X0,ZA=TR?-.12:.1,ZB=TR?.92:.74,PX=800,c=document.createElement('canvas');c.width=Math.round((X1-X0)*PX);c.height=Math.round((ZB-ZA)*PX);
          const t=c.getContext('2d'),X=x=>(x-X0)*PX,Z=z=>(z-ZA)*PX,LW=.012*PX,ZC=.42,HL=.29,L=.62;
          t.strokeStyle=t.fillStyle='rgba(251,250,245,.95)';t.lineWidth=LW;
          const rect=(x0,z0,x1,z1)=>t.strokeRect(X(x0),Z(z0),(x1-x0)*PX,(z1-z0)*PX),arc=(x,z,r,a0,a1)=>{t.beginPath();t.arc(X(x),Z(z),r*PX,a0,a1);t.stroke()},dot=(x,z)=>{t.beginPath();t.arc(X(x),Z(z),.008*PX,0,7);t.fill()};
          if(TR)[.5,.46,.42].forEach(r=>{const s=.41,zc=.4;t.beginPath();t.moveTo(X(-s),Z(zc-r));t.lineTo(X(s),Z(zc-r));t.arc(X(s),Z(zc),r*PX,-Math.PI/2,Math.PI/2);t.lineTo(X(-s),Z(zc+r));t.arc(X(-s),Z(zc),r*PX,Math.PI/2,Math.PI*1.5);t.stroke()});
          rect(-L,ZC-HL,L,ZC+HL);t.beginPath();t.moveTo(X(0),Z(ZC-HL));t.lineTo(X(0),Z(ZC+HL));t.stroke();arc(0,ZC,.085,0,7);dot(0,ZC);
          [-1,1].forEach(s=>{const gl=s*L;rect(Math.min(gl,gl-s*.15),ZC-.2,Math.max(gl,gl-s*.15),ZC+.2);rect(Math.min(gl,gl-s*.055),ZC-.15,Math.max(gl,gl-s*.055),ZC+.15);
            const px=gl-s*.11,a=Math.acos(.04/.085);dot(px,ZC);arc(px,ZC,.085,s>0?Math.PI-a:-a,s>0?Math.PI+a:a);
            t.save();t.beginPath();t.rect(X(-L),Z(ZC-HL),2*L*PX,2*HL*PX);t.clip();[ZC-HL,ZC+HL].forEach(z=>arc(gl,z,.02,0,7));t.restore()});
          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
          const lm=new THREE.Mesh(new THREE.PlaneGeometry(X1-X0,ZB-ZA).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({map:tx,transparent:true,depthWrite:false,roughness:.95,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2}));
          lm.position.set((X0+X1)/2,.0235,(ZA+ZB)/2);lm.receiveShadow=true;g.add(lm)}
