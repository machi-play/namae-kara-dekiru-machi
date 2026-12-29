#!/usr/bin/env python3
"""[traintypes] more kinds of train for the station, arriving in turn with the station's own train (kept exactly as it is).
Candidates (pick with --types, comma separated, by key):
  ltd  特急電車        3 cars, white with a navy window ribbon and a red line, long rounded noses with a wrap-round windshield, one door a side a car (the first express, kept to compare)
  ltdA 特急A          the express in the town's taste: cream with a soft red-orange band and a thin line over the windows, warm grey roof, a shorter rounded nose
  ltdB 特急B          the same, white with a pastel sky-blue window band and a soft blue line, pale grey roof
  ltdC 特急C          the same, soft yellow below and white above with a brown line, warm grey roof
  com  通勤電車        3 cars, stainless with a blue-green band, flat black-faced fronts, three wide doors a side a car
  loc  ローカル線の電車 2 cars, white over sky blue, flat front with three windows
  kan  観光列車        2 cars, deep red with a gold line, tall panoramic windows, rounded panoramic noses
  dmu  ディーゼルカー   1 car with a cab at each end, ivory with green bands, no pantograph (an exhaust stack instead)
  ngt  夜行列車        3 cars, dark blue with three thin white lines, small windows, a round head mark
Two types or more: the current train comes every other run, the new types in turn between (current, a, current, b; the town's seed picks which comes first).
One type: that type comes first, then the current train, in turn (to see one candidate arrive).
Where the page has the opening doors (main since merge48; or fix_traindoor.py's output), every type gets them too (and the side lamps, with variant 2/3):
each car's doors are drawn before its body, so their doorways are cut out of the platform side, and each type's leaves slide by its own door's width.
--nightface (with or without --types): at night the train's body and doors (the station train's and every type's: they share the materials) give back a little of their own
colour (emissive = colour x NFK), so their colours and stripes read about as bright as the town's lit walls; the windows, lamps and the tunnel's shade are as before.
usage: fix_traintypes.py [--types a[,b,...]] [--nightface] --src IN -o OUT | --check [--src IN]"""
import argparse, json, os, re, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'
KEYS = ['ltd', 'ltdA', 'ltdB', 'ltdC', 'com', 'loc', 'kan', 'dmu', 'ngt']
CARD = {
    'ltd': ('特急電車', '白い車体に青い帯の、先が丸くのびた特急電車です。'),
    'ltdA': ('特急電車', 'クリーム色の車体に、やさしい赤だいだいの帯の特急電車です。先はまるく、少し短めです。'),
    'ltdB': ('特急電車', '白い車体に、空色の窓まわりと青い線の特急電車です。'),
    'ltdC': ('特急電車', 'やわらかい黄色と白の車体に、茶色の線の特急電車です。'),
    'com': ('通勤電車', 'ぎん色の車体に青緑の帯の、ドアがたくさんある通勤電車です。'),
    'loc': ('ローカル線の電車', '白と水色の、2両だけの小さな電車です。'),
    'kan': ('観光列車', 'こい赤色の車体に大きな窓の、けしきを楽しむ観光列車です。'),
    'dmu': ('ディーゼルカー', '電気ではなくエンジンで走る、1両だけのディーゼルカーです。'),
    'ngt': ('夜行列車', 'こい青色に白い線の、夜どおし走る夜行列車です。'),
}

