{at:'@AT@',n:@N@,
      /* roses as grown in Japan: bushes about knee to waist high, each with a few cup-shaped blooms (red, pink, white, yellow), in spring and again in autumn;
         in summer a bloom or two, in winter pruned back to short brown canes. col: the bush's bloom colour */
      bush(x,y,z,col,q,s=1){const S=T.season,a0=q()*6.28;
        if(S==='冬'){for(let k=0;k<4;k++){const a=a0+k*1.57;gRod([x,y-.008,z],[x+Math.cos(a)*.015,y+.05*s,z+Math.sin(a)*.015],.003,'#7a5a3e',4)}return}
        gBall(.04*s,x,y+.034*s,z,'#3d6e34',.85,1);gBall(.03*s,x+.02*s,y+.05*s,z-.01*s,'#47793a',.8,0);
        const n=S==='夏'?1:4;for(let k=0;k<n;k++){const a=a0+k*1.6,e=.6+.4*q();gBall(.012*s,x+Math.cos(a)*Math.cos(e)*.04*s,y+.034*s+Math.sin(e)*.036*s,z+Math.sin(a)*Math.cos(e)*.04*s,k%2?mix(col,'#ffffff',.2):col,.8,1)}},
      /* climbing roses on a low white garden fence along the house: posts and two rails, the canes trained along them in a green band with blooms; in winter the bare fence */
      fence(s,x0,ty,z0,q){const ax=!!s.a,o=.5-.07,L=.66,p=(t,y,dd=0)=>ax?[x0+s.a*(o-dd),y,z0+t]:[x0+t,y,z0+s.b*(o-dd)];
        if(![-L/2,0,L/2].every(t=>{const v=p(t,0);return gdnFree(v[0],v[2],.04)}))return;
        for(let k=0;k<=4;k++){const v=p(-L/2+L*k/4,ty);gRod([v[0],ty-.01,v[2]],[v[0],ty+.13,v[2]],.005,'#f1efe8',6)}
        [.05,.11].forEach(h=>{const a=p(-L/2,ty+h,.006),b=p(L/2,ty+h,.006);gRod(a,b,.004,'#f1efe8',4)});
        if(T.season==='冬')return;const C=['#d7263d','#e84a6a','#f7c6d0'][Math.floor(q()*3)];
        for(let k=0;k<7;k++){const t=-L/2+.05+(L-.1)*k/6,v=p(t,ty+.06+.04*q(),.028);gBall(.034,v[0],v[1],v[2],'#3d6e34',1,0);
          if(T.season!=='夏'||k%3===0)for(let m=0;m<2;m++){const w=p(t+.03*(q()-.5),v[1]+.025*(q()-.3),.05);gBall(.011,w[0],w[1],w[2],m?mix(C,'#ffffff',.2):C,.8,1)}}},
      /* a rose arch (バラのアーチ) over a path: two posts and a half ring of dark iron, roses climbing it */
      arch(x,y,z,ry,q){const W=.09,H=.25,R=W;[-1,1].forEach(e=>{const v=[x+Math.cos(ry)*e*W,z-Math.sin(ry)*e*W];gRod([v[0],y-.01,v[1]],[v[0],y+H,v[1]],.0045,'#4a4d52',6)});
        put(new THREE.TorusGeometry(R,.0045,5,10,Math.PI).rotateY(ry).translate(x,y+H,z),'#4a4d52');
        if(T.season==='冬')return;for(let k=0;k<9;k++){const a=k/8*Math.PI,u=Math.cos(a)*R,h=k===0||k===8?H*.6:H+Math.sin(a)*R;gBall(.024,x+Math.cos(ry)*u,y+h,z-Math.sin(ry)*u,'#3d6e34',1,0);
          if(T.season!=='夏'||k%3===0)gBall(.011,x+Math.cos(ry)*u+.01,y+h+.012,z-Math.sin(ry)*u+.01,k%2?'#e84a6a':'#d7263d',.8,1)}},
      draw(s,x0,ty,z0,q){const K=this,P=['#d7263d','#e84a6a','#f7c6d0','#ffd43b','#fbf7ea'];@DRAW@}}
