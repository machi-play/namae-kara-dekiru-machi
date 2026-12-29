#!/usr/bin/env python3
"""まちを送る (SNS sharing) for 「名前からできるまち」.

Every variant adds one share button and a share sheet. The picture is made by the app's own renderer (R3.lens: the town drawn
at the picture's size, from the starting view's distance, turned to the side the view faces now), laid out on a 2D canvas with
WHY the town came from the name (each character and what it made, the birth month and its season) and, where there is room,
the town's data as the app's own profile shows it. Phones get the system share sheet with the picture (navigator.share with
files); elsewhere the picture is saved and the post text with the link is copied. The link (#name|birth, or
#name|birth|name|birth for two) builds the same town at once when opened.

  python3 fix_share.py --check [--src IN]                 only verify that every anchor occurs exactly once
  python3 fix_share.py --src IN -o OUT [--variant N]      write the patched app (N = 1..5 or 7, default 1)

  1  診断結果カード   the button beside 「このまちを残す」; result-card picture (big picture, name, the characters' chips)
  2  まちのパスポート the button on the town's name sign; passport / ID-card picture with a switchable data block
  3  ストーリー       the button first in the view-button row; a tall story card in big type, numbered characters
  4  ピンと数字       the button beside 「紹介文をコピー」; the whole picture is the town, numbered pins at each character's thing,
                      a strip of stats under it (switchable)
  5  ループ動画       the button beside 「このまちを残す」; a 5-second clip of the town turning, the characters appearing one by one
  7  ループ動画 5b    as 5, remade: the app's title and the name, the town built nearer, quick flashes of its features (symbol, what the characters
                      made, the season's flowers, the land), then the whole town with its name (about 8-9 s)
"""
import argparse, os, re, sys

SRC_DEFAULT = '/home/user/proposals/share/index_orig.html'
FORBIDDEN = '/home/user/name-town'

ICON = ('<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" d="M10 12.5V3M6.5 6.5 10 3l3.5 3.5M5.5 9.5H4v7.5h12V9.5h-1.5"/></svg>')

# ---------------------------------------------------------------- the sheet (all variants)
CSS = r"""/* [share] 「まちを送る」: the picture's sheet, in the cards' cream; the picture as it will be sent, its shapes, and what to do with it */
.shd{border:0;border-radius:20px;padding:0;background:#fffaf2;color:#26231e;width:min(560px,calc(100vw - 24px));max-height:calc(100dvh - 24px);box-shadow:0 12px 40px rgba(60,40,20,.3)}
.shd::backdrop{background:rgba(38,35,30,.78)}
/* the picture always whole: its box takes the height left by the shapes and the buttons (at most 440px), and the picture is fitted into it, centred;
   in a low, wide window (a phone on its side) the shapes and the buttons go beside it */
.shin{display:flex;flex-direction:column;gap:12px;padding:16px;box-sizing:border-box;max-height:calc(100dvh - 24px)}
.shp{position:relative;flex:0 1 440px;min-height:120px;background:#f3e6d3;border-radius:14px}
.shp>*{position:absolute;inset:10px;margin:auto;max-width:calc(100% - 20px);max-height:calc(100% - 20px);border-radius:8px;box-shadow:0 4px 14px rgba(80,50,20,.2)}
@media (orientation:landscape) and (max-height:500px){.shd{width:min(760px,calc(100vw - 24px))}.shin{display:grid;grid-template:auto 1fr/minmax(0,1fr) 15em;height:calc(100dvh - 24px)}.shp{grid-row:span 2}.shd .btns{align-self:start}}
.shz{display:flex;flex-wrap:wrap;gap:6px}
.shz button{font:inherit;font-weight:700;font-size:14px;min-height:40px;padding:0 14px;border-radius:999px;border:1.5px solid #f2d3c6;background:#fff;color:#26231e;cursor:pointer}
.shz button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}.shz button:disabled{opacity:.45;cursor:default}
.shd .btns{margin:0}.shd .btn{background:#fff;color:#26231e;border-color:#26231e}.shd .btn.main{background:#d65f1c;border-color:#d65f1c;color:#fff;font-size:17px}
.shd [hidden]{display:none}
"""

def dialog(sizes, data):
    sz = ''.join('<button type="button" data-s="%s" aria-pressed="%s">%s</button>' % (k, 'true' if i == 0 else 'false', l) for i, (k, l) in enumerate(sizes))
    if data:
        sz += '<button type="button" id="shx" aria-pressed="true" style="margin-left:auto">データつき</button>'
    return ('<dialog class="shd" id="shd" aria-label="まちを送る"><form method="dialog" class="shin">\n'
            '  <div class="shp" id="shp"></div>\n'
            '  <div class="shz" id="shz" role="group" aria-label="形">%s</div>\n'
            '  <div class="btns"><button type="button" class="btn main" id="shgo">送る</button><button type="button" class="btn" id="shsv">保存</button>'
            '<button type="button" class="btn" id="shln">文とリンクをコピー</button><button class="btn" value="close">閉じる</button></div>\n'
            '</form></dialog>\n') % sz

# the town drawn for a picture, inside the 3D closure
LENS = r"""
  /* [share] the town for a share picture: W×H pixels, from the starting view's distance and height for that shape (a little further back for a mountain's summit), turned to the side the view faces now
     (k: further back still, by that much, for the clip; draw's az: a further turn). pin(v) is where a point of the town lands in the picture. While it is open the stage is not drawn;
     done() puts the stage back as it was.
     o.ss: drawn that many times larger and scaled down into W×H (sharper edges and detail), as far as the GPU's largest size and about 3 million pixels allow */
  R3.lens=(W,H,k=1,o={})=>{R3.rvStop();const pr=renderer.getPixelRatio(),p0=camera.position.clone(),t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),
      need=Math.max(N*1.08/(2*t),N*1.5/(2*t*W/H))*(world.userData.peak?1.15:1)*k,gl=renderer.getContext(),
      ss=Math.max(1,Math.min(o.ss||1,Math.min(4096,renderer.capabilities.maxTextureSize,gl.getParameter(gl.MAX_RENDERBUFFER_SIZE))/Math.max(W,H),Math.sqrt(3e6/(W*H)))),
      tg=new THREE.Vector3(0,-N*.22+mtDY,0),az0=Math.atan2(p0.x-controls.target.x,p0.z-controls.target.z)-Math.PI/4,L={};R3.busy=L;
    renderer.setPixelRatio(1);renderer.setSize(Math.round(W*ss),Math.round(H*ss),false);composer.setPixelRatio(1);composer.setSize(Math.round(W*ss),Math.round(H*ss));camera.aspect=W/H;
    camera.clearViewOffset();if(scene.fog){scene.fog.near=need*1.25;scene.fog.far=need*2.6}
    L.draw=(c,x,y,az=0)=>{resetPose(camera,need);camera.position.y+=mtDY;camera.position.sub(tg).applyAxisAngle(up,az0+az).add(tg);camera.lookAt(tg);look(tg);camera.updateMatrixWorld();
      bloom.enabled?composer.render():renderer.render(scene,camera);c.imageSmoothingQuality='high';c.drawImage(cvs,x,y,W,H)};
    L.pin=v=>{const q=v.clone().project(camera);return q.z<1&&Math.abs(q.x)<.97&&Math.abs(q.y)<.97?[(q.x+1)/2*W,(1-q.y)/2*H]:null};
    L.done=()=>{renderer.setPixelRatio(pr);camera.position.copy(p0);if(R3.busy===L)R3.busy=null;fit(false);if(!document.hidden&&onScreen)draw(performance.now())};
    return L};"""

# the per-frame eye settings, shared by the frame and the share picture
LOOK_OLD = """    /* near and far planes follow the eye's distance, so depth precision stays the same at every zoom */
    {const d=camera.position.distanceTo(controls.target);camera.near=Math.max(.02,d*.02);camera.far=d*4+N*3;camera.updateProjectionMatrix()}
    if(skyDome){skyDome.position.copy(camera.position);skyDome.scale.setScalar(camera.far*.9)}
    /* [skyfixed] the sun, the first star and the moon hang at fixed places, 3 island-widths from the town's centre along their direction, like the lamps of a diorama:
       zoom in and they come nearer and grow, turn or pan the town and they shift against it. Their size is set so that the first view shows them as before.
       Seen from their own side of the town (no farther off than its centre) they fade out instead of hanging in front of it */
    for(const s of [sunSpr,estar,moon])if(s&&s.userData.dir){const R=N*3,D=s.position.copy(s.userData.dir).multiplyScalar(R).distanceTo(camera.position);s.scale.setScalar(s.userData.ang*(fitD+R)*(s.userData.k||1));s.material.opacity=s.userData.op*THREE.MathUtils.smoothstep((D-camera.position.length())/R,0,.3)}
"""
LOOK_NEW = """    look(controls.target);
"""
LOOK_DEF_OLD = "  function frame(t){requestAnimationFrame(frame);"
LOOK_DEF_NEW = """  /* the eye's settings for a view of target tg (each frame, and [share] the share picture):
     near and far planes follow the eye's distance, so depth precision stays the same at every zoom; the sky dome stays round the eye.
     [skyfixed] the sun, the first star and the moon hang at fixed places, 3 island-widths from the town's centre along their direction, like the lamps of a diorama:
     zoom in and they come nearer and grow, turn or pan the town and they shift against it. Their size is set so that the first view shows them as before.
     Seen from their own side of the town (no farther off than its centre) they fade out instead of hanging in front of it */
  const look=tg=>{const d=camera.position.distanceTo(tg);camera.near=Math.max(.02,d*.02);camera.far=d*4+N*3;camera.updateProjectionMatrix();
    if(skyDome){skyDome.position.copy(camera.position);skyDome.scale.setScalar(camera.far*.9)}
    for(const s of [sunSpr,estar,moon])if(s&&s.userData.dir){const R=N*3,D=s.position.copy(s.userData.dir).multiplyScalar(R).distanceTo(camera.position);s.scale.setScalar(s.userData.ang*(fitD+R)*(s.userData.k||1));s.material.opacity=s.userData.op*THREE.MathUtils.smoothstep((D-camera.position.length())/R,0,.3)}};
  function frame(t){requestAnimationFrame(frame);"""