# the types' data and builder (JS), inserted after the station's own train is built
# each type's data (JS object entries); only the chosen types go into the page
TYPES = {
 'ltd': r"""ltd:{v:{stripes:[[.10,.146,'#f3f3ef'],[.146,.156,'#c8283a'],[.156,.160,'#f3f3ef'],[.160,.234,'#1f3768'],[.234,.245,'#f3f3ef']],eaves:'#f3f3ef',roof:'#d9dbdd',under:'#3a3d42',cap:'#f3f3ef',frame:'#1f3768',wy:[.170,.226],dw:[.176,.222],
   nose:{d:.105,wf:.42,p:2,drop:.30},skirt:'#3a3d42',skirtY:.072,doorLeaf:'#eceee9',doorRing:'#55595e'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:c=>c<0?[.165]:[-.165],dw:.022,win:[.170,.226,.052,.009],sk:[.084,.032],
   gl:[.172,.248,.04,.6],face:(F,FS,Y,zw,e)=>{FS('h'+e,.004,Y(.124),Y(.134),.014,.030);FS('t'+e,.004,Y(.112),Y(.120),.016,.028)},roof:()=>{}}""",
 # the express in the town's taste: the same build (3 cars, a rounded nose with a wrap-round windshield, one door a side a car), a shorter softer nose,
 # a front window on the nose's tip joining the side bands, the side bands carried round the front, pastel and warm colours (no dark navy)
 'ltdA': r"""ltdA:{v:{stripes:[[.10,.128,'#f5edd8'],[.128,.150,'#e46a4c'],[.150,.232,'#f5edd8'],[.232,.237,'#e46a4c'],[.237,.245,'#f5edd8']],eaves:'#f5edd8',roof:'#c2b9ad',under:'#55504b',cap:'#f5edd8',frame:'#c9bfb0',wy:[.170,.226],dw:[.176,.222],
   nose:{d:.08,wf:.5,p:2,drop:.2},skirt:'#6b645d',skirtY:.072,doorLeaf:'#efe8d6',doorRing:'#8f877d'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:c=>c<0?[.165]:[-.165],dw:.024,win:[.172,.226,.05,.009],sk:[.064,.024],
   gl:[.180,.228,0,.55],face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.128),Y(.150),-zw,zw,'#e46a4c');F('cg',.004,Y(.184),Y(.226),-zw+.011,zw-.011);FS('h'+e,.005,Y(.133),Y(.145),.014,.028);FS('t'+e,.005,Y(.110),Y(.119),.016,.027)},roof:()=>{}}""",
 'ltdB': r"""ltdB:{v:{stripes:[[.10,.140,'#f7f7f2'],[.140,.150,'#6fb3dc'],[.150,.160,'#f7f7f2'],[.160,.234,'#a9d6ee'],[.234,.245,'#f7f7f2']],eaves:'#f7f7f2',roof:'#c3ccd2',under:'#4f5459',cap:'#f7f7f2',frame:'#8fbcd6',wy:[.170,.226],dw:[.176,.222],
   nose:{d:.09,wf:.46,p:2,drop:.24},skirt:'#7f8a92',skirtY:.072,doorLeaf:'#eef0ec',doorRing:'#7d8a94'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:c=>c<0?[.165]:[-.165],dw:.024,win:[.172,.226,.05,.009],sk:[.072,.026],
   gl:[.178,.228,0,.55],face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.140),Y(.150),-zw,zw,'#6fb3dc');F('b',.003,Y(.160),Y(.234),-zw,zw,'#a9d6ee');F('cg',.005,Y(.182),Y(.226),-zw+.011,zw-.011);FS('h'+e,.005,Y(.124),Y(.136),.014,.028);FS('t'+e,.005,Y(.110),Y(.118),.016,.026)},roof:()=>{}}""",
 'ltdC': r"""ltdC:{v:{stripes:[[.10,.150,'#f6d47a'],[.150,.158,'#8a5a3a'],[.158,.245,'#faf6ea']],eaves:'#faf6ea',roof:'#c4b6a6',under:'#5a4c40',cap:'#faf6ea',frame:'#b59a7a',wy:[.170,.226],dw:[.176,.222],
   nose:{d:.085,wf:.52,p:2.2,drop:.22},skirt:'#7a6a5c',skirtY:.072,doorLeaf:'#f3ecd8',doorRing:'#8a7a6a'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:c=>c<0?[.165]:[-.165],dw:.024,win:[.172,.226,.05,.009],sk:[.068,.024],
   gl:[.180,.228,0,.55],face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.10),Y(.150),-zw,zw,'#f6d47a');F('b',.003,Y(.150),Y(.158),-zw,zw,'#8a5a3a');F('cg',.004,Y(.184),Y(.226),-zw+.011,zw-.011);FS('h'+e,.005,Y(.128),Y(.140),.014,.028);FS('t'+e,.005,Y(.112),Y(.120),.016,.027)},roof:()=>{}}""",
 'com': r"""com:{v:{stripes:[[.10,.150,'#c4c9ce'],[.150,.163,'#14998c'],[.163,.245,'#c4c9ce']],eaves:'#c4c9ce',roof:'#9ca2a8',under:'#34373c',cap:'#c4c9ce',frame:'#8e959b',wy:[.168,.228],dw:[.172,.224],
   nose:{d:.012,wf:.96,p:3,drop:.02},skirt:'#34373c',skirtY:.068,doorLeaf:'#b7bdc2',doorRing:'#5a6066'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:()=>[-.135,0,.135],dw:.032,win:[.168,.228,.036,.008],sk:[.03,.006],
   face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.165),Y(.248),-zw+.001,zw-.001,'#24282d');F('b',.004,Y(.150),Y(.163),-zw,zw,'#14998c');F('cg',.006,Y(.176),Y(.232),-zw+.01,zw-.01);F('b',.006,Y(.236),Y(.245),-.03,.03,'#111418');
     FS('h'+e,.005,Y(.124),Y(.137),.046,.066);FS('t'+e,.005,Y(.124),Y(.137),.026,.040)},roof:(cxc,pan)=>acU(cxc+(pan?.11:0),pan?.08:.13,.05,.014,'#c9ccce')}""",
 'loc': r"""loc:{v:{stripes:[[.10,.158,'#3f8fd0'],[.158,.245,'#f3f3ef']],eaves:'#f3f3ef',roof:'#7d8287',under:'#34373c',cap:'#f3f3ef',frame:'#a9b0b6',wy:[.168,.226],dw:[.176,.222],
   nose:{d:.02,wf:.93,p:3,drop:.03},skirt:'#34373c',skirtY:.068,doorLeaf:'#b4b9be',doorRing:'#2a2c30'},cars:[[-.21,-1,1],[.21,1]],dr:()=>[-.15,.15],dw:.026,win:[.168,.226,.034,.009],sk:[.03,.006],
   face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.10),Y(.158),-zw,zw,'#3f8fd0');F('cg',.006,Y(.176),Y(.228),-.017,.017);FS('cg',.006,Y(.176),Y(.228),.025,zw-.008);
     FS('h'+e,.006,Y(.126),Y(.140),.040,.058);FS('t'+e,.006,Y(.126),Y(.140),.062,zw-.004)},roof:cxc=>[-.13,.1].forEach(x=>acU(cxc+x,.03,.04,.012,'#c9ccce'))}""",
 'kan': r"""kan:{v:{stripes:[[.10,.132,'#7a1d24'],[.132,.137,'#c9a24a'],[.137,.245,'#7a1d24']],eaves:'#7a1d24',roof:'#3a3c40',under:'#2d2f33',cap:'#7a1d24',frame:'#2a2a2c',wy:[.146,.240],dw:[.172,.224],
   nose:{d:.075,wf:.6,p:2.2,drop:.16},skirt:'#2d2f33',skirtY:.072,doorLeaf:'#8a2a2f',doorRing:'#2a2a2c'},cars:[[-.21,-1,1],[.21,1]],dr:c=>[c<0?.165:-.165],dw:.024,win:[.146,.240,.062,.007],sk:[.06,.022],
   gl:[.150,.252,.0,.78],face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.132),Y(.137),-zw,zw,'#c9a24a');FS('h'+e,.004,Y(.116),Y(.128),.020,.040);FS('t'+e,.004,Y(.104),Y(.112),.024,.036)},roof:()=>{}}""",
 'dmu': r"""dmu:{v:{stripes:[[.10,.116,'#2e6e4a'],[.116,.150,'#efe8d2'],[.150,.164,'#2e6e4a'],[.164,.245,'#efe8d2']],eaves:'#efe8d2',roof:'#8a8f94',under:'#2f3135',cap:'#efe8d2',frame:'#a8aeb3',wy:[.168,.226],dw:[.176,.222],
   nose:{d:.02,wf:.93,p:3,drop:.03},skirt:'#2f3135',skirtY:.068,doorLeaf:'#b4b9be',doorRing:'#2a2c30'},cars:[[0,2]],dr:()=>[-.15,.15],dw:.026,win:[.168,.226,.032,.009],sk:[.03,.006],
   face:(F,FS,Y,zw,e)=>{F('b',.003,Y(.150),Y(.164),-zw,zw,'#2e6e4a');F('b',.003,Y(.10),Y(.116),-zw,zw,'#2e6e4a');F('b',.0035,Y(.118),Y(.240),-.013,.013,'#e2dccb');F('cg',.006,Y(.182),Y(.228),-.009,.009);
     FS('cg',.006,Y(.176),Y(.228),.02,zw-.008);FS('h'+e,.006,Y(.126),Y(.140),.030,.048);FS('t'+e,.006,Y(.126),Y(.140),.054,.068)},
   /* no pantograph: a roof cooler, the engine's exhaust stack, and the engine under the floor */roof:cxc=>{acU(cxc-.08,.05,.045,.012,'#c9ccce');cyl('b',.0055,.03,10,'y',cxc+.06,roofY(0)+.012,.022,'#2b2d31');bx('b',cxc-.02,cxc+.09,.06,.102,-.07,.07,'#3b3f45')}}""",
 'ngt': r"""ngt:{v:{stripes:[[.10,.110,'#1d2a5a'],[.110,.114,'#f3f3ef'],[.114,.119,'#1d2a5a'],[.119,.123,'#f3f3ef'],[.123,.128,'#1d2a5a'],[.128,.132,'#f3f3ef'],[.132,.245,'#1d2a5a']],eaves:'#1d2a5a',roof:'#5b6068',under:'#2a2c30',cap:'#1d2a5a',frame:'#a7adb3',wy:[.166,.214],dw:[.172,.214],
   nose:{d:.045,wf:.72,p:2.4,drop:.022},skirt:'#2a2c30',skirtY:.068,doorLeaf:'#b4b9be',doorRing:'#2a2c30'},cars:[[-.42,-1],[0,0,1],[.42,1]],dr:c=>c<0?[.165]:[-.165],dw:.022,win:[.166,.214,.026,.013],sk:[.03,.006],
   face:(F,FS,Y,zw,e,xf)=>{FS('cg',.005,Y(.176),Y(.226),.022,zw-.006);F('b',.003,Y(.110),Y(.132),-zw,zw,'#f3f3ef');/* the round head mark */cyl('b',.016,.008,18,'x',xf,Y(.200),0,'#f1ede0');
     FS('h'+e,.005,Y(.140),Y(.152),.030,.046);FS('t'+e,.005,Y(.140),Y(.152),.012,.024)},roof:cxc=>[-.17,.03,.1,.17].forEach(x=>acU(cxc+x,.02,.03,.008,'#8d9298'))}""",
}
# --nightface: after the train's materials (MAT), which the station train and every type share
NF_A = "let TCtris=0,TCcalls=0;"
NFK = .3
NF = (r"/* [nightface] at night the body (b: skin, stripes, doors, fronts) and the running gear (w) give back a little of their own colour (NFK), so the train reads about as bright as "
      r"the town's walls at night instead of going dark; the tunnel's shade (tDark) still darkens it inside */"
      r"if(night){const NFK=%g;[MAT.b,MAT.w].forEach(m=>{const f=m.onBeforeCompile;m.onBeforeCompile=(sh,r)=>{if(f)f.call(m,sh,r);"
      r"sh.fragmentShader=sh.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*'+NFK.toFixed(3)+';')};"
      r"m.customProgramCacheKey=()=>'nf'+NFK+(f?'t':'')})}" "\n") % NFK

