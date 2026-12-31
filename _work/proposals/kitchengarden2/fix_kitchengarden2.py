#!/usr/bin/env python3
"""[kitchengarden2] 家庭菜園を作り直す (next_week 31: 「人は要らない。案1は物をふやしただけで、家庭菜園に見えない」). Replaces fix_kitchengarden.py.

Body: the 家庭菜園 lot is a brown patch: four low ridges, a few green balls and thin tomato canes; from the town's usual distance it reads as bare soil.
What makes a real Japanese home plot read as one, and what each option is built from: a plot clearly marked off from the lawn by a low edging;
soil divided into straight ridges (畝) with paths between; each ridge one crop, so the plot is stripes of different greens; a tall bamboo frame
(合掌式支柱) with red tomatoes; a net or an arch for cucumbers; black mulch film; a white row-cover tunnel; and the small things left beside it
(a watering can, a compost box or bin, a shed, a crate). No people. Crops follow the season; in winter most ridges are bare under the snow (it
settles by the town's own rule), with negi, tied-up hakusai, daikon or a tunnel left, and the canes taken down and bundled.
Everything is drawn into the town's colour batches through the lot's own helpers; the lot's choices come from a private hash of its seed (kh), no
random draw is taken; the card's words (ridges, tomato canes beside leafy vegetables, resting in winter) still hold and are not changed.
  --variant 1  案1 畝と支柱 : wooden boards round the soil, five ridges toward the street with straw paths between: tomatoes on an A-frame,
               cucumbers on a net, leafy heads, a mulched ridge, negi; a compost box, a watering can, a crate and stepping boards in front.
  --variant 2  案2 木わくの花だん : gravel inside a brick edging, four timber-framed raised beds and a long one at the back with the tomato frame,
               a small steel shed with a spade leaning on it, a watering can and a bucket.
  --variant 3  案3 黒マルチとアーチ : concrete blocks round the soil, long ridges across under black mulch film, a green cucumber arch (アーチ支柱)
               and a short tomato frame at the back, a white tunnel at the front, a green compost bin, a crate and a watering can.

usage: fix_kitchengarden2.py --variant 1|2|3 --src IN -o OUT  |  --check --src IN
Every replacement must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys

A_DRAW = r"""  if(u.k==='veg'){/* [emptyblock] 家庭菜園 (a household vegetable plot, about 6 × 5 m): worked soil in four ridges (畝) along t, two stepping boards from the path;
       spring to autumn leafy greens on two ridges, tomatoes on bamboo canes (支柱, A-frames under a ridge bar) on the third, the fourth just sown; in winter only the ridges */
    Bx(.62,.01,.52,0,0,-.04,'#7a5a3e',false);[-.21,-.07,.07,.21].forEach((s,k)=>{Bx(.09,.014,.46,s,.01,-.04,'#8b6646',false);if(winter||k===3)return;
      if(k<2){for(let t=-.22;t<.16;t+=.074)Sp(.02+q()*.006,s,.034,t,k?'#6fae4a':'#4f9a3c');return}
      for(let t=-.2;t<.16;t+=.09){rod([s-.024,.024,t],[s,.16,t],.0025,'#c9b27a',5);rod([s+.024,.024,t],[s,.16,t],.0025,'#c9b27a',5,.5);Sp(.018,s,.06,t,'#3f8a3a');Sp(.015,s,.105,t+.01,'#3f8a3a');if(q()<.6)Sp(.008,s+.02,.08,t+.02,'#d9442f')}
      rod([s,.164,-.22],[s,.164,.17],.0025,'#c9b27a',5,.3)});
    [.27,.37].forEach(t=>Bx(.1,.006,.05,0,0,t,'#b5824e',false));return true}"""

WHAT = {1: "案1 畝と支柱: boards round the soil, five ridges toward the street with straw between, a compost box, a can, a crate, stepping boards",
        2: "案2 木わくの花だん: gravel in a brick edging, timber-framed raised beds, a small steel shed with a spade, a can and a bucket",
        3: "案3 黒マルチとアーチ: concrete blocks round the soil, ridges across under black film, a cucumber arch, a tunnel, a compost bin, a crate, a can"}

DRAW = r"""  if(u.k==='veg'){/* [kitchengarden2 __TAG__] 家庭菜園 (1 = 10 m; s across, t toward the street; no people). __WHAT__.
       Crops by season on each ridge; winter: most ridges bare, the canes down and bundled. kh(n): the lot's own hash (no random draw is taken) */
    const KG=__KG__,SE=T.season,G=SE==='夏'?1:SE==='秋'?.92:SE==='冬'?.8:.62,kh=n=>{const v=Math.sin(u.sd*.0137+n*12.9898)*43758.5453;return v-Math.floor(v)},
      SO='#7a5a3e',RI='#8b6646',MU='#2b2e36',BM='#c9b27a',WD='#b5824e',DG='#3f8a3a',MG='#4f9a3c',LG='#6fae4a',PG='#9ccf6a',HG='#c8e09a',WH='#eef1f1',RD='#d9442f',OR='#e8a33b',PF='#3f6b4a',
      Sb=(r,s,y,t,col,ky=1,ks=1,kt=1)=>put(at(SPH(r,8,6).scale(ks,ky,kt),s,y,t),col),
      /* a row of crops: centred (cs,ct), along ax ('s' or 't'), len long, w wide, growing from y; P(a,b): a along it, b across → [s,t] */
      rowAt=(cs,ct,ax,len,w,y)=>({P:(a,b)=>ax==='t'?[cs+b,ct+a]:[cs+a,ct+b],ax,len,w,y,k:cs*31.7+ct*17.3}),
      /* a ridge (畝): a mound standing in the soil (its foot 4 mm inside it), 2 cm over it; ml: under black mulch film, 3 mm proud of the mound and 7 mm in from its sides */
      ridge=(cs,ct,ax,len,w,ml)=>{const B=(l,h,d,y,col)=>ax==='t'?Bx(d,h,l,cs,y,ct,col,false):Bx(l,h,d,cs,y,ct,col,false);B(len,.024,w,.006,RI);if(ml)B(len-.014,.026,w-.014,.007,MU);return rowAt(cs,ct,ax,len,w,ml?.033:.03)},
      /* what grows on a row */
      crop=(R,k)=>{const y=R.y,L=R.len,T_=R.ax==='t',S=(r,a,b,yy,col,ky=1,fl=1)=>{const [s,t]=R.P(a,b);Sb(r,s,yy,t,col,ky,T_?fl:1,T_?1:fl)},
          rp=(a0,b0,y0,a1,b1,y1,r,col,tw=0)=>{const [s0,t0]=R.P(a0,b0),[s1,t1]=R.P(a1,b1);rod([s0,y0,t0],[s1,y1,t1],r,col,5,tw)},
          row=(sp,f)=>{const n=Math.max(1,Math.floor((L-.03)/sp)+1);for(let i=0;i<n;i++)f((i-(n-1)/2)*sp,i)},h=(i,j)=>kh(R.k+i*7.1+j*1.7);
        if(k==='tomato'){/* 合掌式支柱: a pair of bamboo canes per plant crossing over the ridge, a pole in their crotch; the plants up the canes, red fruit (fewer and some leaves yellow in autumn) */
          const hw=R.w/2-.012,H=.19;row(.1,a=>{rp(a,-hw,y-.01,a,.004,y+H,.0035,BM);rp(a,hw,y-.01,a,-.004,y+H,.0035,BM,.5)});rp(-L/2+.005,0,y+H-.014,L/2-.005,0,y+H-.014,.0035,BM,.3);
          row(.1,(a,i)=>{if(SE==='春'){S(.014,a,0,y+.006,DG);return}const au=SE==='秋';S(.026,a,0,y+.03,au&&h(i,20)<.5?'#8a9a3c':DG);S(.022,a+.008,0,y+.08,DG);S(.017,a-.006,0,y+.125,au?'#8a9a3c':DG);
            for(let n=0;n<3;n++)if(h(i,n)<(au?.45:.85))S(.009,a+(h(i,n+3)-.5)*.04,(n%2?1:-1)*.023,y+.04+h(i,n+6)*.08,h(i,n+9)<.8?RD:OR)})}
        else if(k==='cucumber'){/* a net on bamboo posts under a top bar; the vines flat against it, cucumbers hanging, a few yellow flowers */
          const H=.18,NT='#e4ecdc';[-L/2+.008,0,L/2-.008].forEach(a=>rp(a,0,y-.01,a,0,y+H,.004,BM));rp(-L/2+.004,0,y+H-.007,L/2-.004,0,y+H-.007,.003,BM,.3);
          [.04,.075,.11,.145].forEach(hh=>rp(-L/2+.01,0,y+hh,L/2-.01,0,y+hh,.0012,NT));for(let a=-L/2+.05;a<L/2-.04;a+=.045)rp(a,0,y+.004,a,0,y+H-.009,.0012,NT,.4);
          row(.09,(a,i)=>{if(SE==='春'){S(.013,a,.014,y+.006,DG);return}[.04,.085,.13].forEach((hh,j)=>{if(h(i,j)<.85)S(.024,a+(h(i,j+3)-.5)*.04,0,y+hh,LG,.8,.3);
            if(h(i,j+6)<.4)rp(a+.022,.012,y+hh-.004,a+.022,.012,y+hh-.036,.0045,'#2f6b3a');else if(h(i,j+6)<.65)S(.0055,a-.02,.012,y+hh+.012,'#f2c230')})})}
        else if(k==='leaf')row(.065,(a,i)=>{if(i%2){S(.028*G,a,0,y+.004,PG,.6);return}S(.031*G,a,0,y+.004,LG,.55);S(.017*G,a,0,y+.014*G,HG,.8)})
        else if(k==='spin')row(.036,(a,i)=>[-1,1].forEach(e=>S(.015*G,a+e*.009,e*R.w*.24,y+.003,i%3?MG:DG,.75)))
        else if(k==='negi')row(.03,a=>{const [s,t]=R.P(a,0);Cy(.0045,.022,6,s,y-.003,t,WH,false);rp(a,0,y+.017,a+.007,-.008,y+.02+.05*G,.003,MG);rp(a,0,y+.017,a-.006,.008,y+.02+.044*G,.003,MG,.4)})
        else if(k==='daikon')row(.07,a=>{const [s,t]=R.P(a,0);Cy(.012,.022,8,s,y-.004,t,WH,false);S(.014,a,0,y+.03,DG,.8);for(let n=0;n<6;n++){const th=n*1.047+.3;rp(a,0,y+.016,a+Math.cos(th)*.032,Math.sin(th)*.032,y+.042,.005,MG,n*.3)}})
        else if(k==='hakusai'||k==='tied')row(.07,a=>{S(.03,a,0,y+.004,LG,.5);S(.021,a,0,y+.026,HG,1.3);if(k==='tied'){const [s,t]=R.P(a,0);Cy(.0215,.005,10,s,y+.03,t,BM,false)}})
        else if(k==='imo')row(.04,(a,i)=>[-1,0,1].forEach(e=>S(.022,a+(h(i,e+1)-.5)*.02,e*(R.w*.3+h(i,e+4)*.012),y+.004,e?DG:MG,.5)))
        else if(k==='seed')row(.05,a=>[-1,1].forEach(e=>S(.009,a,e*R.w*.22,y+.003,PG)))
        else if(k==='bush')row(.075,a=>{rp(a,.012,y-.004,a,.012,y+.09,.003,BM);S(.026*G,a,0,y+.03*G,DG,.9);S(.018*G,a,0,y+.064*G,MG)})
        else if(k==='corn')row(.075,(a,i)=>{const H=.15+h(i,0)*.03;rp(a,0,y-.004,a,0,y+H,.004,MG);[.35,.6,.8].forEach((f,j)=>{const th=h(i,j+1)*6.28;rp(a,0,y+H*f,a+Math.cos(th)*.03,Math.sin(th)*.03,y+H*f+.022,.0045,LG,j)});S(.007,a,0,y+H+.004,'#d9c58c',1.6)})
        else if(k==='mari')row(.06,a=>{S(.013,a,0,y+.005,DG,.6);S(.0095,a,0,y+.014,OR)})
        else if(k==='tunnel'){/* 不織布のトンネル: a white row cover over hoops, its ribs showing */const [s,t]=R.P(0,0),r=R.w/2-.008,ro=T_?0:Math.PI/2;put(at(new THREE.CylinderGeometry(r,r,L-.02,10,1,false,-Math.PI/2,Math.PI).rotateX(-Math.PI/2),s,y-.006,t,ro),WH,{},false);
          row(.085,a=>{const [s1,t1]=R.P(a,0);put(at(new THREE.TorusGeometry(r+.0008,.0018,4,10,Math.PI),s1,y-.006,t1,ro),'#c3c8cf',{},false)})}},
      /* a low edging round the plot (s ±S0, t T0 to T1): n pieces a side in two tones, those along t 3 mm taller and 3 mm into the others (no top or end shared); open ±gap at the street side */
      edge=(S0,T0,T1,hh,th,c0,c1,n,gap)=>{const L=2*S0+th,ls=L/n;for(let i=0;i<n;i++){const s=-L/2+(i+.5)*ls;Bx(ls,hh,th,s,0,T0,i%2?c1:c0,false);if(Math.abs(s)-ls/2>=gap-1e-6)Bx(ls,hh,th,s,0,T1,i%2?c0:c1,false);
          else if(Math.abs(s)+ls/2>gap){const e=Math.sign(s),a=gap,b=Math.abs(s)+ls/2;Bx(b-a,hh,th,e*(a+b)/2,0,T1,i%2?c0:c1,false)}}
        const D=T1-T0-th+.006,m=Math.round(n*D/L),ld=D/m;for(let i=0;i<m;i++)[-1,1].forEach(e=>Bx(th,hh+.003,ld,e*S0,0,T0+th/2-.003+(i+.5)*ld,(i+(e>0))%2?c1:c0,false))},
      /* ジョウロ: a can, its spout turned r; a bundle of canes taken down, leaning toward -t or lying; a crate of the harvest */
      can=(s,t,col,r)=>{const c=Math.cos(r),n=Math.sin(r),P=(d,y)=>[s+c*d,y,t+n*d];Cy(.013,.026,10,s,0,t,col);rod(P(.008,.009),P(.038,.034),.0028,col);rod(P(.036,.032),P(.043,.038),.0055,col);rod(P(-.011,.024),P(-.004,.039),.0022,col);rod(P(-.004,.039),P(.009,.028),.0022,col)},
      canes=(s,t,lean)=>{for(let i=0;i<5;i++)lean?rod([s+i*.007,.002,t],[s+i*.005+.004,.16,t-.045],.0035,BM,5,i*.3):rod([s-.11,.006+(i%2)*.006,t+i*.007],[s+.11,.006+(i%2)*.006,t+i*.007-.004],.0035,BM,5,i*.3)},
      crate=(s,t)=>{Bx(.07,.03,.05,s,0,t,OR);Bx(.06,.004,.04,s,.03,t,'#5a4632',false);if(SE==='冬')return;[[-.017,-.008,RD],[.004,.006,SE==='秋'?WH:RD],[.02,-.007,LG],[-.012,.01,LG]].forEach(([a,b,c])=>Sb(.0105,s+a,.036,t+b,c))};
    if(KG===1){/* 案1: boards on edge round the soil; five ridges along t with straw paths between; in front a compost box (wooden, slatted), the can, the crate, stepping boards to the gap */
      Bx(.8,.01,.6,0,0,-.08,SO,false);edge(.406,-.386,.226,.035,.012,WD,'#a9784a',6,.085);[-.225,-.075,.075,.225].forEach(s=>Bx(.034,.0045,.5,s,.0085,-.08,'#d9c7a0',false));
      const K={春:['tomato','cucumber','tunnel','leaf','seed'],夏:['tomato','cucumber','leaf','imo','negi'],秋:['tomato','daikon','hakusai','imo','negi'],冬:['','daikon','tied','tunnel','negi']}[SE],ML=new Set(['seed','imo']);
      [-.3,-.15,0,.15,.3].forEach((s,k)=>crop(ridge(s,-.08,'t',.52,.1,ML.has(K[k])),K[k]));
      [.29,.38].forEach(t=>Bx(.1,.006,.05,0,0,t,WD,false));
      {const s=-.3,t=.34;Bx(.1,.062,.1,s,0,t,WD);[-1,1].forEach(a=>[-1,1].forEach(b=>Bx(.014,.072,.014,s+a*.05,0,t+b*.05,'#8a6240')));Bx(.088,.004,.088,s,.062,t,'#5a4632',false);if(SE==='冬')canes(s+.075,t+.04,true)}
      can(.2,.31,'#c3c8cf',2.5);if(SE!=='春')crate(.32,.34);return true}
    if(KG===2){/* 案2: pale gravel inside a brick edging; a raised bed is four boards on edge (those along t 3 mm taller and 3 mm into the others) round soil 9 mm under their tops;
         the long bed at the back carries the tomato frame, the four in front two short rows each; a steel shed (物置) in the back corner, a spade leaning on its side */
      Bx(.84,.008,.74,0,0,-.03,'#d2cdc2',false);edge(.426,-.406,.346,.03,.02,'#b86a4a','#a85c40',14,.09);
      const bed=(cs,ct,ws,dt)=>{[-1,1].forEach(e=>{Bx(ws,.045,.012,cs,0,ct+e*(dt/2-.006),WD);Bx(.012,.048,dt-.018,cs+e*(ws/2-.006),0,ct,'#a9784a')});Bx(ws-.02,.036,dt-.02,cs,0,ct,SO,false)},
        two=(cs,ct,ka,kb)=>{bed(cs,ct,.3,.17);if(ka==='tunnel'||ka==='cucumber'){crop(rowAt(cs,ct,'s',.27,.13,.036),ka);return}[[-1,ka],[1,kb]].forEach(([e,k])=>crop(rowAt(cs,ct+e*.037,'s',.27,.062,.036),k))},
        K={春:[['leaf','seed'],['spin','negi'],['tunnel'],['seed','mari']],夏:[['leaf','leaf'],['bush','mari'],['cucumber'],['negi','spin']],秋:[['hakusai','hakusai'],['daikon','daikon'],['spin','negi'],['leaf','mari']],冬:[['tied','tied'],['negi',''],['tunnel'],['','']]}[SE];
      bed(.09,-.29,.6,.17);if(SE!=='冬')crop(rowAt(.09,-.29,'s',.57,.13,.036),'tomato');else crop(rowAt(.09,-.29,'s',.57,.13,.036),'daikon');
      [[-.2,-.06],[.2,-.06],[-.2,.17],[.2,.17]].forEach(([s,t],k)=>two(s,t,...K[k]));
      {const s=-.325,t=-.3;Bx(.13,.15,.11,s,0,t,'#e8e4da');Bx(.15,.012,.13,s,.15,t,'#2b8a6e',false);Bx(.07,.12,.003,s,0,t+.0555,'#c3c8cf',false);Bx(.006,.02,.004,s+.022,.055,t+.057,MU,false);
        rod([s+.085,.012,t+.03],[s+.068,.125,t+.03],.0035,WD);Bx(.004,.03,.022,s+.087,0,t+.03,'#8f989f',false);if(SE==='冬')canes(s+.1,t+.085,false)}
      can(.3,.33,'#2b8a6e',2.7);Cy(.016,.026,10,.2,0,.31,'#c3c8cf');return true}
    /* 案3: concrete blocks round the soil; ridges along s under black film; at the back a cucumber arch (アーチ支柱: green steel hoops, three bars along them, the vines over it) and a short tomato frame;
       the front ridge under a white tunnel in spring and winter; a green compost bin (コンポスト), the crate, the can and two stepping stones in front */
    Bx(.82,.01,.66,0,0,-.06,SO,false);edge(.416,-.396,.276,.03,.016,'#cfccc4','#bfbbb1',9,.09);
    {const cs=-.16,ct=-.26,L=.4,Rr=.078,R=ridge(cs,ct,'s',L,.1,false);[-1,-.33,.33,1].forEach(f=>put(at(new THREE.TorusGeometry(Rr,.0032,5,12,Math.PI),cs+f*(L/2-.01),.008,ct,Math.PI/2),PF,{},false));
      [.5,1.571,2.64].forEach((ph,j)=>rod([cs-L/2+.004,.008+Rr*Math.sin(ph),ct+Rr*Math.cos(ph)],[cs+L/2-.004,.008+Rr*Math.sin(ph),ct+Rr*Math.cos(ph)],.0022,PF,5,j*.4));
      if(SE==='春')[-1,1].forEach(e=>{for(let a=-.16;a<.17;a+=.08)Sb(.012,cs+a,.014,ct+e*(Rr-.012),DG)});
      if(SE==='夏')for(let i=0;i<6;i++)[.35,.85,1.35,1.79,2.29,2.79].forEach((ph,j)=>{const a=cs-L/2+.035+i*.066+(kh(i*9+j)-.5)*.03,c=Math.cos(ph),n=Math.sin(ph);if(kh(i*13+j+50)<.82)Sb(.023,a,.008+(Rr+.004)*n,ct+(Rr+.004)*c,j%2?LG:DG,.75);
        if(n>.7&&kh(i*17+j+90)<.5)rod([a+.02,.008+Rr*n-.008,ct+(Rr-.014)*c],[a+.02,.008+Rr*n-.04,ct+(Rr-.014)*c],.0045,'#2f6b3a')});
      crop(R,{春:'seed',夏:'',秋:'hakusai',冬:'tied'}[SE])}
    if(SE!=='冬')crop(ridge(.24,-.26,'s',.28,.1,false),'tomato');else{ridge(.24,-.26,'s',.28,.1,false);canes(.24,-.345,false)}
    [[-.1,{春:'seed',夏:'corn',秋:'imo',冬:''}],[.05,{春:'leaf',夏:'leaf',秋:'daikon',冬:'negi'}],[.195,{春:'tunnel',夏:'imo',秋:'spin',冬:'tunnel'}]].forEach(([t,K])=>{const k=K[SE];crop(ridge(0,t,'s',.72,.1,k!=='tunnel'&&k!=='spin'),k)});
    [.31,.39].forEach(t=>Bx(.09,.007,.055,0,0,t,'#cfccc4',false));
    {const s=.31,t=.37;put(at(new THREE.CylinderGeometry(.03,.045,.08,10).translate(0,.04,0),s,0,t),PF);put(at(new THREE.CylinderGeometry(.033,.033,.008,10).translate(0,.004,0),s,.08,t),'#335a3e',{},false)}
    can(-.22,.33,'#c3c8cf',.6);if(SE!=='春')crate(-.32,.36);return true}"""


def apply(t, v):
    n = t.count(A_DRAW)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, A_DRAW[:70]))
    return t.replace(A_DRAW, DRAW.replace('__KG__', str(v)).replace('__TAG__', '案%d' % v).replace('__WHAT__', WHAT[v]))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=sorted(WHAT))
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        for v in sorted(WHAT):
            apply(t, v)
        print('ok')
        sys.exit()
    if not (a.o and a.variant):
        sys.exit('give --variant 1|2|3 and -o OUT')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', o)