# the characters the making-of show names, shared by the show and the share picture
SHOWN_OLD = "seen=new Set(),hits=(T.hitsShow||T.hits).filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);return !seen.has(k)&&seen.add(k)}).slice(0,8);"
SHOWN_NEW = "hits=shown(T,lab);"
SHOWN_DEF_OLD = "function build(){const tok=++mkTok;"
SHOWN_DEF_NEW = """/* the characters the making-of show names (each with what it made once; at most 8): the show, and [share] the share picture */
const shown=(T,lab)=>{const seen=new Set();return (T.hitsShow||T.hits).filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);return !seen.has(k)&&seen.add(k)}).slice(0,8)};
function build(){const tok=++mkTok;"""

# the link: read once at the start, taken off the address, the town built when the page is ready
LINK_OLD = "let mode='two';\n"
LINK_NEW = """let mode='two';
/* [share] a link sent from 「まちを送る」 (#name|birth, or #name|birth|name|birth for two) opens straight onto that town: it is read once and taken off the address */
const LINK=(()=>{let p;try{p=decodeURIComponent(location.hash.slice(1)).split('|')}catch(e){return null}const d=/^\\d{4}-\\d\\d-\\d\\d$/;
  if(!(p.length===2||p.length===4)||!norm(p[0])||!d.test(p[1])||p.length===4&&(!norm(p[2])||!d.test(p[3])))return null;history.replaceState(null,'',location.href.split('#')[0]);return p})();
"""
OPEN_OLD = "  cta.addEventListener('click',()=>close(true));\n"
OPEN_NEW = "  cta.addEventListener('click',()=>close(true));\n  /* [share] a town sent as a link: the opening steps aside at once */if(LINK)close(false);\n"
END_OLD = "renderSaved();setMode('one');\n}\n</script>"
END_NEW = "renderSaved();setMode('one');\nif(LINK){const [a,b,c='',d='']=LINK;$('n1').value=a;$('b1').value=b;$('n2').value=c;$('b2').value=d;syncMD();setMode(c?'two':'one');go()}\n}\n</script>"

FOOT_OLD = '<p class="foot">漢字データ：'
CSS_OLD = "@media(max-width:600px){.cotag{font-size:12.5px;padding:3px 10px 4px}}\n</style>"
COPY_OLD = "$('copy').addEventListener('click',async()=>{const b=$('copy');"

# ---------------------------------------------------------------- the shared share code (UI side)
CORE = r"""
/* ---- [share] 「まちを送る」: a picture made by the app's own renderer, with why the town came from the name, and a link that builds the same town ---- */
const SHF='"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif',SHZ=%(SIZES)s;
const shCv=(W,H)=>{const v=document.createElement('canvas');v.width=W;v.height=H;return v};
const shFont=(c,wt,px)=>{c.font=`${wt} ${px}px ${SHF}`;return px};
/* the largest size up to px at which s fits in w */
const shFit=(c,s,wt,px,w)=>{shFont(c,wt,px);const m=c.measureText(s).width;return m>w?shFont(c,wt,Math.floor(px*w/m)):px};
/* a character in its red disc and what it made, as the app's chips (f: the character's size); its width */
const shChip=(c,x,y,src,lab,f,w=1e9)=>{const h=Math.round(f*1.9);shFont(c,900,f);const dw=Math.max(h-6,c.measureText(src).width+f*.8),lf=shFit(c,lab,700,Math.round(f*.9),w-dw-f*1.2-6),tw=dw+c.measureText(lab).width+f*1.2+6;
  c.fillStyle='#fff';c.strokeStyle='#f1dcc6';c.lineWidth=2;c.beginPath();c.roundRect(x,y,tw,h,h/2);c.fill();c.stroke();
  c.fillStyle='#fff0e8';c.beginPath();c.roundRect(x+3,y+3,dw,h-6,(h-6)/2);c.fill();c.textBaseline='middle';
  c.textAlign='center';c.fillStyle='#cf3b1f';shFont(c,900,f);c.fillText(src,x+3+dw/2,y+h/2+1);c.textAlign='left';c.fillStyle='#3a2f25';shFont(c,700,lf);c.fillText(lab,x+dw+f*.6+3,y+h/2+1);return tw};
/* chips in rows from (x,y) across w, while they fit above y1 (al 'c': each row centred); the y below the last row */
const shChips=(c,why,x,y,w,y1,f,al)=>{const h=Math.round(f*1.9),g=Math.round(f*.5),rows=[[]];let rx=0;
  why.forEach(q=>{const k=shChip(shCv(1,1).getContext('2d'),0,0,q.src,q.lab,f,w);if(rx&&rx+k>w){rows.push([]);rx=0}rows[rows.length-1].push([q,k]);rx+=k+g});
  rows.forEach(r=>{if(y+h>y1)return;let cx=al==='c'?x+(w-r.reduce((s,[,k])=>s+k+g,-g))/2:x;r.forEach(([q,k])=>{shChip(c,cx,y,q.src,q.lab,f,w);cx+=k+g});y+=h+g});return y-g};
/* the town drawn into the picture at (x,y), w×h, its corners rounded r; its: the characters' things, whose places in it are returned */
const shTown=(c,x,y,w,h,r,its)=>{const L=R3.lens(w,h,1,{ss:2});c.save();c.beginPath();c.roundRect(x,y,w,h,r);c.clip();L.draw(c,x,y);c.restore();const p=its&&its.map(it=>{const q=it.pt&&L.pin(it.pt());return q&&[x+q[0],y+q[1]]});L.done();return p};
const shLine=(c,s,x,y,wt,px,col,w,al='left')=>{c.textBaseline='alphabetic';c.textAlign=al;c.fillStyle=col;shFit(c,s,wt,px,w);c.fillText(s,x,y)};
const SHTAG='名前からできる、世界に一つのまち';
/* what the share is about: the town, why it came from the name (each character and what it made; the birth month when it gave the season), who, the app's profile rows, the link */
const shAbout=()=>{const T=town,lab=labFor(T),hits=shown(T,lab),why=hits.map(h=>({src:h.src,lab:lab(h)}));if(T.mon)why.push({src:T.mon+'月',lab:T.season});
  const prof=[...$('prof').querySelectorAll('dt')].map(dt=>[dt.textContent,dt.nextElementSibling.textContent.replace(/（.*$/,'')]);
  /* two people in the order they were typed in (the town is the same either way) */const [P,Q]=T.two&&read().n1===T.B.n?[T.B,T.A]:[T.A,T.B];
  return {T,lab,hits,why,prof,P,Q,who:T.two?`${P.n}＆${Q.n}`:P.n,link:location.href.split('#')[0]+'#'+encodeURIComponent((T.two?[P.n,P.b,Q.n,Q.b]:[P.n,P.b]).join('|'))}};
const shVal=(S,k)=>(S.prof.find(r=>r[0]===k)||[])[1]||'';
/* rows of [label, value] in cols columns from (x,y) across w, while they fit above y1 (f: the value's size) */
const shTable=(c,rows,x,y,w,y1,f,cols)=>{const cw=(w-(cols-1)*f)/cols,rh=Math.round(f*2.5);rows.forEach(([k,v],i)=>{const cx=x+(i%%cols)*(cw+f),cy=y+Math.floor(i/cols)*rh;if(cy+rh>y1)return;
  shLine(c,k,cx,cy+f*1.05,700,Math.round(f*.72),'#9a8f80',cw);shLine(c,v,cx,cy+f*2.05,900,f,'#26231e',cw);c.fillStyle='#ead9c6';c.fillRect(cx,cy+rh-6,cw,2)});
  return y+Math.min(Math.ceil(rows.length/cols),Math.floor((y1-y)/rh))*rh};
/* [tall] a tall picture with no empty band, in the column x..x+w from y0 to y1: the town as wide as the column and about as tall as wide, the text above it (top)
   and below it (bot) at the largest scale k that fits (they return their height at k, and draw nothing of the town), then the town taller into what is left
   (at most 1.15 times its width); the rest is shared out evenly round the three */
const shTall=(c,x,y0,w,y1,top,bot,town)=>{const d=shCv(1,1).getContext('2d'),need=k=>top(d,k,0)+bot(d,k,0),H=y1-y0;let k=1.8;while(k>.6&&need(k)>H-w-120)k-=.05;
  const th=Math.min(w*1.15,H-need(k)-120),g=(H-th-need(k))/4;let y=y0+g;y+=top(c,k,y)+g;town(x,y,w,th);bot(c,k,y+th+g)};
/* the post's first words: two people's towns say that their two towns joined */
const shOpen=S=>S.T.two?`${S.P.n}のまちと${S.Q.n}のまちがつながりました。`:'';
/* the first two meanings, each with its characters (characters that made the same thing share one: 「結」と「愛」はハートの広場) */
const shWhyTxt=S=>S.why.reduce((a,q)=>{const p=a.find(x=>x.lab===q.lab);if(p)p.src.push(q.src);else a.push({lab:q.lab,src:[q.src]});return a},[]).slice(0,2).map(q=>`${q.src.map(s=>`「${s}」`).join('と')}は${q.lab}`).join('、');
"""

