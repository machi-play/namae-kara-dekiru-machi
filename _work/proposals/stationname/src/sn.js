/* [stationname] the station's name, drawn four ways (this page only). SNV: 0 = the app unchanged, 1..4 the proposals. Everything new is marked userData.np for the checker. */
const SNV=(window.__SN||{}).v|0;window.__snFoc=window.__snFoc||{};window.__snTxt=window.__snTxt||[];
/* the app's own lettering (Zen Maru Gothic first), then the phone's gothic; a mincho for the old wooden board */
const SNF='"Zen Maru Gothic","Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP","Yu Gothic",Meiryo,sans-serif',SNM='"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","IPAMincho",serif';
/* readings for a station named after the town's first character (a small table for this page; a kana name reads as itself) */
const SNR=(()=>{const o={};'旅たび,駅えき,路みち,道みち,通とおり,進しん,連れん,途と,軌き,山やま,川かわ,田た,中なか,本もと,木き,林はやし,森もり,花はな,桜さくら,春はる,夏なつ,秋あき,冬ふゆ,空そら,海うみ,星ほし,月つき,日ひ,雪ゆき,雲くも,風かぜ,光ひかり,大おお,小こ,高たか,美み,愛あい,結ゆい,優ゆう,心こころ,健けん,翔しょう,太た,一いち,東ひがし,西にし,南みなみ,北きた,金かね,石いし,竹たけ,松まつ,梅うめ,藤ふじ,菊きく,葉は,草くさ,野の,原はら,岡おか,丘おか,島しま,浜はま,港みなと,橋はし,池いけ,湖みずうみ,滝たき,谷たに,坂さか,宮みや,城しろ,寺てら,村むら,町まち,京きょう,和わ,平ひら,安やす,吉よし,幸さち,福ふく,宝たから,玉たま,千ち,百もも,翼つばさ,蓮はす,葵あおい,凛りん,陸りく,湊みなと,蒼あお,青あお,赤あか,白しろ,緑みどり,紅べに,朝あさ,夕ゆう,夜よる,虹にじ,鳥とり,鶴つる,亀かめ,鹿しか,熊くま,犬いぬ,馬うま,龍たつ,竜たつ,虎とら,鷹たか,泉いずみ,清きよ,新しん,古ふる,若わか,正まさ,真ま,直なお,智とも,明あけ,晴はる,里さと,恵めぐみ,奈な,菜な,佐さ,伊い,加か,鈴すず,井い,上うえ,下しも,前まえ,長なが,永なが,久ひさ,浅あさ,深ふか,広ひろ,拓たく,実みのり,豊ゆたか,穂ほ,稲いな,麦むぎ,茶ちゃ,椿つばき,楓かえで,柚ゆず,桃もも,栗くり,灯あかり,火ひ,水みず,波なみ,潮しお,汐しお,渚なぎさ,岬みさき,舟ふね,船ふね,帆ほ,音おと,歌うた,夢ゆめ,希のぞみ,望のぞみ,誠まこと,勇いさむ,文ふみ,玲れい,華はな,香か,咲さき,彩あや,悠はるか,遥はるか,翠みどり,碧みどり,瑞みず,樹いつき,杉すぎ,秀ひで,栄さかえ,雅みやび,良よし,中央ちゅうおう'.split(',').forEach(s=>{const m=s.match(/^([^ぁ-ゖ]+)(.+)$/);if(m)o[m[1]]=m[2]});return o})();
const snKana=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));
const snRead=n=>/^[ぁ-ゖァ-ヺー]+$/.test(n)?snKana(n):SNR[n]||'';
/* kana to Hepburn romaji, long o and u with a macron, as the station boards write them */
const snRoma=k=>{if(!k)return'';const Y={きゃ:'kya',きゅ:'kyu',きょ:'kyo',しゃ:'sha',しゅ:'shu',しょ:'sho',ちゃ:'cha',ちゅ:'chu',ちょ:'cho',にゃ:'nya',にゅ:'nyu',にょ:'nyo',ひゃ:'hya',ひゅ:'hyu',ひょ:'hyo',みゃ:'mya',みゅ:'myu',みょ:'myo',りゃ:'rya',りゅ:'ryu',りょ:'ryo',ぎゃ:'gya',ぎゅ:'gyu',ぎょ:'gyo',じゃ:'ja',じゅ:'ju',じょ:'jo',びゃ:'bya',びゅ:'byu',びょ:'byo',ぴゃ:'pya',ぴゅ:'pyu',ぴょ:'pyo'};
  const S='あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ',R='a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa o n ga gi gu ge go za ji zu ze zo da ji zu de do ba bi bu be bo pa pi pu pe po'.split(' ');
  let o='';for(let i=0;i<k.length;i++){const two=k.slice(i,i+2);if(Y[two]){o+=Y[two];i++;continue}if(k[i]==='っ'){const nx=k[i+1]&&(Y[k.slice(i+1,i+3)]||R[S.indexOf(k[i+1])]);if(nx)o+=nx[0]==='c'?'t':nx[0];continue}if(k[i]==='ー'){o+='-';continue}const j=S.indexOf(k[i]);o+=j>=0?R[j]:''}
  o=o.replace(/n(?=[bmp])/g,'m').replace(/ou|oo/g,'ō').replace(/uu/g,'ū').replace(/o-/g,'ō').replace(/u-/g,'ū').replace(/-/g,'');return o.charAt(0).toUpperCase()+o.slice(1)};
