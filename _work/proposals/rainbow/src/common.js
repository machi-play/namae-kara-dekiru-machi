    /* [rainbow] the rainbow (a day with 虹・七・雨かんむり, daytime only): one soft picture-book look for every placement, painted once into a strip and laid along a half ellipse —
       a faint light inside the bow and the bow itself (violet inside, red outside), soft at both edges (no secondary bow).
       Where it stands is set just before it is drawn (onBeforeRender), so it follows every view: turning, zooming, the still demo and reduced motion alike */
    yield;if(bow){const D0=-2.4,D1=.8,cv=document.createElement('canvas');cv.width=256;cv.height=1;const g2=cv.getContext('2d'),gr=g2.createLinearGradient(0,0,256,0);
      [[-2.4,'255,255,250',0],[-.75,'255,255,248',.16],[-.55,'170,140,240',.5],[-.35,'111,182,242',.78],[-.12,'127,217,139',.8],[.08,'255,228,107',.82],[.26,'255,173,92',.8],[.45,'255,111,111',.72],[.62,'255,111,111',.2],[.8,'255,111,111',0]].forEach(([d,c,a])=>gr.addColorStop((d-D0)/(D1-D0),`rgba(${c},${a})`));
      g2.fillStyle=gr;g2.fillRect(0,0,256,1);const tex=new THREE.CanvasTexture(cv);tex.colorSpace=THREE.SRGBColorSpace;
      /* the band along the half ellipse x=F·cos a, y=H·sin a (a0..a1), b wide (the bow); fa(x,y) fades it (its feet) */
      const arc=(F,H,b,a0,a1,fa)=>{const n=128,P=[],U=[],Q=[],I=[];for(let k=0;k<=n;k++){const a=a0+(a1-a0)*k/n,x=F*Math.cos(a),y=H*Math.sin(a),l=Math.hypot(H*Math.cos(a),F*Math.sin(a)),nx=H*Math.cos(a)/l,ny=F*Math.sin(a)/l,f=fa?fa(x,y):1;
          P.push(x+nx*b*D0,y+ny*b*D0,0,x+nx*b*D1,y+ny*b*D1,0);U.push(0,.5,1,.5);Q.push(1,1,1,f,1,1,1,f);if(k)I.push(2*k-2,2*k-1,2*k+1,2*k-2,2*k+1,2*k)}
        const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(P,3));ge.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));ge.setAttribute('color',new THREE.Float32BufferAttribute(Q,4));ge.setIndex(I);
        const m=new THREE.Mesh(ge,new THREE.MeshBasicMaterial({map:tex,vertexColors:true,transparent:true,depthWrite:false,side:THREE.DoubleSide,fog:false,toneMapped:false}));m.frustumCulled=false;world.add(m);return m};
      const E=new THREE.Vector3(),ss=(y,a,b)=>THREE.MathUtils.smoothstep(y,a,b),eye=cam=>world.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld));