SHEET = r"""
let shS=null,shK=%(K0)s,shB=null,shU='',shX=true;
const shName=()=>`${shS.T.name}.${(shB.type.split('/')[1]||'png')}`;
const shReady=S=>document.fonts?Promise.all(['500','700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,JSON.stringify(S.why)+S.who+S.T.name+S.prof.join('')+SHTAG+'0123456789一二三四五人数のまちが季節時間地形'))).catch(()=>{}):Promise.resolve();
const shUse=(b,el)=>{shB=b;URL.revokeObjectURL(shU);shU=URL.createObjectURL(b);el.src=shU;$('shp').replaceChildren(el)};
%(SHOW)s
$('shb').addEventListener('click',async()=>{if(!town||R3.busy||!R3.lens)return;shS=shAbout();
  /* the system's share sheet where it takes a file (phones); elsewhere: save it, and copy the text with the link */
  const can=!!navigator.canShare&&navigator.canShare({files:[new File(['x'],'a.png',{type:'image/png'})]});$('shgo').hidden=!can;$('shsv').hidden=can;
  $('shp').replaceChildren();$('shd').showModal();await shReady(shS);shShow()});
$('shz').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;if(b.id==='shx'){shX=!shX;b.setAttribute('aria-pressed',shX)}
  else{shK=b.dataset.s;$('shz').querySelectorAll('[data-s]').forEach(x=>x.setAttribute('aria-pressed',x===b))}shShow()});
$('shgo').addEventListener('click',()=>{if(!shB)return;navigator.share({files:[new File([shB],shName(),{type:shB.type})],text:shText(shS)+'\n'+shS.link}).catch(()=>{})});
$('shsv').addEventListener('click',()=>{if(!shB)return;const a=document.createElement('a');a.href=shU;a.download=shName();a.click()});
$('shln').addEventListener('click',async()=>{const b=$('shln');try{await navigator.clipboard.writeText(shText(shS)+'\n'+shS.link);b.textContent='コピーしました'}catch(e){b.textContent='コピーできませんでした'}setTimeout(()=>b.textContent='文とリンクをコピー',1800)});
"""

SHOW_IMG = r"""const shShow=()=>{if(!shS)return;const [W,H]=SHZ[shK],cv=shCv(W,H);shCard(cv.getContext('2d'),W,H,shS);cv.toBlob(b=>{if(b)shUse(b,new Image())},'image/png')};"""

# ---------------------------------------------------------------- the variants' pictures and post text
V = {}

# 1 診断結果カード: a big picture, the result's title (the town's name), its chips; like the result images of name or personality quizzes
V[1] = dict(
    sizes=[('wide', '横長'), ('sq', '正方形'), ('tall', '縦長')], data=False,
    btn_old='<button class="btn" type="submit" id="keep" disabled>このまちを残す</button>',
    btn_new='<button class="btn" type="submit" id="keep" disabled>このまちを残す</button>\n      <button class="btn" type="button" id="shb">%s まちを送る</button>' % ICON,
    css="#shb svg{vertical-align:-3px}#keep:disabled~#shb{opacity:.45;pointer-events:none}\n",
    js=r"""/* 案1 診断結果カード: the picture big, then the result: a small heading, the town's name, whose town it is, the characters' chips, the profile's rows where there is room, the app's line */
const shHead=(c,S,x,y,w,f,al)=>{const cx=al==='center'?x+w/2:x;shLine(c,'名前からできたまち',cx,y+f*.9,900,Math.round(f*.9),'#cf3b1f',w,al);
  shLine(c,`「${S.T.name}」`,cx,y+f*3.3,900,f*2.6,'#26231e',w,al);shLine(c,S.who+' のまち',cx,y+f*4.7,700,f,'#6b6459',w,al);return y+f*5.6};
const shCard=(c,W,H,S)=>{c.fillStyle='#fbf3e6';c.fillRect(0,0,W,H);const tag=(x,y,w,al)=>shLine(c,SHTAG,al==='center'?x+w/2:x,y,700,22,'#9a8f80',w,al);
  const rows=['季節','時間','地形','シンボル','町の花','名物'].map(k=>[k,shVal(S,k)]).filter(r=>r[1]);
  if(W/H>1.5){shTown(c,0,0,700,H,0);let y=shHead(c,S,740,40,420,30,'left');y=shChips(c,S.why,740,y+6,420,H-200,21);shTable(c,rows,740,y+14,420,H-60,20,2);tag(740,H-30,420)}
  else if(W===H){shTown(c,0,0,W,600,0);let y=shHead(c,S,60,630,W-120,34,'center');y=shChips(c,S.why,60,y+4,W-120,H-170,24,'c');shTable(c,rows,60,y+14,W-120,H-60,22,3);tag(60,H-30,W-120,'center')}
  else shTall(c,40,0,W-80,H,(c,k,y)=>shHead(c,S,60,y,W-120,Math.round(44*k),'center')-y,
    (c,k,y)=>{let b=shChips(c,S.why,60,y,W-120,1e9,Math.round(30*k),'c');b=shTable(c,rows,80,b+30*k,W-160,1e9,Math.round(30*k),2);shLine(c,SHTAG,W/2,b+44*k,700,Math.round(22*k),'#9a8f80',W-120,'center');return b+50*k-y},
    (x,y,w,h)=>shTown(c,x,y,w,h,28))};
const shText=S=>`${shOpen(S)}わたしの名前からできたまちは「${S.T.name}」。${shWhyTxt(S)}。 #名前からできるまち`;""")

# 2 まちのパスポート: an ID card: the town's photo, the name, the characters, and (switchable) the town's data rows
V[2] = dict(
    sizes=[('wide', '横長'), ('sq', '正方形'), ('tall', '縦長')], data=True,
    btn_old='<div class="sign"><b id="tn"></b><span id="ts"></span></div>',
    btn_new='<div class="sign"><b id="tn"></b><span id="ts"></span><button type="button" class="shs" id="shb" aria-label="まちを送る">%s</button></div>' % ICON,
    css=(".sign:has(.shs){padding-right:64px}.shs{position:absolute;right:10px;top:50%;translate:0 -50%;display:grid;place-items:center;width:44px;height:44px;"
         "border:0;border-radius:50%;background:#cf3b1f;color:#fff;cursor:pointer}.shs:focus-visible{outline:3px solid var(--acc);outline-offset:2px}\n"),
    js=r"""/* 案2 まちのパスポート: a card with a red band, the town's photo, the name and the characters; with data, the app's profile rows and the town's bird
   (the bird is the one made-up row: always the same for the same town, picked from the town's own key) */
const SHBIRD=['すずめ','めじろ','つばめ','うぐいす','ひばり','かわせみ','しじゅうから','せきれい','ひよどり','こげら'];
const shRows=S=>[...['地形','季節','時間','シンボル','町の花','名物','人口'].map(k=>[k,shVal(S,k)]),['町の鳥',pick(rng(hash('鳥|'+S.T.key)),SHBIRD)]].filter(r=>r[1]);
const shCard=(c,W,H,S)=>{c.fillStyle='#efe0c8';c.fillRect(0,0,W,H);const m=W>H?24:36,bh=W>H?64:96;c.fillStyle='#fffaf2';c.beginPath();c.roundRect(m,m,W-2*m,H-2*m,28);c.fill();
  c.save();c.beginPath();c.roundRect(m,m,W-2*m,H-2*m,28);c.clip();c.fillStyle='#cf3b1f';c.fillRect(m,m,W-2*m,bh);c.restore();
  shLine(c,'まちのパスポート',m+30,m+bh*.66,900,Math.round(bh*.42),'#fff',W/2);shLine(c,SHTAG,W-m-30,m+bh*.64,700,Math.round(bh*.27),'#ffe3d6',W/2-m-60,'right');
  const nm=(x,y,w,f,g=c)=>{shLine(g,S.T.name,x,y+f,900,f,'#26231e',w);shLine(g,S.who+' のまち',x,y+f*1.75,700,Math.round(f*.42),'#6b6459',w);return y+f*2.2},rows=shRows(S);
  if(W/H>1.5){const px=m+28,py=m+bh+24,pw=500,ph=H-py-m-28;shTown(c,px,py,pw,ph,18);const x=px+pw+32,w=W-m-28-x;let y=nm(x,py-6,w,56);
    y=shChips(c,S.why,x,y+6,w,shX?y+2*(Math.round(19*1.9)+10):H-m-24,19);if(shX)shTable(c,rows,x,y+10,w,H-m-14,22,3)}
  else if(W===H){const px=m+32,py=m+bh+28,pw=W-2*px,ph=shX?470:560;shTown(c,px,py,pw,ph,22);let y=nm(px,py+ph+16,pw,64);
    y=shChips(c,S.why,px,y+8,pw,shX?y+Math.round(22*1.9)+32:H-m-30,22);if(shX)shTable(c,rows,px,y+16,pw,H-m-20,24,4)}
  else shTall(c,m+32,m+bh,W-2*m-64,H-m,()=>0,(c,k,y)=>{let b=nm(m+32,y,W-2*m-64,Math.round(80*k),c);b=shChips(c,S.why,m+32,b+8*k,W-2*m-64,1e9,Math.round(30*k));
    if(shX)b=shTable(c,rows,m+32,b+20*k,W-2*m-64,1e9,Math.round(32*k),2);return b-y},(x,y,w,h)=>shTown(c,x,y,w,h,22))};
const shText=S=>`${shOpen(S)}「${S.T.name}」のパスポートができました。${shVal(S,'季節')}の${shVal(S,'時間')}、${S.T.two?'川をはさんだふたつの地区':shVal(S,'地形')}のまちです。 #名前からできるまち`;""")