/* the stations either side: generic local names picked by the town's seed; a side where the line ends at a buffer stop has none */
const SNNB=[['本町','ほんまち'],['東町','ひがしまち'],['西が丘','にしがおか'],['北野','きたの'],['南台','みなみだい'],['新町','しんまち'],['宮前','みやまえ'],['桜木','さくらぎ'],['大橋','おおはし'],['松原','まつばら'],['川口','かわぐち'],['森下','もりした'],['上野原','うえのはら'],['青葉台','あおばだい'],['中島','なかじま'],['山下','やました']];
/* text on a board: a canvas at 1024 px across (crisp at the close view), redrawn once the app's font has its glyphs */
const snTex=(w,h,draw,px=1024)=>{const c=document.createElement('canvas');c.width=px;c.height=Math.max(32,Math.round(px*h/w));const x=c.getContext('2d'),tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
  const paint=()=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);draw(x,c.width,c.height);tx.needsUpdate=true};paint();
  if(document.fonts&&document.fonts.load)Promise.all(['900','700'].map(wt=>document.fonts.load(`${wt} 64px "Zen Maru Gothic"`,'あ駅'+(window.__snTxtAll||'')))).then(paint,()=>{});return tx};
/* fit one line of text into maxW at size sz (shrinks, never stretches); align l/c/r */
const snT=(x,t,cx,cy,sz,maxW,col,wt='900',al='center',fam=SNF)=>{if(!t)return;let s=sz;x.font=`${wt} ${s}px ${fam}`;while(s>6&&x.measureText(t).width>maxW){s-=2;x.font=`${wt} ${s}px ${fam}`}x.fillStyle=col;x.textAlign=al;x.textBaseline='middle';x.fillText(t,cx,cy);return s};
/* text plane on a board face: dz from the board's centre along its facing (>= 2.5 mm off the face), ry 0 faces +z */
const snFace=(tx,w,h,x0,y0,z0,ry,glow,warm)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial(Object.assign({map:tx,roughness:.55,metalness:0},glow>0?{emissive:warm?'#ffe2b8':'#ffffff',emissiveMap:tx,emissiveIntensity:glow}:{})));
  m.position.set(x0,y0,z0);m.rotation.y=ry;m.receiveShadow=true;m.userData.np=1;g.add(m);return m};
const snB=(...a)=>{const m=B(...a);m.userData.np=1;return m},snC=(...a)=>{const m=CY(...a);m.userData.np=1;return m};
/* how brightly a board glows: lit boards (internally lit, as on JR platforms) modestly at dusk and night; unlit ones only catch a little lamp light */
/* a frame round a board: bars fw wide that stand 3.5 mm proud of both faces, so each text plane (2.5 mm off the face) sits inside it, edge to edge */
const snFrame=(w,h,t,cx,y0,z0,col,fw=.004)=>{const d=t+.007;snB(w+fw*2,fw,d,col,cx,y0-fw,z0);snB(w+fw*2,fw,d,col,cx,y0+h,z0);[-1,1].forEach(s=>snB(fw,h,d,col,cx+s*(w/2+fw/2),y0,z0))};
const snGlow=k=>!lit?0:k==='lit'?(night?.62:.42):(night?.26:.16);
/* register a text block for the legibility probe: centre and glyph height in the group's frame */
const snProbe=(id,x0,y0,z0,hh,nx)=>{g.updateMatrix();window.__snTxt.push({id,p:new THREE.Vector3(x0,y0,z0).applyMatrix4(g.matrix),n:new THREE.Vector3(0,0,nx).applyAxisAngle(new THREE.Vector3(0,1,0),g.rotation.y),h:hh,s:g.scale.x})};
const snDark=(c,l=.42)=>{const h=hex(c),L=(.299*h[0]+.587*h[1]+.114*h[2])/255;return L>l?mix(c,'#10141a',Math.min(.75,(L-l)*1.6+.18)):c};
function SNsetup(nm,stc){const rd=snRead(nm),ro=snRoma(rd),R=rng((T.seed^0x5a17)>>>0),a=Math.floor(R()*SNNB.length);let b=(a+1+Math.floor(R()*(SNNB.length-1)))%SNNB.length;
  const RL=curRef&&curRef.rail,nb=n=>n?{k:n[0],r:snRoma(n[1])}:null,neg=RL&&RL.neg&&RL.neg.end==='buffer'&&!RL.neg.cells.length?null:nb(SNNB[a]),pos=RL&&RL.pos&&RL.pos.end==='buffer'&&!RL.pos.cells.length?null:nb(SNNB[b]);
  window.__snTxtAll=nm+rd+'駅'+SNNB.map(s=>s[0]).join('');return {nm,rd,ro,neg,pos,col:snDark(stc)}}
