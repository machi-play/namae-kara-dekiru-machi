pf=[[-.26,.36],[-.16,.52],[0,.63],[.16,.52],[.26,.36]]/* eaves 3.4 m, the bend 4.9 m, the ridge 5.9 m */,RS=.04,
              C={wall:'#a5312a',trim:'#f0ece2',door:'#8c2a22',roof:'#4d585a',wood:'#6b5545'},
              /* white X braces on every door leaf */
              dress=(f,cx,yb,iw,ih,z)=>{const L=Math.hypot(iw,ih)-.006,a=Math.atan2(ih,iw);[a,-a].forEach(r=>TR.push(on(f,Bx(L,.009,.003,cx,yb+ih/2,z,r))))},
              /* board and batten: a batten every 32 cm up each wall, stopped under the trim and round the openings */
              siding=()=>[0,1,2,3].forEach(f=>{const L=f<2?W:D;for(let u=-L/2+.024;u<L/2-.02;u+=.032){let s=[[hf,(f<2?hp(pf,u):Hw)-.017]];
                OP[f].forEach(([a,b,y0,y1])=>{if(u+.003<a||u-.003>b)return;s=s.flatMap(([p,q])=>[[p,Math.min(q,y0)],[Math.max(p,y1),q]].filter(([p,q])=>q-p>.012))});
                s.forEach(([p,q])=>WL.push(on(f,Bx(.005,q-p,.004,u,(p+q)/2,-.001))))}})
