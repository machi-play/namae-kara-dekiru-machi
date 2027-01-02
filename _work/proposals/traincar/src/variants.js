/* [traincar] the four designs. Heights in the car's frame (floor/door sill .117 = the platform deck; body .10-.245, roof to .2736). x relative to a car's centre (car .4 long).
   side(): doors and windows on both sides; face(): the cab front on its flat face (layers .0025 / .005 / .0075 in front of it); roofGear(): roof units and pantographs (on the right-hand car) */
const TCVAR=(()=>{const FS=(F,k,l0,l1,y0,y1,za,zb,c)=>{F(k,l0,l1,y0,y1,za,zb,c);F(k,l0,l1,y0,y1,-zb,-za,c)};
  const wS=(win,c,s,a,b,n,o)=>s>0?win(c,a,b,n,o):win(c,-b,-a,n,o);
  const band=stc||'#2f9e5a',SIL='#c9cdd2',RED='#b2343d',CRM='#efe3bd',IVO='#f1eee4',GRN='#2f7a4c',YEL='#efc23a',WHT='#f3f3f0',ACC='#e0562a';
  return [null,
  /* 1: stainless commuter, line-colour bands (the town's own colour), black face, four doors a side, two pantographs */
  {stripes:[[.10,.112,'#5d6167'],[.112,.150,SIL],[.150,.161,band],[.161,.229,SIL],[.229,.236,band],[.236,.245,SIL]],eaves:SIL,roof:'#aeb3b9',under:'#3a3d42',cap:SIL,
   metal:.35,rough:.38,frame:'#2b2f35',door:'#d4d7db',ringW:.0015,doorBand:[[.150,.161,band]],wy:[.164,.226],dw:[.168,.222],nose:{d:.03,wf:.92,p:6,drop:.006},crew:[.004,.016],crewCol:'#d4d7db',skirt:'#2e3135',
   side:(c,cab,{door,win,sled})=>{[-.15,-.05,.05,.15].forEach(x=>door(c,x,.028));win(c,-.034,.034,2);[-1,1].forEach(s=>{wS(win,c,s,.066,.134,2);if(s!==cab)wS(win,c,s,.17,.192,1)});sled(c,-.115,-.085)},
   face:({s,wf,Y,F,e})=>{const zw=wf-.004;F('cg',-.004,.0025,Y(.166),Y(.242),-zw,zw);F('b',-.004,.0025,Y(.150),Y(.161),-zw,zw,band);
     F('b',-.004,.005,Y(.226),Y(.240),-.037,.037,'#1b1d20');F('led',-.004,.0075,Y(.228),Y(.238),-.034,-.013,'#46d17e');F('led',-.004,.0075,Y(.228),Y(.238),-.010,.034,'#ffb63a');
     F('b',-.004,.005,Y(.172),Y(.219),-.0015,.0015,'#30353b');
     FS(F,'h'+e,-.004,.005,Y(.130),Y(.142),.028,.047);FS(F,'t'+e,-.004,.005,Y(.130),Y(.142),.051,.064)},
   roofGear:(c,ci,{acU,panto})=>{if(ci<2)acU(c,.11,.07,.018,'#b7bcc2');else{acU(c,.06,.07,.018,'#b7bcc2');panto(c-.1,-1);panto(c+.09,1)}}},
  /* 2: regional line, friendly rounded face, ivory with a green skirt band and a yellow line, two doors a side */
  {stripes:[[.10,.145,GRN],[.145,.151,YEL],[.151,.245,IVO]],eaves:IVO,roof:'#8f959b',under:'#33363a',cap:IVO,
   frame:'#3a3f44',door:IVO,doorSplit:[[.117,.145,GRN],[.145,.151,YEL],[.151,.233,IVO]],wy:[.163,.226],dw:[.170,.222],nose:{d:.05,wf:.62,p:2,drop:.03},crew:[.004,.014],crewCol:IVO,skirt:'#3a3d42',
   side:(c,cab,{door,win,sled})=>{[-.115,.115].forEach(x=>door(c,x,.03));win(c,-.092,-.036);win(c,-.028,.028);win(c,.036,.092);[-1,1].forEach(s=>{if(s===cab)wS(win,c,s,.136,.156,1);else wS(win,c,s,.136,.19,2)});sled(c,-.13,-.1)},
   face:({s,xf,wf,Y,F,cyl,e})=>{const zw=wf-.003;F('b',-.004,.0025,.096,Y(.145),-zw,zw,GRN);F('b',-.004,.0025,Y(.145),Y(.151),-zw,zw,YEL);
     F('cg',-.004,.0025,Y(.172),Y(.234),-.044,.044);F('b',-.004,.0025,Y(.238),Y(.25),-.026,.026,'#1b1d20');F('led',-.004,.005,Y(.2405),Y(.2475),-.023,.023,'#ffb63a');
     [-1,1].forEach(z=>{cyl('b',.0085,.0065,14,'x',xf-s*.00075,Y(.16),z*.03,'#3a3d42');cyl('h'+e,.0062,.0075,14,'x',xf+s*.00125,Y(.16),z*.03,'#fff');cyl('t'+e,.0042,.0075,10,'x',xf+s*.00125,Y(.16),z*.0445,'#fff')})},
   roofGear:(c,ci,{acU,panto})=>{if(ci<2)acU(c,.09,.06,.016,'#d9dcdf');else{panto(c-.07,-1);acU(c+.06,.09,.06,.016,'#d9dcdf')}}},
  /* 3: national-railways express style, cream window band on red, two-tier windows, a rounded cab with a front gangway door and a headlight on the roof, a diamond pantograph */
  {stripes:[[.10,.162,RED],[.162,.232,CRM],[.232,.245,RED]],eaves:RED,roof:'#66696d',under:'#2f3135',cap:RED,
   frame:'#b9bec2',twoTier:true,door:RED,doorLeaf:'#b4b9be',wy:[.168,.226],dw:[.176,.222],nose:{d:.045,wf:.72,p:2.4,drop:.022},crew:[.004,.013],crewCol:RED,skirt:'#2f3135',skirtY:.068,
   side:(c,cab,{door,win})=>{[-.15,.15].forEach(x=>door(c,x,.026,{single:1}));for(let i=0;i<7;i++){const a=-.1225+i*.0355;win(c,a,a+.0285,1)}[-1,1].forEach(s=>{if(s!==cab)wS(win,c,s,.168,.19,1)})},
   face:({s,xf,wf,Y,F,cyl,e})=>{const zw=wf-.003;F('b',-.004,.0025,Y(.162),Y(.232),-zw,zw,CRM);
     F('b',-.004,.005,Y(.118),Y(.159),-.017,.017,RED);F('b',-.004,.005,Y(.159),Y(.24),-.017,.017,CRM);F('cg',-.004,.0075,Y(.182),Y(.226),-.0115,.0115);F('b',-.004,.0075,Y(.142),Y(.154),-.012,.012,'#f2efe6');
     FS(F,'cg',-.004,.005,Y(.176),Y(.226),.021,.054);FS(F,'t'+e,-.004,.005,Y(.128),Y(.14),.034,.047);
     cyl('b',.0105,.02,16,'x',xf-s*.008,.268,0,RED);cyl('h'+e,.0078,.0085,16,'x',xf+s*.00025,.268,0,'#fff')},
   roofGear:(c,ci,{acU,panto})=>{/* the pantograph on the middle car (モハ) */if(ci!==1)[-.15,-.075,0,.075,.15].forEach(x=>acU(c+x,.026,.04,.012,'#c9ccce'));else{panto(c-.06,1,'diamond');[.04,.1,.155].forEach(x=>acU(c+x,.026,.04,.012,'#c9ccce'))}}},
  /* 4: new local line, white with a black window band and big windows, a charcoal skirt and an orange line, a raked black face with slim LED lights, two pantographs */
  {stripes:[[.10,.128,'#3b3f45'],[.128,.134,ACC],[.134,.150,WHT],[.150,.155,ACC],[.155,.245,WHT]],eaves:WHT,roof:'#b5babf',under:'#33363a',cap:WHT,
   frame:'#1e2226',door:'#e6e7e6',doorSplit:[[.117,.128,'#3b3f45'],[.128,.134,ACC],[.134,.233,'#e6e7e6']],doorBand:[[.150,.155,ACC]],wy:[.159,.2335],dw:[.166,.226],nose:{d:.062,wf:.6,p:2.2,drop:.06},crew:[.003,.013],crewCol:WHT,skirt:'#55595f',glass:'#2a3540',
   side:(c,cab,{door,win,sled})=>{[-.13,0,.13].forEach(x=>door(c,x,.03));[-1,1].forEach(s=>{wS(win,c,s,.019,.111,2,{mu:.003});if(s!==cab)wS(win,c,s,.155,.192,1)});sled(c,-.08,-.05)},
   face:({s,wf,Y,F,e})=>{const zw=wf-.003;F('cg',-.004,.0025,Y(.150),Y(.236),-zw,zw);F('b',-.004,.0025,.096,Y(.128),-zw,zw,'#3b3f45');F('b',-.004,.0025,Y(.128),Y(.134),-zw,zw,ACC);F('b',-.004,.0025,Y(.140),Y(.145),-zw,zw,ACC);
     FS(F,'h'+e,-.004,.005,Y(.156),Y(.163),.026,.046);FS(F,'t'+e,-.004,.005,Y(.156),Y(.163),.008,.022);F('led',-.004,.005,Y(.222),Y(.231),-.03,.03,'#ffb63a');F('b',-.004,.005,Y(.172),Y(.214),-.0012,.0012,'#3a4048')},
   roofGear:(c,ci,{acU,panto})=>{if(ci<2)acU(c,.1,.066,.017,'#e4e6e8');else{acU(c,.06,.066,.017,'#e4e6e8');panto(c-.1,-1);panto(c+.09,1)}}}]})();