/* ---- the boards ---- */
/* JR-style platform board (駅名標): white, kana above, kanji large, romaji, a band in the line's colour with the stations either side; both faces, each with its own left and right */
const snJR=(S,cx,y0,z0,w,h,big)=>{const t=.014,post='#5d646e';snB(w,h,t,'#f4f5f2',cx,y0,z0);snFrame(w,h,t,cx,y0,z0,post);
  [-1,1].forEach(s=>snC(.006,.006,y0+h+.004-.14,8,post,cx+s*(w/2+.0105),.14,z0));
  [1,-1].forEach(sd=>{const R=sd>0?S.pos:S.neg,L=sd>0?S.neg:S.pos,tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);const bh=H*.27;
      if(S.rd){snT(x,S.rd,W/2,H*(big?.12:.14),H*(big?.1:.13),W*.8,'#1d1f24','700');snT(x,S.nm,W/2,H*(big?.42:.44),H*(big?.4:.34),W*.9,'#14161a');snT(x,S.ro,W/2,H*.665,H*.08,W*.7,'#33373e','700')}
      else snT(x,S.nm,W/2,H*.4,H*.5,W*.9,'#14161a');
      x.fillStyle=S.col;x.fillRect(0,H-bh,W,bh);x.fillStyle='#ffffff';x.fillRect(W*.5-2,H-bh+bh*.18,4,bh*.64);
      const nb=(n,right)=>{if(!n)return;const X=right?W*.96:W*.04,ar=bh*.36;x.beginPath();if(right){x.moveTo(X,H-bh/2);x.lineTo(X-ar,H-bh/2-ar*.7);x.lineTo(X-ar,H-bh/2+ar*.7)}else{x.moveTo(X,H-bh/2);x.lineTo(X+ar,H-bh/2-ar*.7);x.lineTo(X+ar,H-bh/2+ar*.7)}x.fillStyle='#ffffff';x.fill();
        const tx0=right?X-ar*1.4:X+ar*1.4;snT(x,n.k,tx0,H-bh*.6,bh*.46,W*.3,'#ffffff','900',right?'right':'left');snT(x,n.r,tx0,H-bh*.2,bh*.2,W*.3,'#ffffff','700',right?'right':'left')};
      nb(L,false);nb(R,true)});
    snFace(tx,w,h,cx,y0+h/2,z0+sd*(t/2+.0025),sd>0?0:Math.PI,snGlow('lit'))});
  snProbe('platform',cx,y0+h*(S.rd?(1-(big?.42:.44)):.6),z0,h*(S.rd?(big?.4:.34):.5)*.88,1)};
