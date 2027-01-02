#!/usr/bin/env python3
r"""[sharevideo] 「まちを送る」: the sheet offers the picture AND a short video of the town (「画像と動画をどっちも使う」).

  python3 fix_sharevideo.py --src IN --variant 1|2 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharevideo.py --src IN --variant 1|2 -o OUT       write the patched app

The sheet (both variants)
  * the picture is made and shown at once, exactly as before, and stays the default each time the sheet opens. Nothing of the video runs
    until 「動画」 is chosen.
  * two plain buttons above 送る: 「絵」 and 「動画」 (the sheet's own white button; the chosen one filled with the sheet's ink). They are there only where
    the browser can record a canvas (MediaRecorder and canvas.captureStream with an mp4 or webm type); elsewhere the sheet is as before.
    「動画」 can be chosen once the picture stands.
  * 「動画」: the clip is recorded then, and what is being recorded is shown live in the sheet (the town coming down) in place of the picture:
    that is the progress. 送る / 保存 are dimmed meanwhile. 「閉じる」 (or Esc), 「絵」, or the page going to the background stop the recording
    at once: the recorder and its stream are stopped, nothing is kept, the town is put back.
  * when it is done it plays in the sheet, looped, muted, inline. 送る shares the video file with the post's text and the link
    (navigator.share with files, asked with navigator.canShare for this very file type); where that is not possible the button is 保存,
    as for the picture (a download of the file). 「文とリンクをコピー」 is unchanged.
  * the finished clip is kept for the town: 「絵」 and 「動画」 again, or the sheet opened again, show it at once. A new town drops it (its URL revoked).

The clip: 720×900 (4:5, the picture's shape), recorded from a 2D canvas that each frame takes the app's own render of the town (its real
sky, lights, snow, fireworks; drawn at 720×900, pixel ratio 1) and draws the words over it, so the words are in the file. No sound.
Type at run time: the first the browser records of mp4 (H.264) / webm (VP9, VP8). 4 Mbit/s (about 0.5 MB a second: 5 to 6 MB for variant 1, 3.3 MB for variant 2, when recorded in real time).
The clock: the clip's time goes on by the real time of each frame, at most 1/10 s a frame (as the app's own coming-down does with 1/20):
a device that draws 10 frames a second or more records in real time (the wait is the clip's length); a slower one records a slower clip
rather than a clip with holes. MediaRecorder records in real time: it cannot be made faster than the clip is long.

  variant 1  (9 to 12 s: 6.8 s, the coming-down's 2.8 s (two people's town with its bridge: 4.9 s) and 0.8 s a close-up) the picture's title (coral label, the name, whose town) on the picture's sky for 1.3 s; it lifts and the town
             comes down by the app's own making animation, at its own pace; then up to 4 close-ups of 0.8 s each, cut with a short white
             flash: the things the name's characters made (their tags as in the picture: the character and what it made, pink / light blue),
             then the town's landmarks (green tag, the symbol first), then the lie of the land (the profile's 地形: the sea, the river, the summit); then the whole town, turning a little, with the title over it.
             With reduced motion: no flashes (plain cuts) and no coming-down (as in the app).
  variant 2  (6.5 s) the town comes down and, from 1.6 s on, one slow half turn round the whole town (ending on the side the picture shows),
             with the name, whose town and the picture's tags on a cream band at the foot (the picture's card). No flashes, no cuts.
A mountain town starts and ends on its starting side, the mountain at the back, as the picture does (variant 2: it swings 50 degrees
instead of turning half round, so the mountain never comes to the front).

The stage: while a clip is recorded the stage is not drawn and its canvas is hidden (it is behind the sheet). The renderer's size and pixel
ratio, the eye's shape (aspect, view offset, near, far), the fog and the shadows' fit are put back afterwards; the eye's place and the point
it looks at are put back after EVERY frame, so a tour about to start reads the real view; the tour and the cards wait (their clock is the
stage's frames) and go on. The coming-down is the app's own (lift / move / land): the town is put back exactly as built. The town's own
motions run on the real clock, as they would on the stage. No random number is drawn.
draw()'s part that fits the eye's planes, the shadow map and the sky to the eye is now view(ph) (moved, not copied), so a clip's frame and
the stage's are fitted by the same code.

Measured headless (software GL, a loaded machine: 1 to 4 town frames a second, so the town's part of the clip is recorded slow; 0 new console messages):
from the tap on 動画 to the playing clip 17 to 38 s for variant 2 and 36 to 135 s for variant 1, that is 2.6 to 12 times the clip's length, going with
the machine's load; recorded as video/mp4 (H.264) 720×900. On a device that draws the town at 10 frames a second or more it is the clip's length plus
the time to take the town apart (under a second there) and 0.15 s. Not tried: real phones, iOS Safari's recorder, a share sheet that takes the file.

Inserted code is marked /* [sharevideo] ... */. Every anchor must occur exactly once. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

CSS_A = ".s6d [hidden]{display:none}\n"
CSS_B = CSS_A + ("/* [sharevideo] 絵 / 動画: two of the sheet's buttons side by side over the others, the chosen one filled; the clip's box is the picture's */\n"
                 ".svt{flex:0 0 100%;display:flex;gap:10px}.svt .btn{flex:1}.s6d .svt .btn[aria-pressed=true]{background:#26231e;color:#fff}"
                 ".s6d .btn:disabled{opacity:.45;cursor:default;filter:none;transform:none}\n")
PANE_A = '  <div class="s6p" id="s6p"></div>\n'
PANE_B = PANE_A + '  <!-- [sharevideo] the clip, while it is recorded and when it plays --><div class="s6p" id="svp" hidden></div>\n'
BTN_A = '<div class="btns"><button type="button" class="btn main" id="s6go">送る</button>'
BTN_B = ('<div class="btns"><!-- [sharevideo] --><div class="svt" id="svt" hidden><button type="button" class="btn" data-v="0" aria-pressed="true">絵</button>'
         '<button type="button" class="btn" data-v="1" aria-pressed="false" disabled>動画</button></div><button type="button" class="btn main" id="s6go">送る</button>')

# the reveal's block: the standing town taken apart once more
REV_A = "  R3.reveal=done=>{const M=PRE;PRE=null;"
REV_B = ("  /* [sharevideo] the standing town taken apart again as at the start of its coming-down (in slices, as R3.make does); go gets {dur: how long the coming-down takes,\n"
         "     step(r): the town as it is r s into it, land(): everything back exactly as built} */\n"
         "  R3.svApart=go=>slices(lift(),()=>true,M=>{move(M,0);go({dur:DUR+M.brD,step:r=>move(M,r),land:()=>land(M)})});\n" + REV_A)

# draw(): the part that fits the eye's planes, the shadows and the sky to the eye becomes view(ph)
VIEW_S = "    /* near and far planes follow the eye's distance, so depth precision stays the same at every zoom */\n"
VIEW_E = "    /* [openperf] while the opening covers the page"
VIEW_PH = "controls.getPolarAngle()"
DRAW_A = "  function draw(t){\n"

LENS_A = "  R3.s6ok=()=>!!world&&!RV&&!PRE&&!R3.busy;\n"
LENS = r"""  /* [sharevideo] the town for the share video: W×H pixels at pixel ratio 1, drawn with its sky as on the stage. While it is open the stage is not drawn and its canvas is hidden.
     L.at(c,e,p,now,oy): one frame into the 2D context c, from the eye e looking at p, the town's own motions at the moment now, the picture shifted up by oy of its height;
     the eye and the point the controls look at are put back after each frame. L.whole(c,k,az,now,oy): the whole town from k times the starting view's distance for that shape
     (a little further for a mountain's summit), turned az from the side the view faces now (a mountain town: from the starting side, the mountain at the back).
     L.take(go): the town taken apart for its coming-down (not with reduced motion), then go(); L.dur: how long the coming-down takes; L.step(r): the town r s into it
     (landed, it is put back exactly as built). L.done(): the town whole again, the sizes, the eye's shape, the fog and the shadows' fit as before, and the stage drawn
     once (given up while the town is being taken apart: as soon as that is through) */
  R3.svlens=(W,H)=>{const V=THREE.Vector3,pr=renderer.getPixelRatio(),sz=renderer.getSize(new THREE.Vector2()),vw=camera.view&&camera.view.enabled?{...camera.view}:null,
      was={a:camera.aspect,n:camera.near,f:camera.far,k:sun.userData.k,fn:scene.fog&&scene.fog.near,ff:scene.fog&&scene.fog.far,v:cvs.style.visibility},
      t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),pk=!!world.userData.peak,need=Math.max(N*1.08/(2*t),N*1.5/(2*t*W/H))*(pk?1.15:1),tg=new V(0,-N*.22+mtDY,0),
      az0=pk?Math.PI/4:Math.atan2(camera.position.x-controls.target.x,camera.position.z-controls.target.z),kp=new V(),kq=new THREE.Quaternion(),kt=new V(),E=new V(),L={peak:pk,dur:0};
    let M=null,st=0/* 0: the town stands; 1: being taken apart; 2: apart; 3: given up while 1 */;R3.busy=L;cvs.style.visibility='hidden';
    if(scene.fog){scene.fog.near*=need/fitD;scene.fog.far*=need/fitD}renderer.setPixelRatio(1);renderer.setSize(W,H,false);composer.setPixelRatio(1);composer.setSize(W,H);camera.aspect=W/H;
    L.at=(c,e,p,now,oy=0)=>{kp.copy(camera.position);kq.copy(camera.quaternion);kt.copy(controls.target);camera.position.copy(e);controls.target.copy(p);camera.lookAt(p);
      if(oy)camera.setViewOffset(W,H,0,oy*H,W,H);else camera.clearViewOffset();if(!reduce.matches)anim.forEach(f=>f(now));fade.forEach(f=>f());
      view(Math.acos((e.y-p.y)/e.distanceTo(p)));camera.updateMatrixWorld();bloom.enabled?composer.render():renderer.render(scene,camera);c.drawImage(cvs,0,0);
      camera.position.copy(kp);camera.quaternion.copy(kq);controls.target.copy(kt)};
    L.whole=(c,k,az,now,oy)=>L.at(c,E.setFromSphericalCoords(need*k,POLAR,az0+az).add(tg),tg,now,oy);