# the long nose's windshield, only when a chosen type has one (gl)
WSH = r"""
        if(T.gl){/* the windshield: a glass band 1.5 mm proud of the nose's sides and over its top, from T.gl[2] to T.gl[3] of the nose's length */const [ga,gb,ua,ub]=T.gl,N=[{x:cxc+s*XN,w:1,h:1},...nose(s)],ref=V3_(cxc,.18,0),P=(q,y,z)=>[q.x,YB+(y-YB)*q.h,z*(HW*q.w+.0015)];
          for(let k=0;k<N.length-1;k++){const u=k/(N.length-1);if(u<ua-1e-6||u>=ub)continue;const A=N[k],B_=N[k+1],yb=Math.min(gb,.245);[-1,1].forEach(z=>{tri('cg',P(A,ga,z),P(A,yb,z),P(B_,yb,z),'#fff',ref);tri('cg',P(A,ga,z),P(B_,yb,z),P(B_,ga,z),'#fff',ref)});
            /* over the top: along the roof's own profile (RP), 1.5 mm out */if(gb>.245)[-1,1].forEach(z=>{for(let r=0;r<RP.length-1;r++){const Q=(q,i)=>{const [zz,yy]=RP[i],f=zz/HW;return [q.x,YB+(yy-YB)*q.h+.0015*(1-f),z*(zz*q.w+.0015*f)]};tri('cg',Q(A,r),Q(A,r+1),Q(B_,r+1),'#fff',ref);tri('cg',Q(A,r),Q(B_,r+1),Q(B_,r),'#fff',ref)}})}}"""