# 3 ストーリー: a tall card in big type: "名前の字が、まちになった", the numbered characters large, the town, its name
V[3] = dict(
    sizes=[('tall', '縦長'), ('sq', '正方形'), ('wide', '横長')], data=False,
    btn_old='<div class="rot"><button type="button" id="zOut"',
    btn_new='<div class="rot"><button type="button" id="shb" class="shr">%s<span>送る</span></button><button type="button" id="zOut"' % ICON,
    css=".rot .shr{display:inline-flex;align-items:center;gap:6px;background:#cf3b1f;color:#fff}@media(max-width:600px){.rot .shr span{display:none}}\n",
    js=r"""/* 案3 ストーリー: big type on the season's colour (a night town on the night's ink): the heading, the characters numbered with what each made, the town, its name */
const SHSEA={春:['#f9d9d2','#26231e','#cf3b1f'],夏:['#ffe08a','#26231e','#c8452b'],秋:['#f6b77c','#26231e','#8f2a14'],冬:['#ece6dc','#26231e','#cf3b1f']};
const shCard=(c,W,H,S)=>{const night=S.T.time==='夜',[bg,ink,acc]=night?['#2d2a24','#fffaf2','#ff9a7a']:SHSEA[S.T.season];c.fillStyle=bg;c.fillRect(0,0,W,H);
  const list=(x,y,w,y1,f,g=c)=>{y+=Math.max(0,(y1-y-S.why.length*f*1.5)/2);S.why.forEach((q,i)=>{const yy=y+i*f*1.5;if(yy+f>y1)return;shLine(g,String(i+1),x,yy+f*.9,900,Math.round(f*.5),acc,f*.6);
    shFont(g,900,f);const sw=Math.min(g.measureText(q.src).width,f*2.2);shLine(g,q.src,x+f*.6,yy+f,900,f,ink,f*2.2);shLine(g,q.lab,x+f*.95+sw,yy+f*.86,700,Math.round(f*.5),ink,w-f*.95-sw)})};
  const head=(x,y,w,f,al,g=c)=>shLine(g,'名前の字が、まちになった',al==='center'?x+w/2:x,y,900,f,ink,w,al),
    foot=(x,y,w,f,al,g=c)=>{const cx=al==='center'?x+w/2:x;shLine(g,`「${S.T.name}」`,cx,y,900,f,ink,w,al);shLine(g,S.who+' のまち',cx,y+f*.9,700,Math.round(f*.45),ink,w,al);shLine(g,SHTAG,cx,y+f*1.6,700,Math.round(f*.36),acc,w,al)};
  if(H>W){const n=S.why.length,lf=k=>Math.round(k*Math.min(96,330/Math.max(2,n)));shTall(c,60,0,W-120,H,(c,k,y)=>{head(60,y+64*k,W-120,Math.round(68*k),'center',c);return 84*k},
    (c,k,y)=>{list(100,y,W-200,y+n*lf(k)*1.5,lf(k),c);const ff=Math.round(66*k);foot(60,y+n*lf(k)*1.5+20*k+ff,W-120,ff,'center',c);return n*lf(k)*1.5+20*k+ff*2.75},(x,y,w,h)=>shTown(c,x,y,w,h,36))}
  else if(W===H){head(60,110,W-120,58,'left');shTown(c,60,150,560,560,30);list(660,170,W-720,720,Math.min(80,Math.floor(540/Math.max(3,S.why.length)/1.5)));foot(60,820,W-120,72,'left')}
  else{shTown(c,30,30,560,H-60,26);head(630,96,W-670,44,'left');list(640,140,W-680,H-150,Math.min(60,Math.floor(300/Math.max(3,S.why.length)/1.5)));foot(630,H-110,W-670,52,'left')}};
const shText=S=>`${shOpen(S)}名前の字が、まちになった。${S.why.map(q=>`${q.src}→${q.lab}`).join('／')} 「${S.T.name}」 #名前からできるまち`;""")

# 4 ピンと数字: the town fills the picture, numbered pins at each character's thing, a strip of the numbers' key and (switchable) the town's stats
V[4] = dict(
    sizes=[('wide', '横長'), ('sq', '正方形'), ('tall', '縦長')], data=True,
    btn_old='<button class="btn" type="button" id="copy">紹介文をコピー</button>',
    btn_new='<button class="btn" type="button" id="copy">紹介文をコピー</button><button class="btn" type="button" id="shb">%s 画像で送る</button>' % ICON,
    css="#shb svg{vertical-align:-3px}\n",
    js=r"""/* 案4 ピンと数字: the town over the whole picture; a numbered red pin on each character's thing (things of the sky: a pin in the sky), the name on a cream tag,
   and a cream strip below: the numbers' chips and, with data, four of the town's figures side by side (tall: six, in two columns) */
const shPin=(c,x,y,n,f)=>{c.fillStyle='#cf3b1f';c.beginPath();c.arc(x,y-f*1.25,f*.8,Math.PI*.78,Math.PI*2.22);c.lineTo(x,y);c.closePath();c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();
  c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';shFont(c,900,Math.round(f*.95));c.fillText(n,x,y-f*1.25+1)};
const shCard=(c,W,H,S)=>{const its=R3.co.list(S.T,S.hits,S.lab),f=Math.round(Math.min(W,H)/30),cf=Math.round(f*.72),st=shX?f*3.4:0,d=shCv(1,1).getContext('2d'),
    chips=S.why.map((q,i)=>({src:i<its.length?`${i+1} ${q.src}`:q.src,lab:q.lab})),
    /* tall: the town about as tall as wide; below, the chips and (with data) six of the town's figures in two columns, at the largest size that fits */
    rows=['季節','時間','地形','人口','シンボル','名物'].map(k=>[k,S.T.two&&k==='地形'?'川をはさむ':shVal(S,k)]),
    body=(c,k,y)=>{let b=shChips(c,chips,f*1.6,y,W-f*3.2,1e9,Math.round(f*.95*k));if(shX)b=shTable(c,rows,f*1.6,b+f*k,W-f*3.2,1e9,Math.round(f*1.25*k),2);return b-y},
    th=H>W?Math.round(W*1.12):H-Math.round(shChips(d,chips,0,0,W-2*f,1e9,cf)+f*1.2+st);
  const at=shTown(c,0,0,W,th,0,its);let sky=0;its.forEach((it,i)=>{const p=at[i]||[W*(.55+.12*sky++),th*.16];shPin(c,p[0],p[1],i+1,f)});
  /* the name's tag, top left, with the app's line */shFont(c,900,f*1.6);const tw=Math.min(Math.max(c.measureText(S.T.name).width,f*11)+f*1.6,W-2*f);c.fillStyle='rgba(255,250,242,.94)';c.beginPath();c.roundRect(f,f,tw,f*4.3,f*.8);c.fill();
  shLine(c,S.T.name,f*1.8,f*2.75,900,Math.round(f*1.6),'#26231e',tw-f*1.6);shLine(c,S.who+' のまち',f*1.8,f*3.8,700,Math.round(f*.7),'#6b6459',tw-f*1.6);shLine(c,SHTAG,f*1.8,f*4.7,700,Math.round(f*.55),'#cf3b1f',tw-f*1.6);
  c.fillStyle='#fffaf2';c.fillRect(0,th,W,H-th);if(H>W){let k=2.2;while(k>.6&&body(d,k,0)>H-th-f*3)k-=.05;body(c,k,th+(H-th-body(d,k,0))/2);return}
  shChips(c,chips,f,th+f*.6,W-2*f,H-st,cf);
  if(shX){const y=H-st,cw=(W-2*f)/4;c.fillStyle='#ead9c6';c.fillRect(f,y,W-2*f,2);[['季節',shVal(S,'季節')],['時間',shVal(S,'時間')],['地形',S.T.two?'川をはさむ':shVal(S,'地形')],['人口',shVal(S,'人口')]].forEach(([q,v],i)=>{const x=f+i*cw;
    shLine(c,q,x,y+f*1.1,700,Math.round(f*.62),'#9a8f80',cw-f);shLine(c,v,x,y+f*2.4,900,Math.round(f*1.05),'#26231e',cw-f)})}};
const shText=S=>`${shOpen(S)}「${S.T.name}」の中に、名前の字が${S.hits.length}つかくれています。${shWhyTxt(S)}。 #名前からできるまち`;""")