%s    L.take=go=>{if(reduce.matches){go();return}st=1;R3.svApart(m=>{M=m;if(st===3){st=2;L.done();return}st=2;L.dur=M.dur;go()})};
    L.step=r=>{if(st!==2)return;if(r<L.dur)M.step(Math.max(0,r));else{M.land();st=0}};
    L.done=()=>{if(st===1){st=3;return}if(st===2){M.land();st=0}if(scene.fog){scene.fog.near=was.fn;scene.fog.far=was.ff}
      renderer.setPixelRatio(pr);renderer.setSize(sz.x,sz.y,false);composer.setPixelRatio(pr);composer.setSize(sz.x,sz.y);camera.aspect=was.a;
      if(vw)camera.setViewOffset(vw.fullWidth,vw.fullHeight,vw.offsetX,vw.offsetY,vw.width,vw.height);else camera.clearViewOffset();
      camera.near=was.n;camera.far=was.f;camera.updateProjectionMatrix();sun.userData.k=was.k;cvs.style.visibility=was.v;
      if(R3.busy===L)R3.busy=null;lastT=0;if(!document.hidden&&onScreen)draw(performance.now())};
    return L};
"""
# variant 1: a close-up's eye
NEAR = r"""    /* a close-up of the point p (k: from that many times its usual distance): the eye on p's side of the town (a point in the middle: on the view's side), turned aside from there as little as gives a clear line of sight
       (a mountain may stand between); u of the way through, it comes a little nearer and turns a little. Gives [the eye, the point it looks at] */
    L.near=(p,k)=>{const c=new V(p.x,Math.max(0,p.y*.6),p.z),d=(Math.max(2.6,N*.26)+p.y*1.2)*k,s0=Math.hypot(p.x,p.z)>1?Math.atan2(p.x,p.z):az0;let th=s0;
      for(const a of [0,.5,-.5,1,-1,1.6,-1.6,2.4,-2.4,Math.PI])if(!losAt(c,E.setFromSphericalCoords(d,.95,s0+a)).hit){th=s0+a;break}
      return u=>[new V().setFromSphericalCoords(d*(1.08-.14*u),.95,th+(u-.5)*.25).add(c),c]};