/* hanging board under the canopy (吊り下げ駅名標) on two rods from the canopy's underside */
const snHang=(S,cx,y1,z0,w,h,under)=>{const t=.012,y0=y1-h;snB(w,h,t,'#f4f5f2',cx,y0,z0);snFrame(w,h,t,cx,y0,z0,'#5d646e',.003);[-1,1].forEach(s=>snC(.003,.003,under-.0005-y1-.003,6,'#5d646e',cx+s*w*.36,y1+.003,z0));
  [1,-1].forEach(sd=>{const R=sd>0?S.pos:S.neg,L=sd>0?S.neg:S.pos,tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);x.fillStyle=S.col;x.fillRect(0,0,W,H*.1);x.fillRect(0,H*.9,W,H*.1);
      if(S.rd){snT(x,S.rd,W/2,H*.24,H*.13,W*.5,'#1d1f24','700');snT(x,S.nm,W/2,H*.53,H*.4,W*.56,'#14161a');snT(x,S.ro,W/2,H*.79,H*.1,W*.5,'#33373e','700')}else snT(x,S.nm,W/2,H*.52,H*.56,W*.56,'#14161a');
      const nb=(n,right)=>{if(!n)return;const X=right?W*.975:W*.025,ar=H*.09;x.beginPath();x.moveTo(X,H*.5);x.lineTo(X+(right?-ar:ar),H*.5-ar*.8);x.lineTo(X+(right?-ar:ar),H*.5+ar*.8);x.fillStyle=S.col;x.fill();
        snT(x,n.k,right?X-ar*1.5:X+ar*1.5,H*.44,H*.17,W*.17,'#1d1f24','900',right?'right':'left');snT(x,n.r,right?X-ar*1.5:X+ar*1.5,H*.62,H*.08,W*.17,'#33373e','700',right?'right':'left')};nb(L,false);nb(R,true)});
    snFace(tx,w,h,cx,y0+h/2,z0+sd*(t/2+.0025),sd>0?0:Math.PI,snGlow('lit'))});
  snProbe('hanging',cx,y0+h*.47,z0,h*(S.rd?.4:.56)*.88,1)};
/* name plates on the canopy posts (柱の駅名板): white, the name down the plate, both sides of the post */
const snPillar=(S,px,pz,y0)=>{const w=.03,h=.11,t=.004;[1,-1].forEach(sd=>{const z0=pz+sd*(.014+t/2);snB(w,h,t,'#f4f5f2',px,y0,z0);snFrame(w,h,t,px,y0,z0,'#9aa0a6',.0025);
  const tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);x.fillStyle=S.col;x.fillRect(0,0,W,H*.06);const ch=[...S.nm],cs=Math.min(W*.86,H*.62/ch.length);ch.forEach((c,i)=>snT(x,c,W/2,H*.1+cs*(i+.5),cs,W*.92,'#14161a'));
    const kn=[...S.rd],ks=Math.min(W*.42,(H*.9-H*.12-cs*ch.length)/Math.max(1,kn.length));kn.forEach((c,i)=>snT(x,c,W/2,H*.14+cs*ch.length+ks*(i+.5),ks,W*.6,'#33373e','700'))},256);
  snFace(tx,w,h,px,y0+h/2,z0+sd*(t/2+.0025),sd>0?0:Math.PI,snGlow('lit')*.8)})};
/* the old JNR board (国鉄様式): hiragana large, a black rule, the kanji and romaji under it, the stations either side in hiragana; enamel, not lit */
const snJNR=(S,cx,y0,z0,w,h)=>{const t=.014,post='#3d4148';snB(w,h,t,'#f2f0e8',cx,y0,z0);snFrame(w,h,t,cx,y0,z0,post);[-1,1].forEach(s=>snC(.006,.006,y0+h+.004-.14,8,post,cx+s*(w/2+.0105),.14,z0));
  [1,-1].forEach(sd=>{const R=sd>0?S.pos:S.neg,L=sd>0?S.neg:S.pos,tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#f7f5ee';x.fillRect(0,0,W,H);x.strokeStyle='#1b1b1b';x.lineWidth=H*.025;x.strokeRect(x.lineWidth/2,x.lineWidth/2,W-x.lineWidth,H-x.lineWidth);
      const big=S.rd||S.nm;snT(x,big,W/2,H*.3,H*.4,W*.86,'#111111','700');x.fillStyle='#111111';x.fillRect(W*.04,H*.56,W*.92,H*.05);
      if(S.rd)snT(x,S.nm,W/2,H*.72,H*.17,W*.3,'#111111','700');snT(x,S.ro,W/2,H*.87,H*.08,W*.3,'#222222','700');
      const nb=(n,right)=>{if(!n)return;const X=right?W*.94:W*.06;snT(x,(right?'':'◀ ')+n.k+(right?' ▶':''),X,H*.74,H*.11,W*.32,'#111111','700',right?'right':'left');snT(x,n.r,X,H*.87,H*.065,W*.3,'#222222','700',right?'right':'left')};nb(L,false);nb(R,true)});
    snFace(tx,w,h,cx,y0+h/2,z0+sd*(t/2+.0025),sd>0?0:Math.PI,snGlow('unlit'),true)});
  snProbe('platform',cx,y0+h*.7,z0,h*.4*.85,1)};