# 5 ループ動画: 5 seconds of the town turning a quarter round while the characters come in one by one; the wide size is a still
REV_OLD = "  /* done() runs once the town is fully there (at once with reduced motion) */\n"
V[5] = dict(
    sizes=[('sq', '正方形の動画'), ('tall', '縦長の動画'), ('wide', '横長の画像')], data=False,
    btn_old='<button class="btn" type="submit" id="keep" disabled>このまちを残す</button>',
    btn_new=('<button class="btn" type="submit" id="keep" disabled>このまちを残す</button>\n      <button class="btn shm" type="button" id="shb">'
             '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M6 4.5v11l9-5.5z"/></svg> 動画で送る</button>'),
    css=".btn.shm{background:#cf3b1f;border-color:#cf3b1f;color:#fff}.btn.shm svg{vertical-align:-3px}#keep:disabled~#shb{opacity:.45;pointer-events:none}\n",
    js=r"""/* 案5 ループ動画: 6 s at 30 frames a second. First the name: the making-of screen's colours, the name and each character with what it made;
   then that screen lifts like the app's curtain and the town comes down into place, as in the app (at 1.6 times its pace); then it turns a quarter round, its birds flying,
   while the characters' chips come in one by one. Square: the town over the whole picture; tall: the name above the town and the chips below it,
   so there is no empty band. Every frame is made for its own moment (the town's clock and the camera step by 1/30 s), then the frames are played
   into the recording at an even 30 a second, so the clip never stutters however long a frame took. The wide size is the last frame, as a picture */
const SHN=180,SHR=.6,SHT=2.4;
/* where the town goes: the whole square; tall, between the name's band and the chips' band (as tall as the chips need), at most a little taller than wide:
   what is left over goes half to each band, so no band of sky stands empty */
const shBox=(K,W,H,n)=>{const f=W/24,b=Math.max(200,n*Math.round(f*1.05)*2.35+f*2.4),h=Math.round(Math.min(W*1.1,H-220-b));return K==='tall'?[0,Math.round(220+(H-220-b-h)/2),W,h]:[0,0,W,H]};
const shFrame=(c,W,H,S,L,B,s,t)=>{const f=Math.round(W/24),u=Math.min(1,Math.max(0,(s-SHT)/3)),e=(1-Math.cos(u*Math.PI))/2,a=q=>Math.min(1,Math.max(0,(s-q)/.25)),tall=H>W;
  if(tall){c.fillStyle='#fbf3e6';c.fillRect(0,0,W,H)}if(t)R3.at(t);L.draw(c,B[0],B[1],e*Math.PI/2);
  /* the name: tall, in the band above the town; square, on a cream tag */
  if(tall){shLine(c,S.T.name,W/2,B[1]/2+20,900,f*3,'#26231e',W-2*f,'center');shLine(c,S.who+' のまち',W/2,B[1]/2+76,700,Math.round(f*1.1),'#6b6459',W-2*f,'center')}
  else{shFont(c,900,f*1.5);const tw=Math.max(c.measureText(S.T.name).width,f*7)+f*1.6;c.fillStyle='rgba(255,250,242,.94)';c.beginPath();c.roundRect(f,f,Math.min(tw,W-2*f),f*3.2,f*.8);c.fill();
    shLine(c,S.T.name,f*1.8,f*2.6,900,Math.round(f*1.5),'#26231e',W-f*3.6);shLine(c,S.who+' のまち',f*1.8,f*3.6,700,Math.round(f*.66),'#6b6459',W-f*3.6)}
  /* the characters' chips, one by one from the start of the turn: tall, centred in the band below the town, as big as it allows; square, bottom left */
  const n=S.why.length,cf=tall?Math.min(Math.round(f*1.5),Math.floor((H-B[1]-B[3]-f*2)/n/2.4)):Math.round(f*.8),h=Math.round(cf*1.9)+Math.round(cf*.45),y0=tall?B[1]+B[3]+(H-B[1]-B[3]-n*h-f*1.6)/2:H-f*1.6-n*h;
  S.why.forEach((q,i)=>{c.globalAlpha=a(SHT+i*1.6/Math.max(1,n));const w=tall?shChip(shCv(1,1).getContext('2d'),0,0,q.src,q.lab,cf,W-2*f):0;shChip(c,tall?(W-w)/2:f,y0+i*h,q.src,q.lab,cf,W-2*f)});
  c.globalAlpha=a(SHT+2);shFont(c,700,Math.round(f*.6));const gw=c.measureText(SHTAG).width+f;c.fillStyle='rgba(255,250,242,.9)';c.beginPath();c.roundRect(W-f*.6-gw,H-f*1.55,gw,f*1.1,f*.55);c.fill();
  shLine(c,SHTAG,W-f*1.1,H-f*.78,700,Math.round(f*.6),'#6b6459',W-2*f,'right');c.globalAlpha=1;
  /* the making-of screen over everything at first: the name, then each character with what it made; it lifts away as the town comes down */
  const u2=Math.min(1,Math.max(0,(s-SHR)/.35));if(u2<1){c.save();c.translate(0,-H*u2*u2*(3-2*u2));const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#eaf6ff');g.addColorStop(1,'#fff4e6');c.fillStyle=g;c.fillRect(0,0,W,H);
    const F=Math.round(f*(tall?1.25:1)),y=H*.5-(F*5.4+n*F*2.3)/2;shLine(c,S.who,W/2,y+F*3,900,F*3.2,'#2d2a24',W-2*f,'center');shLine(c,'の名前から',W/2,y+F*4.3,700,F,'#4d463c',W,'center');
    S.why.forEach((q,i)=>{const k=Math.min(1,Math.max(0,(s-.08-i*.3/Math.max(1,n))/.12)),w=shChip(shCv(1,1).getContext('2d'),0,0,q.src,q.lab,F,W-2*f);
      c.globalAlpha=k;shChip(c,(W-w)/2,y+F*5.4+i*F*2.3+(1-k)*F*.6,q.src,q.lab,F,W-2*f)});c.globalAlpha=1;c.restore()}};
const shText=S=>`${shOpen(S)}名前から、まちができるまで。「${S.T.name}」 ${shWhyTxt(S)}。 #名前からできるまち`;""",
    extra=[(REV_OLD, '''  /* [share] the clip's making-of: the town taken apart again as at the start of its drop; go(step) gets step(r), which puts it as it is r s into the drop
     (put back exactly as built at the end, once; step.dur is the drop's length). R3.at(t): the town's own motions (birds, water, smoke) as at the moment t */
  R3.replay=go=>slices(lift(),()=>true,M=>{let gone=false;const step=r=>{if(gone)return;if(r<DUR){move(M,r);return}gone=true;land(M)};step.dur=DUR;move(M,0);go(step)});
  R3.at=t=>{if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f())};
''' + REV_OLD)],
    show=r"""/* the clip as an MP4 file made here (H.264, the format every phone plays): each frame is drawn for its own moment, then given to the browser's
   video encoder stamped with that moment, so the clip runs at an even 30 frames a second however long a frame took to draw. A browser without the
   encoder gets the last frame as a picture. The file: the encoded frames in one block, after the table the players read (sizes, key frames, timing) */
const shMp4=(W,H,desc,ch)=>{const T=new TextEncoder(),n=ch.length,N=(...v)=>{const a=new Uint8Array(v.length*4),d=new DataView(a.buffer);v.forEach((x,i)=>d.setUint32(i*4,x));return a},
    box=(t,...p)=>{const a=new Uint8Array(8+p.reduce((s,x)=>s+x.length,0));new DataView(a.buffer).setUint32(0,a.length);a.set(T.encode(t),4);let o=8;p.forEach(x=>{a.set(x,o);o+=x.length});return a},
    M=N(0x10000,0,0,0,0x10000,0,0,0,0x40000000),ft=box('ftyp',T.encode('isom'),N(512),T.encode('isomiso2avc1mp41')),
    moov=o=>box('moov',box('mvhd',N(0,0,0,30,n,0x10000,0x1000000,0,0),M,N(0,0,0,0,0,0,2)),box('trak',box('tkhd',N(3,0,0,1,0,n,0,0,0,0),M,N(W*65536,H*65536)),
      box('mdia',box('mdhd',N(0,0,0,30,n,0x55c40000)),box('hdlr',N(0,0),T.encode('vide'),N(0,0,0),T.encode('VideoHandler\0')),
        box('minf',box('vmhd',N(1,0,0)),box('dinf',box('dref',N(0,1),box('url ',N(1)))),
          box('stbl',box('stsd',N(0,1),box('avc1',N(0,1,0,0,0,0,W*65536+H,0x480000,0x480000,0,0x10000),new Uint8Array(30),N(0x18ffff),box('avcC',desc))),
            box('stts',N(0,1,n,1)),box('stss',N(0,ch.filter(x=>x[1]).length,...ch.flatMap((x,i)=>x[1]?[i+1]:[]))),box('stsc',N(0,1,1,n,1)),
            box('stsz',N(0,0,n,...ch.map(x=>x[0].length))),box('stco',N(0,1,o))))))),
    head=ft.length+moov(0).length+8;return [ft,moov(head),box('mdat',...ch.map(x=>x[0]))]};
const shShow=async()=>{if(!shS)return;const [W,H]=SHZ[shK],cv=shCv(W,H),c=cv.getContext('2d'),S=shS,K=shK,z=$('shz').querySelectorAll('button'),B=shBox(K,W,H,S.why.length),
    cfg={codec:'avc1.42001f',width:W,height:H,bitrate:5e6,framerate:30,avc:{format:'avc'}},
    clip=K!=='wide'&&window.VideoEncoder&&(await VideoEncoder.isConfigSupported(cfg).catch(()=>({}))).supported;if(shK!==K)return;
  const L=R3.lens(B[2],B[3],1.12,{ss:clip?1:2});if(!clip){shFrame(c,W,H,S,L,B,SHN/30);L.done();cv.toBlob(b=>{if(b)shUse(b,new Image())},'image/png');return}
  const on=()=>shK===K&&$('shd').open,end=()=>{z.forEach(b=>b.disabled=false);$('shgo').disabled=$('shsv').disabled=false},ch=[];let desc,i=0,down=false;
  z.forEach(b=>b.disabled=true);$('shgo').disabled=$('shsv').disabled=true;$('shp').replaceChildren(cv);
  const enc=new VideoEncoder({output:(k,m)=>{const d=m&&m.decoderConfig&&m.decoderConfig.description;if(d)desc=new Uint8Array(ArrayBuffer.isView(d)?d.buffer:d,d.byteOffset||0,d.byteLength).slice();
    const b=new Uint8Array(k.byteLength);k.copyTo(b);ch.push([b,k.type==='key'])},error:end});enc.configure(cfg);
  /* the town's things go back up to the start of their drop; frame i is the moment i/30 s, never drawn ahead of the clock (the town's own motions run on it) */
  const T0=performance.now()+100;R3.replay(step=>{const one=()=>{const s=i/30,t=T0+s*1000;if(!on()){step(1e9);L.done();enc.close();end();return}
    if(performance.now()<t||enc.encodeQueueSize>2){requestAnimationFrame(one);return}
    if(!down){const r=Math.max(0,(s-SHR)*1.6);step(r);down=r>=step.dur}shFrame(c,W,H,S,L,B,s,t);
    const f=new VideoFrame(cv,{timestamp:Math.round(i*1e6/30),duration:Math.round(1e6/30)});enc.encode(f,{keyFrame:i%60===0});f.close();
    if(++i<SHN){requestAnimationFrame(one);return}L.done();enc.flush().then(()=>{enc.close();end();if(!on())return;
      const v=document.createElement('video');v.muted=v.loop=v.autoplay=v.playsInline=true;shUse(new Blob(shMp4(W,H,desc,ch),{type:'video/mp4'}),v)},end)};one()})};""")


# 7 案5b ループ動画 (案5 remade after feedback): the app's title over the name first, the town built nearer, quick flashes of the town's own features
#   (close-ups, each with its card's title on a chip), then the whole town with its name; ends on a frame that works as a thumbnail
# the clip's own eye: L.whole (the starting view at k times the distance, turned az further) and L.at (an eye and a point to look at)
LENS7 = LENS.replace("    L.pin=", """    /* [share 7] L.whole: the town whole, from k times that distance, turned az further; L.at: from eye e looking at p (the flashes' close-ups) */
    const shot=(c,x,y,p)=>{look(p);camera.updateMatrixWorld();bloom.enabled?composer.render():renderer.render(scene,camera);c.imageSmoothingQuality='high';c.drawImage(cvs,x,y,W,H)};
    L.whole=(c,x,y,k,az=0)=>{resetPose(camera,need*k);camera.position.y+=mtDY;camera.position.sub(tg).applyAxisAngle(up,az0+az).add(tg);camera.lookAt(tg);shot(c,x,y,tg)};
    L.at=(c,x,y,e,p)=>{camera.position.copy(e);camera.lookAt(p);shot(c,x,y,p)};L.az0=az0;L.tg=tg;L.need=need;
    L.pin=""", 1)