"""
CO_A = "    return {go,stop,place:tplace,tick,list,glides:"
CO_B = ("    return {go,stop,place:tplace,tick,list,/* [sharevideo] the town's landmarks, each once: its kind and its pin's point */"
        "lms:T=>{const s=new Set();return T.lay.all.filter(c=>c.o&&c.o.k==='lm'&&c.o.ref&&!s.has(c.o.ref)&&s.add(c.o.ref)).map(c=>({k:c.o.ref.lm,pt:lmPin(c)}))},glides:")

BUILD_A = "n1:v.n1,b1:v.b1};$('s6b').disabled=true;"
BUILD_B = BUILD_A + "/* [sharevideo] the last town's clip is dropped */svDrop();"
CAN_A = "let can=false;try{can=!!navigator.canShare&&navigator.canShare({files:[new File(['x'],'a.png',{type:'image/png'})]})}catch(e){}$('s6go').hidden=!can;$('s6sv').hidden=can;"
CAN_B = "/* [sharevideo] 絵 / 動画 where a clip can be recorded; the sheet opens on the picture (送る or 保存 by what the system takes: svCan) */$('svt').hidden=!svMime();svTab(false);"
GO_A = "$('s6go').addEventListener('click',()=>{if(!s6B)return;navigator.share({files:[s6File()],text:s6Text(s6S)+'\\n'+s6S.link}).catch(()=>{})});\n"
GO_B = "$('s6go').addEventListener('click',()=>{/* [sharevideo] the picture or the clip, whichever is shown */const f=svPick();if(!f)return;navigator.share({files:[f[0]],text:s6Text(s6S)+'\\n'+s6S.link}).catch(()=>{})});\n"
SV_A = "$('s6sv').addEventListener('click',()=>{if(!s6B)return;const a=document.createElement('a');a.href=s6U;a.download=s6File().name;a.click()});\n"
SV_B = "$('s6sv').addEventListener('click',()=>{/* [sharevideo] */const f=svPick();if(!f)return;const a=document.createElement('a');a.href=f[1];a.download=f[0].name;a.click()});\n"
JS_A = "$('s6ln').addEventListener('click',async()=>{const b=$('s6ln');"

HEAD = {
    '1': r"""/* ---- [sharevideo] 「まちを送る」 動画 (fix_sharevideo.py --variant 1): a clip of 720×900, 9 to 12 s: the picture's title on the picture's sky; it lifts and the town
   comes down by the app's own making animation; up to 4 close-ups of what the name's characters made and of the landmarks, each with its tag, cut with a short white
   flash (reduced motion: plain cuts); then the whole town, turning a little, under the title. ---- */
