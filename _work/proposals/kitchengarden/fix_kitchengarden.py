#!/usr/bin/env python3
"""[kitchengarden] 家庭菜園を作り込む: the 家庭菜園 lot use (new in [emptyblock] 案1) drawn after real Japanese vegetable plots. Stacks after
fix_emptyblock.py --variant 1 (it replaces that patch's veg drawer and its card).

Main + emptyblock: one lot of worked soil, four low ridges, a few green balls and tomato canes; it reads as a brown patch from the town's camera.
Both options: a low wooden fence (60 cm) round the plot, open toward the street; ridges (畝) 20 cm high, some under black mulch film;
crops by season, drawn into the town's colour batches (no new meshes but the one tending figure; snow settles on them like the rest):
  春 seedlings, tomato and cucumber canes already set, a white row cover tunnel (不織布のトンネル);
  夏 tomatoes on A-frame bamboo canes (合掌式支柱) with red fruit, cucumbers on a net, eggplants on stakes, cabbage and lettuce, negi, sunflowers;
  秋 daikon, hakusai, sweet potato vines, cabbage, negi, marigolds;
  冬 most ridges bare under the snow, a row of negi and hakusai tied up with straw.
  --variant 1  案1 畝と支柱の菜園 : one well-kept plot: five ridges, flowers along the back fence, a stand tap (立水栓) on its basin, two watering cans,
               a storage box, stepping boards from the gate. 参考: 住宅地の家庭菜園
  --variant 2  案2 貸し農園       : six small allotments either side of a gravel path, each with a white name plate on a stake and its own mix of two
               ridges, a shared steel shed and a tap with cans at the entrance, one person crouching on the path tending a plot (straw hat). 参考: 市民農園

usage: fix_kitchengarden.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]   (IN: main + fix_emptyblock.py --variant 1)
Every replacement must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys

A_DRAW = r"""  if(u.k==='veg'){/* [emptyblock] 家庭菜園 (a household vegetable plot, about 6 × 5 m): worked soil in four ridges (畝) along t, two stepping boards from the path;
       spring to autumn leafy greens on two ridges, tomatoes on bamboo canes (支柱, A-frames under a ridge bar) on the third, the fourth just sown; in winter only the ridges */
    Bx(.62,.01,.52,0,0,-.04,'#7a5a3e',false);[-.21,-.07,.07,.21].forEach((s,k)=>{Bx(.09,.014,.46,s,.01,-.04,'#8b6646',false);if(winter||k===3)return;
      if(k<2){for(let t=-.22;t<.16;t+=.074)Sp(.02+q()*.006,s,.034,t,k?'#6fae4a':'#4f9a3c');return}
      for(let t=-.2;t<.16;t+=.09){rod([s-.024,.024,t],[s,.16,t],.0025,'#c9b27a',5);rod([s+.024,.024,t],[s,.16,t],.0025,'#c9b27a',5,.5);Sp(.018,s,.06,t,'#3f8a3a');Sp(.015,s,.105,t+.01,'#3f8a3a');if(q()<.6)Sp(.008,s+.02,.08,t+.02,'#d9442f')}
      rod([s,.164,-.22],[s,.164,.17],.0025,'#c9b27a',5,.3)});
    [.27,.37].forEach(t=>Bx(.1,.006,.05,0,0,t,'#b5824e',false));return true}"""

DRAW = r"""  if(u.k==='veg'){/* [kitchengarden] 家庭菜園 (1 = 10 m): a low wooden fence (60 cm) open toward the street, ridges (畝) under crops by season, a tap and cans.
       KG 1 one plot of five ridges along t; KG 2 a 貸し農園: six allotments of two ridges each either side of a gravel path, a name plate each, a shared shed, one person tending */
    const KG=__KG__,SE=T.season,G=SE==='夏'?1:SE==='秋'?.9:.55,
      Sb=(r,s,y,t,col,ky=1)=>put(at(SPH(r,8,6).scale(1,ky,1),s,y,t),col),
      /* a ridge at (cs,ct) along ax ('t' or 's'), len long, w wide, on ground y0, under black mulch film (ml) or not; R.P(a,b): along a, across b → [s,t]; R.y its top */
      ridge=(cs,ct,ax,len,w,ml,y0)=>{const P=(a,b)=>ax==='t'?[cs+b,ct+a]:[cs+a,ct+b],B=(l,h,d,y,col)=>ax==='t'?Bx(d,h,l,cs,y,ct,col,false):Bx(l,h,d,cs,y,ct,col,false);
        B(len,.02,w,y0,'#8b6646');if(ml)B(len-.012,.024,w-.016,y0+.002,'#2b2e36');return {P,ax,len,y:y0+(ml?.026:.02)}},
      /* what grows on a ridge: k a crop (stage by season), plants every sp along it */
      crop=(R,k)=>{const y=R.y,L=R.len,S=(r,a,b,yy,col,ky)=>{const [s,t]=R.P(a,b);Sb(r,s,yy,t,col,ky)},rp=(a0,b0,y0,a1,b1,y1,r,col,tw=0)=>{const [s0,t0]=R.P(a0,b0),[s1,t1]=R.P(a1,b1);rod([s0,y0,t0],[s1,y1,t1],r,col,5,tw)},
          row=(sp,f)=>{const n=Math.max(1,Math.floor(L/sp));for(let i=0;i<n;i++)f((i-(n-1)/2)*sp,i)},
          /* 合掌式支柱: a pair of bamboo canes per plant crossing over the ridge, a bar along the crossings */
          canes=sp=>{row(sp,a=>{rp(a,-.03,y-.008,a,0,y+.15,.0025,'#c9b27a');rp(a,.03,y-.008,a,0,y+.15,.0025,'#c9b27a',.5)});rp(-L/2+.01,0,y+.152,L/2-.01,0,y+.152,.0025,'#c9b27a',.3)};
        if(k==='tomato'){canes(.085);row(.085,a=>{if(G<1){S(.012,a,0,y+.008,'#3f8a3a');return}S(.021,a,0,y+.03,'#3f8a3a');S(.018,a+.006,0,y+.075,'#3f8a3a');S(.014,a-.005,0,y+.115,'#3f8a3a');
          for(let n=0;n<3;n++)if(q()<.75)S(.008,a+(q()-.5)*.03,(q()<.5?-1:1)*.018,y+.035+q()*.07,q()<.8?'#d9442f':'#e8a33b')})}
        else if(k==='cucumber'){canes(.085);/* the net on both faces of the frame */const bw=h=>.03*(.158-h)/.158;[.04,.075,.11,.145].forEach(h=>[-1,1].forEach(e=>rp(-L/2+.012,e*bw(h+.008),y+h,L/2-.012,e*bw(h+.008),y+h,.0012,'#eef1f1')));
          row(.085,a=>{if(G<1){S(.011,a,0,y+.008,'#3f8a3a');return}[.035,.075,.115].forEach(h=>[-1,1].forEach(e=>{if(q()<.85)S(.015,a+(q()-.5)*.04,e*(bw(h)+.006),y+h,'#6fae4a',.75);
            if(q()<.35)rp(a+.02,e*(bw(h)+.014),y+h-.006,a+.02,e*(bw(h)+.014),y+h-.036,.0042,'#2f6b3a');else if(q()<.3)S(.005,a-.015,e*(bw(h)+.016),y+h+.01,'#f2c230')}))})}
        else if(k==='eggplant')row(.085,a=>{if(G<1){S(.012,a,0,y+.008,'#3f8a3a');return}rp(a,.008,y-.006,a,.008,y+.088,.0025,'#c9b27a');S(.022,a,0,y+.035,'#3f8a3a',.9);S(.016,a,0,y+.068,'#3f8a3a');
          for(let n=0;n<2;n++){const [s,t]=R.P(a+(n?.016:-.016),(q()-.5)*.02);put(at(SPH(.0055,8,6).scale(1,1.9,1),s,y+.022+q()*.02,t),'#2b2e36',{},false)}})
        else if(k==='greens')row(.06,(a,i)=>{if(i%2){S(.016*G+.003,a,0,y+.004,'#9ccf6a',.7);return}S(.026*G+.004,a,0,y+.004,'#6fae4a',.5);S(.015*G+.003,a,0,y+.012,'#c8e09a')})
        else if(k==='negi')row(.028,a=>{const [s,t]=R.P(a,0);Cy(.0042,.02,6,s,y-.002,t,'#eef1f1',false);rp(a,0,y+.016,a+.006,-.006,y+.016+.045*(G+.2),.0028,'#4f9a3c');rp(a,0,y+.016,a-.005,.007,y+.016+.04*(G+.2),.0028,'#4f9a3c',.4)})
        else if(k==='seedling')row(.045,a=>[-1,1].forEach(e=>S(.008,a,e*.022,y+.004,'#9ccf6a')))
        else if(k==='tunnel'){/* 不織布のトンネル: a white row cover over half hoops */const [s,t]=R.P(0,0);put(at(new THREE.CylinderGeometry(.04,.04,L-.02,10,1,false,-Math.PI/2,Math.PI).rotateX(-Math.PI/2),s,y,t,R.ax==='s'?Math.PI/2:0),'#eef1f1',{},false)}
        else if(k==='daikon')row(.06,a=>{const [s,t]=R.P(a,0);Cy(.011,.02,8,s,y-.004,t,'#eef1f1',false);S(.015,a,0,y+.034,'#3f8a3a',.8);for(let n=0;n<6;n++){const th=n*Math.PI/3+.3;rp(a,0,y+.014,a+Math.cos(th)*.03,Math.sin(th)*.03,y+.04,.005,'#4f9a3c',n*.3)}})
        else if(k==='hakusai'||k==='tied')row(.065,a=>{S(.026,a,0,y+.004,'#6fae4a',.45);S(.019,a,0,y+.024,'#c8e09a',1.3);if(k==='tied'){const [s,t]=R.P(a,0);Cy(.02,.006,10,s,y+.028,t,'#c9b27a',false)}})
        else if(k==='imo')row(.035,a=>[-1,0,1].forEach(e=>S(.02,a+(q()-.5)*.02,e*(.025+q()*.012),y+.006,'#3f8a3a',.55)))
        else if(k==='sun')row(.1,a=>{const [s,t]=R.P(a,0);sunf(s,t,y,.17+q()*.04)})
        else if(k==='mari')row(.045,a=>{const [s,t]=R.P(a,0);mari(s,t,y)})},
      /* a sunflower (its face toward the street) and a marigold, standing on y0 */
      sunf=(s,t,y0,h)=>{rod([s,y0,t],[s,y0+h,t],.004,'#4f9a3c');[-1,1].forEach(e=>Sb(.014,s+e*.012,y0+h*.5+e*.02,t,'#3f8a3a',.4));
        put(at(new THREE.CylinderGeometry(.026,.026,.005,12).rotateX(Math.PI/2-.3),s,y0+h,t+.008),'#f2c230');put(at(new THREE.CylinderGeometry(.013,.013,.009,10).rotateX(Math.PI/2-.3),s,y0+h,t+.008),'#6e4b30')},
      mari=(s,t,y0)=>{Sb(.012,s,y0+.006,t,'#3f8a3a',.6);Sb(.009,s,y0+.014,t,'#e8a33b')},
      /* the fence: posts every 20 cm or so, two rails (those along t 4 mm higher, so the corners never share a face), open between ±.07 on the street side */
      fence=()=>{const S0=.44,T0=-.45,T1=.42,FC='#b5824e',post=(s,t)=>Cy(.006,.07,6,s,0,t,FC,false);
        [.03,.058].forEach(h=>{Bx(.88,.006,.006,0,h,T0,FC,false);[-1,1].forEach(e=>{Bx(.006,.006,.87,e*S0,h+.004,(T0+T1)/2,FC,false);Bx(.37,.006,.006,e*.255,h,T1,FC,false)})});
        for(let k=0;k<=4;k++){const s=-S0+k*.22;post(s,T0);if(Math.abs(s)>.1)post(s,T1)}[-1,1].forEach(e=>{post(e*.07,T1);for(let k=1;k<4;k++)post(e*S0,T0+k*(T1-T0)/4)})},
      /* 立水栓: a post with its tap over a concrete basin; ジョウロ: a can, its spout turned r */
      tap=(s,t)=>{Bx(.064,.014,.054,s,0,t,'#cfccc4',false);Bx(.022,.1,.022,s,.014,t-.012,'#e8e4da');put(at(new THREE.CylinderGeometry(.004,.004,.022,6).rotateX(Math.PI/2),s,.09,t+.008),'#c3c8cf',{},false);Sb(.006,s,.118,t-.012,'#d9442f')},
      can=(s,t,col,r)=>{const c=Math.cos(r),n=Math.sin(r),P=(d,y)=>[s+c*d,y,t+n*d];Cy(.012,.024,10,s,0,t,col,false);rod(P(.008,.008),P(.036,.032),.0025,col);rod(P(.034,.03),P(.04,.036),.005,col);
        rod(P(-.01,.022),P(-.004,.036),.002,col);rod(P(-.004,.036),P(.008,.026),.002,col)};
    fence();
    if(KG===1){/* 案1: one plot, five ridges along t, flowers along the back fence, the tap and cans, a storage box and stepping boards in front */
      Bx(.78,.01,.56,0,0,-.1,'#7a5a3e',false);
      const K={春:['tomato','cucumber','tunnel','greens','seedling'],夏:['tomato','cucumber','eggplant','greens','negi'],秋:['daikon','hakusai','imo','greens','negi'],冬:['tied','negi','','','']}[SE],
        ML=new Set(['tunnel','eggplant','greens','imo']);[-.3,-.15,0,.15,.3].forEach((s,k)=>crop(ridge(s,-.1,'t',.5,.1,ML.has(K[k]),.01),K[k]));
      for(let k=0;k<4;k++){const s=-.3+k*.2;if(SE==='夏')sunf(s,-.41,0,.16+q()*.06);else if(SE!=='冬'){mari(s-.04,-.41,0);mari(s+.04,-.41,0)}}
      [.25,.34].forEach(t=>Bx(.1,.006,.05,0,0,t,'#b5824e',false));tap(.3,.3);can(.18,.3,'#2b8a6e',2.6);can(.15,.37,'#e8a33b',2.2);
      Bx(.14,.06,.07,-.28,0,.3,'#e8e4da');Bx(.148,.01,.078,-.28,.06,.3,'#2b8a6e',false);return true}
    /* 案2: 貸し農園 — a gravel path up the middle, three allotments either side (each 3.4 × 2 m of soil, two ridges along s, a name plate on a stake at its corner by the path),
       the shared shed and the tap by the gate, one person crouching on the path to tend a plot */
    Bx(.12,.004,.92,0,0,.02,'#d9c7a0',false);
    const P0={春:['tomato','cucumber','tunnel','greens','seedling','negi',''],夏:['tomato','cucumber','eggplant','greens','negi','sun','mari'],秋:['daikon','hakusai','imo','greens','negi','mari'],冬:['negi','tied','','','']}[SE],
      ML=new Set(['tunnel','eggplant','greens','imo','seedling']),o=Math.floor(q()*P0.length),who=Math.floor(q()*6);
    for(let p=0;p<6;p++){const e=p%2?1:-1,ct=[-.33,-.1,.13][p>>1],cs=e*.255;Bx(.34,.01,.2,cs,0,ct,'#7a5a3e',false);
      [-1,1].forEach((d,r)=>{const k=P0[(o+p*2+r+(p>>1))%P0.length];crop(ridge(cs,ct+d*.05,'s',.3,.07,ML.has(k),.01),k)});
      const ps=e*.095,pt=ct+.085;Cy(.0025,.06,6,ps,0,pt,'#b5824e',false);Bx(.004,.024,.034,ps-e*.0045,.036,pt,'#eef1f1',false)}
    {/* the shed: a small steel 物置, its door toward the path */Bx(.16,.15,.09,-.3,0,.335,'#e8e4da');Bx(.18,.012,.11,-.3,.15,.335,'#2b8a6e',false);Bx(.004,.12,.06,-.218,0,.335,'#c3c8cf',false);Bx(.004,.02,.006,-.215,.055,.312,'#2b2e36',false)}
    tap(.12,.33);can(.21,.31,'#2b8a6e',.4);can(.24,.38,'#e8a33b',-.3);
    if(!night){/* one of the town's people (legs, a body, a head; sc .8) crouching on the path, facing the plot, hands down at its edge, in a straw hat (not at night): one mesh, no snow on it */
      const e=who%2?1:-1,sc=.8,col=['#e07a5f','#ff922b','#4f86b8','#69db7c'][Math.floor(q()*4)],lg=mix(col,'#2b2e36',.55),GS=[],
        add=(g,c)=>{g.deleteAttribute('uv');const n=g.attributes.position.count,cl=new THREE.Color(c),a=new Float32Array(n*3);for(let i=0;i<n;i++)cl.toArray(a,i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));GS.push(g)},
        lim=(A,Bv,r,c)=>{const a=new THREE.Vector3(...A),b=new THREE.Vector3(...Bv),d=b.clone().sub(a),g=new THREE.CylinderGeometry(r,r,d.length(),6);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));g.translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2);add(g,c)},
        lean=.4,bx=.005*sc,by=.1*sc,hx=bx+.085*sc*Math.sin(lean),hy=by+.085*sc*Math.cos(lean);
      [-1,1].forEach(z=>{const zz=z*.014*sc;lim([-.012*sc,.04*sc,zz],[.032*sc,.064*sc,zz],.012*sc,lg);lim([.032*sc,.064*sc,zz],[.03*sc,0,zz],.011*sc,lg);
        lim([bx+.03*sc*Math.sin(lean),by+.03*sc*Math.cos(lean),z*.034*sc],[.075*sc,.035*sc,z*.022*sc],.009*sc,col);const h=SPH(.01*sc,8,6);h.translate(.077*sc,.032*sc,z*.022*sc);add(h,'#f1c9a5')});
      add(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8).rotateZ(-lean).translate(bx,by,0),col);const hd=SPH(.032*sc,10,8);hd.translate(hx,hy,0);add(hd,'#f1c9a5');
      add(new THREE.CylinderGeometry(.046*sc,.046*sc,.004,14).translate(hx,hy+.022*sc,0),'#e3c27a');add(new THREE.CylinderGeometry(.026*sc,.028*sc,.018*sc,12).translate(hx,hy+.031*sc,0),'#e3c27a');
      const ct=[-.33,-.1,.13][who>>1],m=new THREE.Mesh(at(BGU.mergeGeometries(GS,false),e*.035,.004,ct,e>0?0:Math.PI),mat('#ffffff',{vertexColors:true}));m.castShadow=true;m.userData.person=1;world.add(m)}
    return true}"""

A_CARD = "lot_veg:{t:'家庭菜園',l:['畝がならぶ、小さな家庭菜園です。',['!冬','トマトの支柱のそばで、葉っぱの野菜がすくすく育っています。'],['冬','冬の畑は、ひと休み。春の種まきを待っています。']]},"
CARD = {1: "lot_veg:{t:'家庭菜園',l:['畝をたてて、支柱を組んだ家庭菜園です。水道とジョウロもあります。',['春','苗を植えたばかり。トマトとキュウリの支柱は、もう立っています。'],['夏','トマトが赤くなり、キュウリやナスもなっています。ヒマワリも咲きました。'],['秋','ダイコンやハクサイが大きくなり、サツマイモのつるが広がっています。'],['冬','雪の下で、ネギとハクサイが春を待っています。']]},",
        2: "lot_veg:{t:'貸し農園',l:['小さく区切って借りる、貸し農園です。区画ごとに名札が立っています。',['!冬','区画ごとに、育てている野菜がちがいます。'],['冬','冬の畑は、ひと休み。ネギやハクサイだけが残っています。'],['!night','だれかが、しゃがんで畑の世話をしています。']]},"}


def pairs(v):
    return [(A_DRAW, DRAW.replace('__KG__', str(v))), (A_CARD, CARD[v])]


def apply(t, v):
    for a, b in pairs(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, default=1, choices=[1, 2])
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        for v in (1, 2):
            apply(t, v)
        print('check ok')
        sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)