assert LENS7 != LENS

CO_OLD = "    return {go,stop,place:tplace,tick,list"   # (main may add more after list)
CO_NEW = r"""    /* [share 7] the town's features for the clip's flashes, picked as the tour picks its stops: the symbol landmark (two people: both), the things the name's characters
       made (each kind once, with its card), the season's flower field (in a winter without one, the snow on the trees), the lie of the land, then the other landmarks
       nearest the middle, and things of the sky last; at most 4. Each: its card's title t, a tag (the character it came from, シンボル, the season or 地形) and
       cam(u): the eye and the point it looks at, u of the way through its flash (a slow push-in with a little turn). Read on the standing town (before the clip takes it
       apart); nothing here changes the town. Lz: the clip's lens (its first turn, the town's middle, the whole view's distance) */
    function feat(T,hits,lab,Lz){const n=T.lay.N,all=T.lay.all,out=[],ks=new Set(),refs=new Set(),V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),T0=TT,tn=Math.tan(THREE.MathUtils.degToRad(camera.fov/2));TT=T;
      try{const lms=all.filter(c=>c.o&&c.o.k==='lm'&&c.o.ref&&!refs.has(c.o.ref)&&refs.add(c.o.ref)).map(c=>{const r=c.o.ref,S=r.S||2,x=r.gi-1-n/2+S/2,z=r.gj-1-n/2+S/2;
          return {k:cellKind(T,V3(x,0,z),{}),c,d:Math.hypot(x,z),lm:r.lm}});
        const ttl=(k,lb)=>CARD[k]?(/^(flowers|orchard|season|size|house)$/.test(k)&&lb?lb:CARD[k].t):null,side=p=>Math.hypot(p.x,p.z)>1?Math.atan2(p.x,p.z):Lz.az0+Math.PI/4,
          /* round p at distance d and slant ph (from straight above), from the side th; pushing in by a sixth and turning 0.3 rad over the flash */
          orbit=(p,d,ph,th)=>u=>{const a=th+(u-.5)*.3,r=d*(1.1-.16*u);return [V3(p.x+Math.sin(ph)*Math.sin(a)*r,p.y+Math.cos(ph)*r,p.z+Math.sin(ph)*Math.cos(a)*r),p]},
          cell=(cs,water)=>{const c=rep(cs);return c?world.localToWorld(V3(...cellPt(c,water))):null},
          add=f=>{if(f&&f.t&&!ks.has(f.k)&&out.length<4){ks.add(f.k);out.push(f)}},
          lmF=(it,tag)=>{const B=lmPts(it.c);if(!B.length)return null;const bx=new THREE.Box3().setFromPoints(B),m=bx.getCenter(V3()),R=bx.getSize(V3()).length()/2;
            return {k:it.k,t:ttl(it.k),tag,cam:orbit(m,Math.max(R/(tn*.62),2.6),.95,side(m))}},
          /* the land: the sea or a river cell, seen from the town's side; a summit from the town's side, lower, the peak in the upper part */
          land=(k,tag)=>{if(k==='sea'||k==='river'){const p=cell(all.filter(c=>c.t===k),1);return p&&{k,t:ttl(k),tag,cam:orbit(p,N*.42,1.0,side(p)+(k==='sea'?Math.PI:0))}}
            if(k==='mountain'||k==='hill'){const mx=Math.max(...all.filter(c=>!isW(c)).map(c=>c.e)),p=cell(all.filter(c=>c.e===mx&&!isW(c)));if(!p)return null;p.y=Math.max(p.y*.5,0);
              return {k,t:ttl(k),tag,cam:orbit(p,N*(k==='hill'?.8:1.05),1.12,side(p)+Math.PI)}}return null},
          bloomF=tag=>{const cs=all.filter(c=>c.fld),p=cell(cs.length?cs:all.filter(c=>c.flw));if(!p)return null;const k=T.flk&&CARD['fl_'+T.flk]?'fl_'+T.flk:'flowers';
            return {k,t:ttl(k,k==='flowers'?'花畑':''),tag,cam:orbit(p,N*.3,.88,side(p))}},
          snowF=tag=>{const p=cell(all.filter(c=>c.o&&c.o.k==='t'));return p&&{k:'snow',t:ttl('snow'),tag,cam:orbit(p,N*.3,.9,side(p))}},
          /* a bird: followed where it flies; a thing of the whole sky: the town from low down, looking up past it into the sky */
          birdF=(it,k,tag)=>({k,t:ttl(k,it.lab),tag,cam:u=>{const q=it.pt&&it.pt(),p=q?q.clone():Lz.tg.clone(),a=Lz.az0+Math.PI/4+(u-.5)*.3,r=N*(q?.34:.8)*(1.1-.16*u);
            return [V3(p.x+Math.sin(1.2)*Math.sin(a)*r,p.y+Math.cos(1.2)*r,p.z+Math.sin(1.2)*Math.cos(a)*r),p]}}),
          skyF=(k,tag,lb)=>({k,t:ttl(k,lb),tag,sky:1,cam:u=>{const p=Lz.tg.clone().add(V3(0,N*.3,0)),a=Lz.az0+Math.PI/4+(u-.5)*.3,r=Lz.need*.62*(1.08-.1*u);
            return [V3(p.x+Math.sin(1.32)*Math.sin(a)*r,p.y-N*.12+Math.cos(1.32)*r,p.z+Math.sin(1.32)*Math.cos(a)*r),p]}}),sky=[];
        for(const P of T.two?[T.A,T.B]:[T.A]){const it=P.lm&&lms.find(x=>x.lm===P.lm.k);if(it)add(lmF(it,'シンボル'))}
        list(T,hits,lab).forEach((it,i)=>{let k=null;try{k=kindOf(T,hits[i])}catch(err){}if(!k||!CARD[k]||ks.has(k))return;const L=lms.find(x=>x.k===k);
          if(L)add(lmF(L,it.src));else if(/^(sea|river|mountain|hill)$/.test(k))add(land(k,it.src));else if(k==='flowers')add(bloomF(it.src)||skyF(k,it.src,it.lab));
          else if(k==='birds')add(birdF(it,k,it.src));else if(it.sky||it.mv||!it.pt)sky.push(skyF(k,it.src,it.lab));
          else{const p=it.pt().clone();add({k,t:ttl(k,it.lab),tag:it.src,cam:orbit(p,N*.3,.9,side(p))})}});
        add(bloomF(T.season)||(T.season==='冬'?snowF(T.season):null));
        add(land(T.two?'river':{海辺:'sea',川沿い:'river',山あい:'mountain',丘の上:'hill'}[T.ter],'地形'));
        lms.filter(x=>CARD[x.k]).sort((a,b)=>a.d-b.d).forEach(x=>add(lmF(x,'名所')));sky.forEach(add);
        /* a town with fewer than 3: what else it has to see (見どころ): its sea or river, its birds, its fields, its woods */
        const more=[()=>land(all.some(c=>c.t==='sea')?'sea':'river','見どころ'),()=>{let b=null;world.traverse(o=>{if(!b&&o.userData.bird)b=o});
            return b&&birdF({pt:()=>world.localToWorld(b.position.clone())},'birds','見どころ')},
          ()=>{const p=cell(all.filter(c=>c.t==='field'));return p&&{k:'fields',t:ttl('fields'),tag:'見どころ',cam:orbit(p,N*.3,.88,side(p))}},
          ()=>{const p=cell(all.filter(c=>c.o&&c.o.k==='t'));return p&&{k:'forest',t:ttl('forest'),tag:'見どころ',cam:orbit(p,N*.3,.9,side(p))}}];
        for(const m of more)if(out.length<3)add(m())}
      finally{TT=T0}return out}
    return {go,stop,place:tplace,tick,list,feat"""