/* b0: the title's time; w: the wait once the town stands; fd: one close-up; e: the end; bps: the file's bit rate */
const SV={b0:1.3,w:.35,fd:.8,e:2.3,bps:4e6};
""",
    '2': r"""/* ---- [sharevideo] 「まちを送る」 動画 (fix_sharevideo.py --variant 2): a clip of 720×900, 6.5 s: the town comes down by the app's own making animation, then one
   slow half turn round the whole town (a mountain town: a swing, the mountain staying at the back), with the name, whose town and the picture's tags on a cream band
   at the foot. No cuts. ---- */
/* o0: when the turn starts (the town is still coming down); od: the turn's time; e: the end, standing still; bps: the file's bit rate */
const SV={o0:1.6,od:4.4,e:.5,bps:4e6};
""",
}
COMMON1 = r"""const svE=x=>x<=0?0:x>=1?1:(1-Math.cos(x*Math.PI))/2;
/* [sharevideo] the type a clip is recorded in: the first this browser records of mp4 (H.264) and webm; '' where a canvas cannot be recorded (then there is no 動画) */
const svMime=()=>window.MediaRecorder&&HTMLCanvasElement.prototype.captureStream?['video/mp4;codecs=avc1.42E01F','video/mp4;codecs=avc1','video/mp4','video/webm;codecs=vp9','video/webm;codecs=vp8','video/webm'].find(m=>MediaRecorder.isTypeSupported(m))||'':'';
"""
TITLE = r"""/* [sharevideo] the picture's title in the picture's own measures (1080 wide): the coral label, the name, whose town between two thin lines; where the time's look has
   a title of its own (th.tt, [sharetitle]): in its ink, with its shadow, 「〜のまち」 and its lines in its size */
