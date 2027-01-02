      /* 島をまたぐ虹 (fixed): a bow over the whole island, its feet just past the left and right corners of the first view at the height of the ground, standing upright through
         the island's middle. It is raised until it clears every building and landmark box, every land cell with a tree's height and the summit that stand across its plane */
      const span=()=>{const yb=WY,F=N*.78,b=F*.065;let H=N*.26;const need=(top,x0,z0,x1,z1)=>{const q=[[x0,z0],[x1,z0],[x0,z1],[x1,z1]],dn=q.map(([x,z])=>(x+z)*Math.SQRT1_2);
          if(Math.min(...dn)>.05||Math.max(...dn)<-.05)return;const rho=Math.max(...q.map(([x,z])=>Math.abs(x-z)*Math.SQRT1_2));H=Math.max(H,(top-yb+.25+.6*b)/Math.sqrt(Math.max(.01,1-(rho/F)**2)))};
        COL.forEach(c=>need(c[4],c[0],c[2],c[3],c[5]));L.all.forEach(c=>need(topY(c)+(isW(c)?.1:1.3),WX(c.i),WX(c.j),WX(c.i)+1,WX(c.j)+1));
        const pk=world.userData.peak;if(pk)need(pk[1],pk[0]-.5,pk[2]-.5,pk[0]+.5,pk[2]+.5);
        const m=arc(F,H,b,0,Math.PI,(x,y)=>ss(y,0,.9));m.renderOrder=2;fixd(m,0,yb,0)};
