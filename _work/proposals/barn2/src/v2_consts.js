pf=[[-.21,.34],[0,.55],[.21,.34]]/* eaves 3.2 m, a 45° roof, the ridge 5.2 m */,RS=.035,
              C={wall:'#4a3a2d',trim:'#a3896b',door:'#5d4734',roof:'#94402e',wood:'#6a5240'},
              /* ledged and braced plank doors: a middle ledge, a brace in each half, the joints between the planks */
              dress=(f,cx,yb,iw,ih,z)=>{const h2=(ih-.011)/2,L=Math.hypot(iw,h2)-.006;TR.push(on(f,Bx(iw,.011,.004,cx,yb+ih/2,z-.0005)));
                [0,1].forEach(k=>TR.push(on(f,Bx(L,.009,.003,cx,yb+k*(h2+.011)+h2/2,z,Math.atan2(h2,iw)))));for(let x=cx-iw/2+.02;x<cx+iw/2-.01;x+=.02)DK.push(on(f,Bx(.0015,ih,.001,x,yb+ih/2,z+.0013)))},
              /* clapboard (下見板): a board edge every 21 cm up each wall, stopped inside the trim and round the openings */
              siding=()=>[0,1,2,3].forEach(f=>{const g2=f<2;for(let y=hf+.02;y<(g2?pf[1][1]:Hw)-.02;y+=.022){const hw=g2?(y<Hw?W/2-.01:W/2*(pf[1][1]-y)/(pf[1][1]-Hw)-.018):D/2-.01;if(hw<.02)continue;
                let s=[[-hw,hw]];OP[f].forEach(([a,b,y0,y1])=>{if(y+.003<y0||y-.003>y1)return;s=s.flatMap(([p,q])=>[[p,Math.min(q,a)],[Math.max(p,b),q]].filter(([p,q])=>q-p>.012))});
                s.forEach(([p,q])=>WL.push(on(f,Bx(q-p,.005,.003,(p+q)/2,y,-.0012))))}})