const svTitle=(c,S,th)=>{const L=S6L,X=540,tt=th.tt||{},lk=L.labelH/82,lt='名前からできたまち',nt=`「${S.T.name}」`,wt=`${S.who} のまち`,rh=tt.who?tt.who[1]:3;c.textAlign='center';
  c.letterSpacing=5*lk+'px';s6Font(c,900,40*lk);const lw=c.measureText(lt).width+86*lk;c.fillStyle=th.lb[0];c.beginPath();c.roundRect(X-lw/2,L.labelY,lw,L.labelH,L.labelH/2);c.fill();
  c.fillStyle=th.lb[1];c.textBaseline='middle';c.fillText(lt,X+2.5*lk,L.labelY+L.labelH/2+2*lk);c.letterSpacing='0px';c.textBaseline='alphabetic';c.fillStyle=tt.ink||th.ink;
  c.save();if(tt.sh)[c.shadowColor,c.shadowBlur,c.shadowOffsetY]=tt.sh;const nf=s6Fit(c,nt,900,L.nameMax,820);c.fillText(nt,X,L.nameY+nf*.36);
  c.letterSpacing='6px';s6Fit(c,wt,900,tt.who?tt.who[0]:50,700);const hw=c.measureText(wt).width/2,rl=Math.min(110,X-hw-60);c.fillText(wt,X+3,L.whoY);c.restore();
  c.letterSpacing='0px';if(rl>24){c.fillRect(X-hw-26-rl,L.whoY-14-rh,rl,rh);c.fillRect(X+hw+26,L.whoY-14-rh,rl,rh)}};
"""
FRAME = {
    '1': TITLE + r"""/* [sharevideo] what the close-ups show, read on the standing town: the picture's tags whose thing has a place in the town (not a thing of the sky, not one that moves), then the
   landmarks (the symbols first), then the lie of the land (the sea, the river, the summit: the profile's 地形; two people's town: the river between them); at most 4, no two at
   one place. Each: its tag (s6Pill's ground, parts and gap) and cam(u), the eye and the point it looks at */
const svFeat=(S,L)=>{const T=S.T,its=R3.co.list(T,T.s6.hits,T.s6.lab).filter(it=>it.pt&&!it.mv),out=[],land=R3.co.list(T,[{src:'',e:[,,,,{ter:T.two?'川沿い':T.ter}]}],()=>'')[0],green=n=>[S6.green,[['●',900,32,S6.pin],[n,900,54]],18],sym=l=>[T.A,T.B].some(P=>P&&P.lm&&P.lm.k===l.k)?0:1,
    add=(pill,p,k=1)=>{if(p&&out.length<4&&!out.some(f=>f.p.distanceTo(p)<.8))out.push({pill,p:p.clone(),cam:L.near(p,k)})};
  S.ks.forEach(q=>{const it=its.find(it=>it.lab===q.lab&&q.src.includes(it.src));if(it)add([q.who?S6.blue:S6.pink,[[q.src,900,72],[S6SHORT[q.lab]||q.lab,700,46]],30],it.pt())});
  R3.co.lms(T).sort((a,b)=>sym(a)-sym(b)).forEach(l=>{const n=(CLM.find(x=>x.k===(l.k==='zoo'&&T.fx.has('small')?'farm':l.k))||{}).n;if(n)add(green(n),l.pt())});
  if(land.pt&&s6Val('地形'))add(green(s6Val('地形')),land.pt(),/* the land is seen from further off */2);return out};