JS7 = r"""/* 案5b ループ動画 (after 案5): about 9 s at 30 frames a second, in four parts.
   1 the title (shTitle): on the cards' cream, the app's name 「名前からできるまち」, then the name big, then each character with what it made, a small island at the foot;
   2 that screen lifts and the town comes down into place as in the app (at 1.8 times its pace), seen whole and slowly nearer;
   3 flashes: for each of the town's features (R3.co.feat: its symbol, what the name's characters made, the season's flowers, the land; at most 4) a 0.8 s close-up
     with a white flash at the cut and its card's title on a chip (the character it came from, or シンボル, the season, 地形, in the red disc);
   4 the whole town again, nearer and turning on, with its name, whose town it is, the characters' chips and the app's line: the last frame is the thumbnail.
   The town fills the picture (square and tall alike); the text sits on cream tags over it. Every frame is made for its own moment (the town's clock and the camera
   step by 1/30 s). The wide size is the last frame, as a picture */
const SHQ={c0:1.25,b0:1.3,v:1.8,f0:3.05,fd:.8,e:2.75};
const shLen=F=>SHQ.f0+F.length*SHQ.fd+SHQ.e;
const shE=x=>x<=0?0:x>=1?1:(1-Math.cos(x*Math.PI))/2,shA=(s,q,d=.25)=>Math.min(1,Math.max(0,(s-q)/d));
/* a cream tag (rounded) with an optional alpha and scale about its middle */
const shTag=(c,x,y,w,h,r,al=1,sc=1)=>{c.globalAlpha=al;c.save();c.translate(x+w/2,y+h/2);c.scale(sc,sc);c.fillStyle='rgba(255,250,242,.95)';c.beginPath();c.roundRect(-w/2,-h/2,w,h,r);c.fill();c.restore()};
/* a sparkle: a four-pointed star of radius r at (x,y) */
const shStar=(c,x,y,r)=>{c.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,q=i%2?r*.3:r;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.closePath();c.fill()};
/* a soft white cloud w wide, its flat foot at (x,y) */
const shCloud=(c,x,y,w)=>{c.fillStyle='#fff';c.beginPath();c.roundRect(x,y-w*.2,w,w*.2,w*.1);[[.3,.17,.15],[.56,.24,.2],[.8,.14,.13]].forEach(([u,v,r])=>{c.moveTo(x+u*w+r*w,y-v*w);c.arc(x+u*w,y-v*w,r*w,0,7)});c.fill()};
/* a small floating island, a half-width, the middle of its top at (x,y): grass on top with trees and two houses, the earth's sides, the rock under it */
const shIsle=(c,x,y,a)=>{const t=a*.2,P=(col,...q)=>{c.fillStyle=col;c.beginPath();q.forEach(([u,v])=>c.lineTo(x+u*a,y+v*a));c.closePath();c.fill()};
  P('#a07152',[-1,t/a],[0,.5+t/a],[1,t/a],[.32,.95],[0,1.3],[-.36,.9]);P('#86593c',[0,.5+t/a],[1,t/a],[.32,.95],[0,1.3]);
  P('#d39e6b',[-1,0],[0,.5],[0,.5+t/a],[-1,t/a]);P('#b37f52',[0,.5],[1,0],[1,t/a],[0,.5+t/a]);P('#a6d98a',[-1,0],[0,-.5],[1,0],[0,.5]);
  [[-.5,-.02,'t'],[.05,-.3,'h'],[-.18,.12,'t'],[.42,-.04,'h'],[.12,.24,'t'],[.62,.08,'t']].forEach(([u,v,k])=>{const X=x+u*a,Y=y+v*a;
    if(k==='t'){c.fillStyle='#8a6243';c.fillRect(X-a*.02,Y-a*.08,a*.04,a*.08);c.fillStyle='#5daa5c';c.beginPath();c.arc(X,Y-a*.14,a*.1,0,7);c.fill()}
    else{c.fillStyle='#fff6e6';c.fillRect(X-a*.11,Y-a*.16,a*.22,a*.16);c.fillStyle=u<0?'#e0674c':'#6e9fd6';c.beginPath();c.moveTo(X-a*.15,Y-a*.15);c.lineTo(X,Y-a*.3);c.lineTo(X+a*.15,Y-a*.15);c.fill()}})};
/* the title screen, on the cards' cream over the whole height: the app's name high up over a short rule with a sparkle, the name big in the middle
   (two people: the two names on two lines with ＆ between, when tall or when one line would be small) with 「の名前から」 under it, each character with what it made in pills of one width (in two
   columns when there are more than 4), and, where there is room, a small floating island among clouds at the foot: the town to come. All sizes shrink
   together (k) until it fits; the space left is shared out, a little more above the name than below. The parts come in one after another (s: the time) */
const shTitle=(c,W,H,S,s)=>{const m=Math.min(W,H),X=W/2,d=shCv(1,1).getContext('2d'),nm=S.T.two&&(H>W*1.3||shFit(d,S.who,900,m,W*.84)<m*.1)?[S.P.n,S.Q.n]:[S.who],why=S.why,n=why.length,cols=n>4?2:1,rows=Math.ceil(n/cols),
    ink=(t,wt,px)=>{shFont(d,wt,px);const q=d.measureText(t);return [q.actualBoundingBoxAscent,q.actualBoundingBoxDescent]},TT='名前からできるまち',
    tf=shFit(d,TT,900,Math.round(m*.085),W*.8),[ta,tb]=ink(TT,900,tf),cg=m*.04,cw=(W*.86-(cols-1)*cg)/cols;
  /* the sizes at scale k: the name (each line fitted to the width), 「の名前から」, the pills (fitted to their column) and the heights of the three blocks */
  const at=k=>{const nf=Math.min(...nm.map(t=>shFit(d,t,900,Math.round(m*(nm.length>1?.19:.3)*k),W*.84))),lf=Math.round(m*.046*Math.min(1,k*1.15)),af=Math.round(nf*.4),
      L=nm.map(t=>ink(t,900,nf)),[la,lb]=ink('の名前から',700,lf),ag=nf*.16,lg=Math.max(nf*.2,lf*.9),
      hN=L.reduce((h,[u,v])=>h+u+v,0)+(nm.length-1)*(af+2*ag),pf0=Math.round(m*.05*k),
      nat=why.map(q=>{shFont(d,900,pf0);const sw=d.measureText(q.src).width;shFont(d,700,Math.round(pf0*.9));return [sw,d.measureText(q.lab).width]}),
      dw=Math.max(pf0*1.9-6,...nat.map(([a])=>a+pf0*.8)),need=Math.max(0,...nat.map(([,b])=>b))+dw+pf0*1.6,pf=Math.max(8,Math.floor(pf0*Math.min(1,cw/need))),g=Math.round(pf*.55);
    return {nf,lf,af,L,la,lb,ag,lg,hN,pf,g,dw:dw*pf/pf0,pw:Math.min(cw,need*pf/pf0),hB:hN+lg+la+lb,hC:n?rows*Math.round(pf*1.9)+(rows-1)*g:0}};
  const hA=ta+tb+tf*.55+m*.012;let k=1,Z=at(k);while(k>.45&&hA+Z.hB+Z.hC+m*.3>H){k-=.04;Z=at(k)}
  /* the island where at least a little one fits; the space left as gaps: above the title, title to name, name to pills, pills to island, below */
  const room=H-hA-Z.hB-Z.hC-m*.28,ia=Math.min(m*.13,room/1.9),isl=ia>=m*.07,hD=isl?ia*1.8:0,w5=isl?[.85,1.15,1,.75,.75]:[1,1.15,1,1.15,0],
    gp=(H-hA-Z.hB-Z.hC-hD)/w5.reduce((a,b)=>a+b),yA=gp*w5[0],yB=yA+hA+gp*w5[1],yC=yB+Z.hB+gp*w5[2],yD=yC+Z.hC+gp*w5[3];
  const bg=c.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#fffaf2');bg.addColorStop(1,'#fbe8d6');c.fillStyle=bg;c.fillRect(0,0,W,H);
  /* clouds at the edges, drifting a little */
  const dr=s*m*.012;c.globalAlpha=.85;shCloud(c,-m*.06+dr,yA+hA*.2,m*.26);shCloud(c,W-m*.2-dr,yB+Z.hN*.7,m*.24);if(isl){shCloud(c,X-ia*2.4-dr,yD+hD*.82,m*.2);shCloud(c,X+ia*1.15+dr,yD+hD*.62,m*.17)}
  /* the app's name and its rule, a sparkle in the middle */
  const a1=shA(s,0,.3);c.globalAlpha=a1;shLine(c,TT,X,yA+ta-(1-a1)*tf*.4,900,tf,'#cf3b1f',W*.8,'center');const ry=yA+ta+tb+tf*.55;c.fillStyle='#f2c9b8';
  c.fillRect(X-tf*1.9,ry-1,tf*1.4,Math.max(2,m*.004));c.fillRect(X+tf*.5,ry-1,tf*1.4,Math.max(2,m*.004));c.fillStyle='#f5bd45';shStar(c,X,ry,tf*.26);
  /* the name, growing into place, with 「の名前から」 under it; a sparkle at each side above it */
  const a2=shA(s,.3,.25),sc=.9+.1*a2;let y=yB;c.globalAlpha=a2;c.save();c.translate(X,yB+Z.hB/2);c.scale(sc,sc);c.translate(-X,-yB-Z.hB/2);
  nm.forEach((t,j)=>{if(j){shLine(c,'＆',X,y+Z.ag+Z.af*.85,900,Z.af,'#cf3b1f',W,'center');y+=Z.af+2*Z.ag}shLine(c,t,X,y+Z.L[j][0],900,Z.nf,'#26231e',W*.84,'center');y+=Z.L[j][0]+Z.L[j][1]});
  shLine(c,'の名前から',X,y+Z.lg+Z.la,700,Z.lf,'#4d463c',W,'center');c.restore();
  shFont(d,900,Z.nf);const nw=Math.max(...nm.map(t=>d.measureText(t).width)),tw=.75+.25*Math.sin(s*7),sx=Math.min(nw/2+m*.03,W/2-m*.07),sy=yB-(yB-ry)*.42;
  c.globalAlpha=a2;c.fillStyle='#f5bd45';shStar(c,X-sx,sy,m*.032*tw);c.fillStyle='#f4a3a0';shStar(c,X+sx,sy+m*.03,m*.022*(1.75-tw));
  /* the pills, one width, coming in one by one: each character in its red disc and what it made, written in the middle of the rest */
  const ph=Math.round(Z.pf*1.9),rw=cols*Z.pw+(cols-1)*cg;why.forEach((q,j)=>{const a=shA(s,.5+j*.45/Math.max(1,n),.15),px=X-rw/2+(j%cols)*(Z.pw+cg),py=yC+Math.floor(j/cols)*(ph+Z.g)+(1-a)*Z.pf*.6;
    c.globalAlpha=a;c.fillStyle='#fff';c.strokeStyle='#f1dcc6';c.lineWidth=2;c.beginPath();c.roundRect(px,py,Z.pw,ph,ph/2);c.fill();c.stroke();
    c.fillStyle='#fff0e8';c.beginPath();c.roundRect(px+3,py+3,Z.dw,ph-6,(ph-6)/2);c.fill();c.textBaseline='middle';c.textAlign='center';c.fillStyle='#cf3b1f';shFont(c,900,Z.pf);c.fillText(q.src,px+3+Z.dw/2,py+ph/2+1);
    c.fillStyle='#3a2f25';shFit(c,q.lab,700,Math.round(Z.pf*.9),Z.pw-Z.dw-Z.pf*1.2);c.fillText(q.lab,px+3+Z.dw+(Z.pw-Z.dw-3)/2,py+ph/2+1)});
  /* the island floating up into place and bobbing */
  if(isl){const a=shA(s,.15,.35);c.globalAlpha=a;shIsle(c,X,yD+ia*.5+(1-a)*m*.04+Math.sin(s*4)*m*.006,ia)}c.globalAlpha=1};
const shFrame=(c,W,H,S,L,F,s,t)=>{const f=Math.round(Math.min(W,H)/24),tall=H>W,{c0,f0,fd}=SHQ,e0=f0+F.length*fd,i=Math.floor((s-f0)/fd),n=S.why.length,d=shCv(1,1).getContext('2d');
  if(t)R3.at(t);
  /* the town: whole while it builds (slowly nearer), a feature's close-up in each flash, then whole again, nearer still and turning on */
  if(s<f0){const u=shE((s-c0)/(f0-c0));L.whole(c,0,0,1-(tall?.14:.1)*u,.16*u)}else if(s<e0){const [e,p]=F[i].cam((s-f0-i*fd)/fd);L.at(c,0,0,e,p)}
  else{const u=shE((s-e0)/(SHQ.e-.5));L.whole(c,0,0,(tall?.86:.92)-.12*u,.16+.4*u)}
  /* while it builds and in the flashes: the name on a cream card, big enough to read on a phone (tall: at the top in the middle; square: top left),
     the town's name over whose town it is */
  if(s<e0){const a=shA(s,c0+1);if(a){const k=tall?2.1:1.6,nf=Math.round(f*1.25*k),sf=Math.round(f*.68*k),p=f*.8*k,sub=S.who+' のまち',y=tall?f*1.3:f;shFont(c,900,nf);const nw=c.measureText(S.T.name).width;
    shFont(c,700,sf);const w=Math.min(Math.max(nw,c.measureText(sub).width,f*6)+2*p,W-2*f),x=tall?(W-w)/2:f,tx=tall?W/2:x+p,al=tall?'center':'left';shTag(c,x,y,w,f*3*k,f*.7*k,a);
    shLine(c,S.T.name,tx,y+f*1.42*k,900,nf,'#26231e',w-2*p,al);shLine(c,sub,tx,y+f*2.4*k,700,sf,'#6b6459',w-2*p,al);c.globalAlpha=1}}
  /* a flash's caption: the chip of its tag and title, low in the middle, popping in */
  if(s>=f0&&s<e0){const q=F[i],u=(s-f0-i*fd),cf=Math.round(f*(tall?1.3:1.15)),w=shChip(d,0,0,q.tag,q.t,cf,W-2*f),h=Math.round(cf*1.9),k=shE(u/.14),
      y=H-(tall?H*.17:f*2)-h;c.save();c.globalAlpha=k;c.translate(W/2,y+h/2);c.scale(.86+.14*k,.86+.14*k);shChip(c,-w/2,-h/2,q.tag,q.t,cf,W-2*f);c.restore();c.globalAlpha=1}
  /* the end: the name big on a cream panel at the top, the characters' chips at the bottom */
  if(s>=e0){const a=shA(s,e0+.12,.2),P=tall?f*7.2:f*5.6,nf=Math.round(f*(tall?2.9:2.2));shFont(c,900,nf);
    const pw=tall?W-2*f:Math.min(Math.max(c.measureText(S.T.name).width+f*2,f*14),W-2*f),px=tall?f:f,tx=tall?W/2:px+f,al=tall?'center':'left';
    shTag(c,px,f,pw,P,f*.9,a,.92+.08*a);c.globalAlpha=a;shLine(c,S.T.name,tx,f+nf*1.15,900,nf,'#26231e',pw-f*2,al);
    shLine(c,S.who+' のまち',tx,f+nf*1.15+f*1.5,700,Math.round(f*(tall?1.05:.85)),'#6b6459',pw-f*2,al);shLine(c,SHTAG,tx,f+P-f*.8,700,Math.round(f*(tall?.85:.7)),'#cf3b1f',pw-f*2,al);
    const cf=Math.round(f*(tall?1.15:.85)),ch=shChips(d,S.why,0,0,W-2*f,1e9,cf,'c');c.globalAlpha=shA(s,e0+.45);shChips(c,S.why,f,H-f*(tall?3:1.2)-ch,W-2*f,1e9,cf,'c');c.globalAlpha=1}
  /* the white flash at each cut: into each close-up and back to the whole town */
  if(s>=f0&&s<e0+.2){const k=1-(s-f0-Math.round((s-f0)/fd)*fd)/.2;if(k>0&&k<=1){c.globalAlpha=.88*k*k;c.fillStyle='#fff';c.fillRect(0,0,W,H);c.globalAlpha=1}}
  /* the title screen over everything at first (shTitle); it lifts away as the town comes down */
  const u2=shA(s,c0,.35);if(u2<1){c.save();c.translate(0,-H*u2*u2*(3-2*u2));shTitle(c,W,H,S,s);c.restore()}};
const shText=S=>`${shOpen(S)}名前から、まちができるまで。「${S.T.name}」 ${shWhyTxt(S)}。 #名前からできるまち`;"""