JS = r"""
/* [traintypes] more kinds of train come in turn with this one: each type is built once, with the helpers above, to the same scale, layers and materials (the head and tail
   lights share theirs, so the lights above work for every type); V and the body's profile (HP, HC) are set to each type's livery in turn. A type is a group in tr (userData.ck:
   its card); the run's type changes only between runs, while the train waits out of sight. Every type is at most as long as this train (nose to nose 1.296), so the crossings keep their timing.
   cars: [centre, cab (-1/1 its end, 2 both ends, 0 none), pantograph]; dr: the doors' x on a car (a shared list, so a door patch adds them the same way on every type); dw: door width;
   win: [y0, y1, width, gap] of the side windows; face: the front's boxes (lights, windows, bands); gl (a long nose): its windshield band [y0, y1, from, to] along the nose */
{const TTD={%(types)s},
  TTS=%(sel)s,TC0=tr.children.slice(),TTG=[TC0],
  /* a window: frame (frame layer) and its glass (glass layer) */pane=(cxc,x0,x1,y0,y1)=>{const f=.003;bxS('b',cxc+x0,cxc+x1,y0,y1,.0825,L1,V.frame);bxS('gl',cxc+x0+f,cxc+x1-f,y0+f,y1-f,.086,L2,'#fff')},
  mrg=(G,TL)=>{Object.keys(MAT).forEach(k=>{const L=(GE[k]||[]).map(scl),R=RW[k];if(R&&R.p.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(R.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(R.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(R.c,3));L.push(scl(g))}
    (GN[k]||[]).forEach(g=>L.push(g));if(!L.length)return;const g=BGU.mergeGeometries(L,false);g.translate(0,0,TZ);g.computeBoundingSphere();const m=new THREE.Mesh(g,MAT[k]);%(mesh)s})},
  clr=()=>[GE,GN,RW].forEach(D=>Object.keys(D).forEach(k=>delete D[k]));
  clr();TTS.forEach(id=>{const T=TTD[id],G=new THREE.Group();G.userData.train=1;G.userData.ck='train_'+id;tr.add(G);const TL=[G];TTG.push(TL);Object.assign(V,T.v);%(ho)s
    HP.length=2;HC.length=1;HC[0]=V.under;V.stripes.forEach(s=>{HP.push([HW,s[1]]);HC.push(s[2])});RP.slice(1).forEach((p,i)=>{HP.push(p);HC.push(i?V.roof:V.eaves)});
    const ND=V.nose.d,XN=.228-ND;
    T.cars.forEach(([cxc,cab,pan],ci)=>{const cabs=cab===2?[-1,1]:cab?[cab]:[],nose=sd=>{const o=[],K=9,{wf,p,drop}=V.nose;for(let k=1;k<=K;k++){const u=k/K;o.push({x:cxc+sd*(XN+ND*u),w:wf+(1-wf)*Math.pow(1-Math.pow(u,p),1/p),h:1-drop*u*u})}return o};
      const S=[];if(cabs.includes(-1))S.push(...nose(-1).reverse());S.push({x:cxc-(cabs.includes(-1)?XN:.2),w:1,h:1},{x:cxc+(cabs.includes(1)?XN:.2),w:1,h:1});if(cabs.includes(1))S.push(...nose(1));
      /* doors first (the platform side's doorways are cut out of the loft drawn after them), then windows filling the spaces between them (and the cabs' driver's windows) */
      const D=T.dr(cab===2?0:cab),hw=T.dw/2;D.forEach(x=>door(cxc,x,T.dw));loft(S,cxc,V.cap);%(lamp)s
      {const [y0,y1,ww,gp]=T.win,lo=cabs.includes(-1)?-XN+.034:-.19,hi=cabs.includes(1)?XN-.034:.19,cut=[lo-gp,...D.flatMap(x=>[x-hw-.007,x+hw+.007]).sort((a,b)=>a-b),hi+gp];
        for(let i=0;i<cut.length;i+=2){const a=cut[i]+gp,b=cut[i+1]-gp,n=Math.floor((b-a+gp)/(ww+gp));if(n<1)continue;const w=Math.min(ww*1.6,(b-a+gp)/n-gp),s0=a+(b-a-(n*w+(n-1)*gp))/2;for(let k=0;k<n;k++)pane(cxc,s0+k*(w+gp),s0+k*(w+gp)+w,y0,y1)}}
      cabs.forEach(s=>{const a=s*(XN-.028),b=s*(XN-.008);bxS('cg',cxc+Math.min(a,b),cxc+Math.max(a,b),V.wy[0]+.004,Math.min(V.wy[1],.228),.086,L2,'#fff');
        const xf=cxc+s*(XN+ND),hf=1-V.nose.drop,Y=y=>YB+(y-YB)*hf,zw=V.nose.wf*HW-.003,e=s<0?0:1,F=(k,l,y0,y1,z0,z1,c)=>bx(k,Math.min(xf-s*l*.9,xf+s*l),Math.max(xf-s*l*.9,xf+s*l),y0,y1,z0,z1,c),FS=(k,l,y0,y1,za,zb,c)=>{F(k,l,y0,y1,za,zb,c);F(k,l,y0,y1,-zb,-za,c)};%(wsh)s
        T.face(F,FS,Y,zw,e,xf);
        {/* the skirt under the front (T.sk: from and to, back from the nose's tip; a long nose's under its wider part) */const [k0,k1]=T.sk;bx('b',Math.min(xf-s*k0,xf-s*k1),Math.max(xf-s*k0,xf-s*k1),V.skirtY,.104,-.064,.064,V.skirt)}{const c0=xf-s*.024,c1=xf+s*.006;bx('b',Math.min(c0,c1),Math.max(c0,c1),V.skirtY+.016,V.skirtY+.028,-.009,.009,'#2a2c30')}});
      [[-.075,-.035,.064,.06],[-.028,.02,.07,.065],[.028,.08,.06,.05]].forEach(([a,b,y,zw],i)=>bx('b',cxc+a,cxc+b,y,.102,-zw,zw,i===1?'#4a4e54':'#3b3f45'));
      NS=true;const YBs=Y0+(YB-Y0)*SC;[-1,1].forEach(b=>{const bxc=cxc+b*.13;[-1,1].forEach(z=>{bx('b',bxc-.036,bxc+.036,.047,.071,z*.0755,z*.0815,'#2b2d31');[-1,1].forEach(a=>{cyl('w',.017,.008,14,'z',bxc+a*.022,.056,z*.07,'#2e3034');bx('b',bxc+a*.022-.007,bxc+a*.022+.007,.05,.063,z*.0815,z*.0855,'#3c3f44')});cyl('b',.0045,.012,8,'y',bxc,.077,z*.06,'#55585d')});
        bx('b',bxc-.012,bxc+.012,.066,YBs+.002,-.078,.078,'#2b2d31');[-1,1].forEach(a=>cyl('w',.004,.156,8,'z',bxc+a*.022,.056,0,'#3a3c40'))});NS=false;
      if(ci<T.cars.length-1){const a=cxc+.196,b=cxc+.224;bx('b',a,b,.122,.238,-.056,.056,'#2d2f33');[.205,.215].forEach(x=>bx('b',cxc+x-.0015,cxc+x+.0015,.12,.24,-.059,.059,'#202226'))}
      /* roof: the pantograph where the car has one, then the type's own roof things */
      if(pan)panto(cxc-.06);T.roof(cxc,pan)});
    %(slide)smrg(G,TL);clr()});
  /* the run's type: the runs are counted as they come (a jump in time keeps the count), so a town shows its types in the same order from when it is built; with no open end the first type stands at the platform */
  {const n=TTS.length,ROT=n>1?TTS.flatMap((_,i)=>[0,1+(i+(T.seed>>>0))%%n]):[1,0];let rk=null,ri=0,sh=-1;anim.push(t=>{const k=Math.floor(t/PER);if(rk!==null&&k===rk+1)ri++;rk=k;const y=oN||oP?ROT[ri%%ROT.length]:ROT[0];if(y!==sh){sh=y;TTG.forEach((a,j)=>a.forEach(o=>{o.visible=j===y}))}})}}"""