const svLen=(L,F)=>SV.b0+L.dur+SV.w+F.length*SV.fd+SV.e;
/* [sharevideo] the clip's frame at s seconds (now: the real clock, for the town's own motions) */
const svFrame=(c,W,H,S,L,F,s,now)=>{const th=S6TH[S.T.time]||S6TH.昼,K=W/1080,{b0,w,fd,e}=SV,h0=b0+L.dur+w,e0=h0+F.length*fd,i=Math.floor((s-h0)/fd);S6=th.pal;
  /* the town (under the title it is not drawn): whole, in the frame's middle and slowly nearer, while it comes down; a close-up; whole again, turning on to the picture's side, lower in the frame under the title */
  if(s>=b0-.1){L.step(s-b0);if(s<h0)L.whole(c,1.04-.08*svE((s-b0)/(h0-b0)),-.3,now,-.1);else if(s<e0)L.at(c,...F[i].cam((s-h0-i*fd)/fd),now);else L.whole(c,1-.05*svE((s-e0)/(e-.4)),-.3*(1-svE((s-e0)/(e-.4))),now,-.13)}
  c.save();c.scale(K,K);
  /* the ground the title's ink reads on, fading out at y: the title's own deeper sky where the look has one, else the picture's sky colour */
  const col=th.tt&&th.tt.top?th.tt.top[0]:[1,3,5].map(j=>parseInt(th.sky[0].slice(j,j+2),16)).join(','),veil=y=>{const g=c.createLinearGradient(0,0,0,y);
    g.addColorStop(0,`rgba(${col},.96)`);g.addColorStop(.72,`rgba(${col},.8)`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(0,0,1080,y)};
  /* a close-up's tag, low in the middle on the card's cream, popping in; one too long for the frame is made smaller */
  if(s>=h0&&s<e0){const [bg,parts,g]=F[i].pill,k=svE((s-h0-i*fd)/.14),pw=s6Pill(c,0,0,0,bg,parts,g,46,false),z=Math.min(1,940/pw)*(.86+.14*k);
    c.globalAlpha=k;c.translate(540,1350-200);c.scale(z,z);c.save();c.shadowColor='rgba(20,30,60,.3)';c.shadowBlur=26;c.shadowOffsetY=8;c.fillStyle=S6.cream;c.beginPath();c.roundRect(-pw/2-14,-72,pw+28,144,72);c.fill();c.restore();
    s6Pill(c,-pw/2,-58,116,bg,parts,g,46);c.setTransform(K,0,0,K,0,0);c.globalAlpha=1}
  /* the end: the title over the town's sky, on the picture's own sky colour fading out below it */
  if(s>=e0){c.globalAlpha=svE((s-e0-.1)/.35);veil(560);svTitle(c,S,th);c.globalAlpha=1}
  /* the white flash at each cut: into each close-up and back to the whole town */
  if(F.length&&!reduce.matches&&s>=h0&&s<e0+.2){const k=1-(s-h0-Math.round((s-h0)/fd)*fd)/.2;if(k>0&&k<=1){c.globalAlpha=.88*k*k;c.fillStyle='#fff';c.fillRect(0,0,1080,1350);c.globalAlpha=1}}
  /* the title's screen over everything at first: the picture's sky and clouds, the title in the middle; it lifts away like the app's curtain */
  const u=svE((s-b0+.1)/.45);if(u<1){c.translate(0,-1350*u);const bg=c.createLinearGradient(0,0,0,1350);th.sky.forEach((x,j)=>bg.addColorStop([0,.55,1][j],x));c.fillStyle=bg;c.fillRect(0,0,1080,1350);if(th.tt&&th.tt.top)veil(1350);
    s6Cloud(c,190,1010,1,th.cl);s6Cloud(c,900,1150,.8,th.cl);s6Cloud(c,820,250,.55,th.cl);c.translate(0,400);svTitle(c,S,th)}
  c.restore()};
""",
    '2': r"""const svLen=L=>Math.max(L.dur+.8,SV.o0+SV.od+SV.e);
/* [sharevideo] the clip's frame at s seconds (now: the real clock, for the town's own motions) */
const svFrame=(c,W,H,S,L,s,now)=>{const th=S6TH[S.T.time]||S6TH.昼,K=W/1080,u=svE((s-SV.o0)/SV.od);S6=th.pal;
  /* the town whole, a little above the middle (the band is below it), coming down and then turning to the side the picture shows */
  L.step(s);L.whole(c,1.02-.06*u,(L.peak?-.9:-Math.PI)*(1-u),now,.1);
  /* the band, as the picture's card: the name, whose town, the picture's tags in their rows; it comes up in the first half second */
  c.save();c.scale(K,K);const a=svE((s-.15)/.5),pw=864,G=s6Tags(c,S,pw),ph=G.rows.length>1?68:76,pp=ph+12,ch=236+G.rows.length*pp,cy=1350-46-ch+(1-a)*40;c.globalAlpha=a;
  c.save();c.shadowColor='rgba(20,40,80,.22)';c.shadowBlur=36;c.shadowOffsetY=10;c.fillStyle=S6.cream;c.beginPath();c.roundRect(60,cy,960,ch,S6L.cardR);c.fill();c.restore();
  const nt=`「${S.T.name}」`;c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle=S6.navy;s6Fit(c,nt,900,92,pw);c.fillText(nt,540,cy+118);
  c.fillStyle=S6.lab;s6Fit(c,`${S.who} のまち`,900,38,pw);c.fillText(`${S.who} のまち`,540,cy+178);
  G.rows.forEach((r,i)=>{let x=108+(pw-r.reduce((q,[,w])=>q+w+20*G.k,-20*G.k))/2;r.forEach(([t,w])=>{s6Pill(c,x,cy+212+i*pp,ph,t[0],t[1],t[2],30*G.k);x+=w+20*G.k})});c.restore()};
""",
}
COMMON2 = r"""/* [sharevideo] the sheet's 動画. svV: 動画 is chosen; svC: the town's finished clip {f: its file, u: its URL}, kept until the next town; svR: stops the recording under way */
let svV=false,svC=null,svR=null;
/* 送る where the system's share sheet takes this file, else 保存 */
const svCan=f=>{let can=false;try{can=!!navigator.canShare&&navigator.canShare({files:[f]})}catch(e){}$('s6go').hidden=!can;$('s6sv').hidden=can};
/* what 送る / 保存 take now: [the file, its URL] of the clip or of the picture; null while it is not made */
const svPick=()=>svV?svC&&[svC.f,svC.u]:s6B&&[s6File(),s6U];
const svDrop=()=>{if(svC)URL.revokeObjectURL(svC.u);svC=null};
const svWait=on=>{$('s6go').disabled=$('s6sv').disabled=on};
/* the finished clip in the sheet: looped, muted, inline */
const svPut=()=>{const v=document.createElement('video');v.muted=v.loop=v.autoplay=v.playsInline=true;v.src=svC.u;$('svp').replaceChildren(v);svCan(svC.f);svWait(false)};
/* 絵 or 動画: a recording under way is stopped; 動画 shows the town's clip, or records it */
const svTab=v=>{svV=v;[...$('svt').children].forEach((b,i)=>b.setAttribute('aria-pressed',!!i===v));$('s6p').hidden=v;$('svp').hidden=!v;if(svR)svR();$('svp').replaceChildren();
  if(!v){svCan(new File(['x'],'a.png',{type:'image/png'}));svWait(false);return}svWait(true);if(svC)svPut();else svRec()};
/* recording: the fonts for the words first; the clip's canvas goes into the sheet, so what is recorded is seen; the town is taken apart, then each frame is drawn for
   its moment (the real time gone, at most 1/10 s a frame) while the recorder takes the canvas's stream; at the end, and when it is given up, the town is put back
   (L.done) and the recorder and its stream are stopped. Only a clip recorded to its end is kept */
const svRec=async()=>{const S=s6S,m=svMime(),W=720,H=900,again=()=>svV&&!svR&&!svC&&S===s6S&&$('s6d').open;S6=(S6TH[S.T.time]||S6TH.昼).pal;
  if(!R3.s6ok()){/* a recording just given up is still putting the town back */setTimeout(()=>{if(again())svRec()},200);return}
  const cv=s6Cv(W,H),c=cv.getContext('2d'),L=R3.svlens(W,H),F=svFeat(S,L),st=cv.captureStream(30),rec=new MediaRecorder(st,{mimeType:m,videoBitsPerSecond:SV.bps}),ch=[];let raf=0,s=0,last=0,ok=false;
  const end=()=>{cancelAnimationFrame(raf);svR=null;L.done();if(rec.state==='inactive')st.getTracks().forEach(t=>t.stop());else/* the last frame stands in the file */setTimeout(()=>rec.stop(),ok?150:0)};
  rec.ondataavailable=e=>{if(e.data.size)ch.push(e.data)};
  rec.onstop=()=>{st.getTracks().forEach(t=>t.stop());if(!ok||S!==s6S||S.T!==town)return;const f=new File(ch,`${S.T.name}.${/mp4/.test(m)?'mp4':'webm'}`,{type:m.split(';')[0]});
    svDrop();svC={f,u:URL.createObjectURL(f)};if(svV&&$('s6d').open)svPut()};
  svR=end;$('svp').replaceChildren(cv);
  if(document.fonts)await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,S6T+S.who+S.T.name+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')))).catch(()=>{});
  if(svR!==end)return;
  L.take(()=>{const n=svLen(L,F),one=now=>{if(last)s+=Math.min(.1,(now-last)/1000);last=now;svFrame(c,W,H,S,L,F,Math.min(s,n),now);if(s<n)raf=requestAnimationFrame(one);else{ok=true;end()}};
    svFrame(c,W,H,S,L,F,0,performance.now());rec.start();raf=requestAnimationFrame(one)})};
$('svt').addEventListener('click',e=>{const b=e.target.closest('button');if(b&&(b.dataset.v==='1')!==svV)svTab(b.dataset.v==='1')});
/* 動画 can be chosen once the picture stands; closing the sheet, or the page going to the background, stops a recording */
new MutationObserver(()=>{$('svt').lastChild.disabled=!$('s6p').firstChild}).observe($('s6p'),{childList:true});
$('s6d').addEventListener('close',()=>{if(svR)svR();$('svp').replaceChildren()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&svR)svTab(false)});
"""


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, v):
    for a in (VIEW_S, VIEW_E, DRAW_A):
        if t.count(a) != 1:
            sys.exit('anchor occurs %d times (need exactly 1): %r' % (t.count(a), a[:90]))
    i, j = t.index(VIEW_S), t.index(VIEW_E)
    blk = t[i:j]
    if not (t.index(DRAW_A) < i < j) or blk.count(VIEW_PH) != 1 or blk.count('\n') > 12:
        sys.exit('draw(): the part to move into view() is not as expected')
    t = t[:i] + "    /* [sharevideo] */view(" + VIEW_PH + ");\n" + t[j:]
    t = rep(t, DRAW_A, "  /* [sharevideo] the eye's planes, the shadows' fit and the sky's things fitted to the eye as it is (ph: its slant from straight above): for the stage's frame and for a clip's */\n"
            "  function view(ph){\n" + blk.replace(VIEW_PH, 'ph') + "  }\n" + DRAW_A)
    t = rep(t, CSS_A, CSS_B)
    t = rep(t, PANE_A, PANE_B)
    t = rep(t, BTN_A, BTN_B)
    t = rep(t, REV_A, REV_B)
    t = rep(t, LENS_A, LENS % (NEAR if v == '1' else '') + LENS_A)
    if v == '1':
        t = rep(t, CO_A, CO_B)
    t = rep(t, BUILD_A, BUILD_B)
    t = rep(t, CAN_A, CAN_B)
    t = rep(t, GO_A, GO_B)
    t = rep(t, SV_A, SV_B)
    c2 = COMMON2
    if v == '2':   # no close-ups: nothing is read off the town beforehand
        for old, new in ((",F=svFeat(S,L),st=", ",st="), ("+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')", ""), ("svLen(L,F)", "svLen(L)"),
                         ("svFrame(c,W,H,S,L,F,Math.min(s,n),now)", "svFrame(c,W,H,S,L,Math.min(s,n),now)"), ("svFrame(c,W,H,S,L,F,0,performance.now())", "svFrame(c,W,H,S,L,0,performance.now())")):
            c2 = rep(c2, old, new)
    t = rep(t, JS_A, HEAD[v] + COMMON1 + FRAME[v] + c2 + JS_A)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', choices=['1', '2'], required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read(), a.variant)
    if a.check:
        print('ok')
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('ok')


main()