/* a wooden name board resting on the entrance canopy's front edge (rural wooden stations), with two small lamps on arms over it */
const snWood=(S,zc,ytop)=>{const w=.4,h=.074,t=.012,y0=ytop+.0005,z0=zc-.0025;snB(w,h,t,'#8a5a32',0,y0,z0);snB(w+.014,.008,t+.006,'#5a3a22',0,y0+h,z0);
  const tx=snTex(w,h,(x,W,H)=>{const gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#d8b07c');gr.addColorStop(1,'#c4955d');x.fillStyle=gr;x.fillRect(0,0,W,H);x.strokeStyle='rgba(110,70,35,.28)';x.lineWidth=2;
    for(let i=0;i<9;i++){x.beginPath();const yy=H*(.08+i*.11);x.moveTo(0,yy);for(let q=0;q<=8;q++)x.lineTo(W*q/8,yy+Math.sin(q*1.7+i)*H*.02);x.stroke()}
    x.strokeStyle='#5a3a22';x.lineWidth=H*.06;x.strokeRect(x.lineWidth/2,x.lineWidth/2,W-x.lineWidth,H-x.lineWidth);
    const txt=[...(S.nm+'駅')].join(' ');snT(x,txt,W/2,H*.53,H*.72,W*.84,'#22160c','900','center',SNM)});
  snFace(tx,w,h,0,y0+h/2,z0+t/2+.0025,0,snGlow('unlit')*1.6,true);
  /* lamps on goosenecks from the board's top, shades over its face; they glow at dusk and night */
  const yt=y0+h+.008;[-1,1].forEach(s=>{const lx=s*.13;snB(.006,.03,.006,'#2b2e36',lx,yt,z0);snB(.006,.006,.04,'#2b2e36',lx,yt+.03,z0+.017);
    const sh=add(new THREE.CylinderGeometry(.007,.015,.014,12),lit?'#fff1cf':'#2b2e36',lx,yt+.03-.0065,z0+.04,lit?{emissive:'#ffcf80',emissiveIntensity:night?1.3:.9}:{},false);sh.userData.np=1;
    if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(lx,yt+.01,z0+.045);sp.scale.setScalar(night?.14:.1);g.add(sp)}});
  snProbe('facade',0,y0+h*.47,z0+t/2,h*.72*.8,1)};
/* the app's own white name sign on the wall, kept for 1 and 2 */
/* a double-sided name board standing on the station house's ridge (屋上の駅名看板), so the name reads from the street and from the line, over every other part of the station */
const snRoof=(S,zr,yr)=>{const w=.5,h=.12,t=.014,y0=yr+.045,post='#4a5058';snB(w,h,t,'#f4f5f2',0,y0,zr);snFrame(w,h,t,0,y0,zr,post,.005);
  [-1,1].forEach(s=>snC(.007,.007,y0-.005-yr,8,post,s*.17,yr,zr));
  [1,-1].forEach(sd=>{const tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);x.fillStyle=S.col;x.fillRect(0,H*.82,W,H*.18);snT(x,S.nm+'駅',W/2,H*.43,H*.7,W*.92,'#14161a');
      snT(x,S.ro?S.ro+' Station':'',W/2,H*.915,H*.12,W*.8,'#ffffff','700')});
    snFace(tx,w,h,0,y0+h/2,zr+sd*(t/2+.0025),sd>0?0:Math.PI,snGlow('lit'))});
  snProbe('roof',0,y0+h*.57,zr,h*.7*.85,1)};
/* a lit box sign standing on the entrance canopy's front edge (駅舎入口の看板), the name across it as large as it fits */
const snCanopy=(S,zc,ytop)=>{const w=.44,h=.115,t=.016,y0=ytop+.0005,z0=zc-.004;snB(w,h,t,'#e9ecef',0,y0,z0);snB(w+.008,.006,t+.004,'#4a5058',0,y0+h,z0);
  const tx=snTex(w,h,(x,W,H)=>{x.fillStyle='#ffffff';x.fillRect(0,0,W,H);x.fillStyle=S.col;x.fillRect(0,H*.84,W,H*.16);snT(x,S.nm+'駅',W/2,H*.44,H*.66,W*.9,'#14161a');snT(x,S.ro?S.ro+' Station':'',W*.97,H*.92,H*.11,W*.5,'#ffffff','700','right')});
  snFace(tx,w,h,0,y0+h/2,z0+t/2+.0025,0,snGlow('lit'));snProbe('facade',0,y0+h*.44,z0+t/2,h*.66*.85,1)};