A1 = "\ntr.position.y=NTY;\n"
A2 = "{const tr=up.find(q=>q.userData.train);if(tr){fol(tr);return 'train'}}"
B2 = "{const tr=up.find(q=>q.userData.train);if(tr){fol(tr);return tr.userData.ck||'train'}}"
# the station train's card: one line, the new types' cards follow it (their first line their own, the rest as the station train's)
CARD_RE = re.compile(r"\n      train:\{t:'電車',l:\['[^']*',(.*)\]\},\n")

# with the opening doors (in main, or fix_traindoor.py's output: apply that first): the types' doors open as the station train's do. Each type's doorways are its own (HO is emptied per type, so its loft is cut
# only at its own doors); the moving leaves (L/G keys, userData.dk) go straight into tr, where the door animation looks for them, and are shown and hidden with their type
DOOR_MARK = "HO=[]/* [traindoor]"
LAMP_MARK = "MAT.lp=TM("  # variants 2 and 3: the side lamps
LAMP = ("/* [traindoor] a car with no door on its +x half (where the side lamp goes) gets its lamp over its door */"
        "if(!D.some(x=>x>0)){const x=D[0];bx('b',cxc+x-.0055,cxc+x+.0055,.236,.244,.0845,.0875,'#c7ccd0');bx('lp',cxc+x-.0035,cxc+x+.0035,.2375,.2425,.087,.0895,'#fff')}")