SHOW7 = V[5]['show'].replace(
    "const L=R3.lens(B[2],B[3],1.12,{ss:clip?1:2});if(!clip){shFrame(c,W,H,S,L,B,SHN/30);L.done();cv.toBlob(b=>{if(b)shUse(b,new Image())},'image/png');return}",
    "const L=R3.lens(W,H,1,{ss:clip?1:2}),FT=R3.co.feat(S.T,S.hits,S.lab,L),NF=Math.round(shLen(FT)*30);if(!clip){shFrame(c,W,H,S,L,FT,(NF-1)/30);L.done();cv.toBlob(b=>{if(b)shUse(b,new Image())},'image/png');return}").replace(
    "B=shBox(K,W,H,S.why.length),", "").replace(
    "if(!down){const r=Math.max(0,(s-SHR)*1.6);step(r);down=r>=step.dur}shFrame(c,W,H,S,L,B,s,t);",
    "if(!down){const r=Math.max(0,(s-SHQ.b0)*SHQ.v);step(r);down=r>=step.dur}shFrame(c,W,H,S,L,FT,s,t);").replace(
    "if(++i<SHN)", "if(++i<NF)")
assert SHOW7.count('FT') >= 3 and 'SHN' not in SHOW7 and 'shBox' not in SHOW7, SHOW7

V7 = dict(V[5])
V7.update(js=JS7, show=SHOW7, lens=LENS7, extra=V[5]['extra'] + [(CO_OLD, CO_NEW)])
V[7] = V7


SIZES = {1: "{wide:[1200,630],sq:[1080,1080],tall:[1080,1920]}", 2: "{wide:[1200,630],sq:[1080,1080],tall:[1080,1920]}",
         3: "{wide:[1200,630],sq:[1080,1080],tall:[1080,1920]}", 4: "{wide:[1200,630],sq:[1080,1080],tall:[1080,1920]}",
         5: "{wide:[1200,630],sq:[720,720],tall:[720,1280]}"}
SIZES[7] = SIZES[5]


def blocks(core):
    """the shared code cut into its definitions, each with the comment above it: [(name, text)]"""
    out, cur = [], []
    for ln in core.strip('\n').split('\n'):
        if (ln.startswith('/*') or ln.startswith('const ')) and any(x.startswith('const ') for x in cur):
            out.append(cur)
            cur = []
        cur.append(ln)
    out.append(cur)
    return [(re.match(r'const (\w+)', next(x for x in b if x.startswith('const '))).group(1), '\n'.join(b)) for b in out]


def used(core, code):
    """only the shared definitions the variant's code needs, directly or through another one (no unused code in the app)"""
    bs, keep, txt = blocks(core), set(), code
    while True:
        new = [n for n, t in bs if n not in keep and (n == 'SHF' or re.search(r'\b%s\b' % n, txt))]
        if not new:
            return '\n' + '\n'.join(t for n, t in bs if n in keep) + '\n'
        keep.update(new)
        txt += ''.join(t for n, t in bs if n in new)


def edits(v):
    d = V[v]
    sheet = SHEET % dict(K0=repr(d['sizes'][0][0]), SHOW=d.get('show', SHOW_IMG))
    return [
        (CSS_OLD, CSS_OLD.replace('</style>', CSS + d['css'] + '</style>')),
        (d['btn_old'], d['btn_new']),
        (FOOT_OLD, dialog(d['sizes'], d['data']) + FOOT_OLD),
        ("R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};", "R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};" + d.get('lens', LENS)),
        (LOOK_OLD, LOOK_NEW),
        (LOOK_DEF_OLD, LOOK_DEF_NEW),
        (SHOWN_OLD, SHOWN_NEW),
        (SHOWN_DEF_OLD, SHOWN_DEF_NEW),
        (LINK_OLD, LINK_NEW),
        (OPEN_OLD, OPEN_NEW),
        (COPY_OLD, used(CORE % dict(SIZES=SIZES[v]), d['js'] + sheet) + d['js'] + '\n' + sheet + COPY_OLD),
        (END_OLD, END_NEW),
    ] + d.get('extra', [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=SRC_DEFAULT)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(V))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    vs = sorted(V) if a.check else [a.variant]
    bad = []
    for v in vs:
        for old, _ in edits(v):
            n = t.count(old)
            if n != 1:
                bad.append((v, n, old[:80]))
    if bad:
        for b in bad:
            print('anchor count %d (variant %d): %r' % (b[1], b[0], b[2]))
        sys.exit(1)
    if a.check:
        print('ok: every anchor occurs exactly once (variants %s)' % ', '.join(map(str, vs)))
        return
    if not a.out:
        ap.error('-o OUT is needed (or --check)')
    out = os.path.realpath(a.out)
    if out == FORBIDDEN or out.startswith(FORBIDDEN + os.sep):
        sys.exit('refusing to write under ' + FORBIDDEN)
    for old, new in edits(a.variant):
        t = t.replace(old, new, 1)
    open(out, 'w', encoding='utf-8').write(t)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