DOOR = {'slide': "/* the leaves slide their own door's width (the station train's .026; dk: the way and how far, in .026s) */if(T.dw!==.026)[-1,1].forEach(s=>['L','G'].forEach(c=>{const a=c+s,b=c+s*T.dw/.026;if(GE[a]){GE[b]=GE[a];delete GE[a];MAT[b]=MAT[a]}}));", 'ho': "HO.length=0;", 'mesh': "m.castShadow=k!=='in';m.receiveShadow=k==='b'||k==='in';if(/^[LG]/.test(k)){m.userData.dk=+k.slice(1);tr.add(m);TL.push(m)}else G.add(m)"}
PLAIN = {'slide': "", 'ho': "", 'mesh': "m.castShadow=true;m.receiveShadow=k==='b';G.add(m)"}


def night(t):
    if t.count(NF_A) != 1:
        sys.exit('anchor x%d: %s' % (t.count(NF_A), NF_A))
    return t.replace(NF_A, NF + NF_A)


def apply(t, sel):
    js = JS % dict(types=','.join(TYPES[k] for k in sel), sel=json.dumps(sel), wsh=WSH if any('gl:[' in TYPES[k] for k in sel) else '', lamp=LAMP if LAMP_MARK in t else '', **(DOOR if DOOR_MARK in t else PLAIN))
    m = CARD_RE.findall(t)
    if len(m) != 1:
        sys.exit('anchor x%d: the train card' % len(m))
    A3 = CARD_RE.search(t).group(0)
    cards = ''.join("      train_%s:{t:'%s',l:['%s',%s]},\n" % (k, CARD[k][0], CARD[k][1], m[0]) for k in sel)
    for o, n in ((A1, A1.rstrip('\n') + js + '\n'), (A2, B2), (A3, A3 + cards)):
        if t.count(o) != 1:
            sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--types')
p.add_argument('--nightface', action='store_true')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for k in KEYS:
        apply(t, [k])
        apply(night(t), [k])
    apply(t, ['com', 'ltdA'])
    apply(t, KEYS)
    night(t)
    print('check ok')
    sys.exit()
sel = [k for k in (a.types or '').split(',') if k]
if (not sel and not a.nightface) or any(k not in KEYS for k in sel) or len(set(sel)) != len(sel):
    sys.exit('give --types a[,b,...] from ' + ','.join(KEYS) + ', and/or --nightface')
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
if a.nightface:
    t = night(t)
open(o, 'w', encoding='utf8').write(apply(t, sel) if sel else t)
print('wrote', o)
