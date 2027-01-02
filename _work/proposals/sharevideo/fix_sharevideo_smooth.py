#!/usr/bin/env python3
r"""[sharevideo] 「まちを送る」の動画がかくかくする: the clip is now made frame by frame, so it is even however slow the device is.

  python3 fix_sharevideo_smooth.py --src IN --variant 1|2 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharevideo_smooth.py --src IN --variant 1|2 -o OUT       write the patched app
IN is the app WITHOUT the share video: this script applies fix_sharevideo.py (beside it, same --variant) first, in memory, and then changes how
the clip is recorded. The sheet, the two clips' contents and everything fix_sharevideo.py says about the stage stay as they are.

What was wrong (measured, headless, software GL; the town's frames take 0.25 to 1 s each there)
  * the clip was recorded by MediaRecorder from the canvas's stream: the FILE's time is the wall clock. The clip's own clock went on by the real time
    of each frame, at most 0.1 s a frame, so a device slower than 10 town frames a second drew the town in steps of exactly 0.1 s of the clip
    (10 pictures a second at best) while the file's time ran 2.6 to 12 times longer: the as-recorded files have 36 to 66 frames in 21 to 131 s,
    frame intervals 0.27..1.6 s (median 0.55..1.7 s), none at the nominal 1/30 s.
  * MediaRecorder's encoder also dropped about half of the drawn frames (68 drawn, 36 in the file), so the steps in the file were 0.1 and 0.2 s mixed.
  * for the test page those files were put back to the clip's own speed: 34 to 53 different pictures in 7 to 11.6 s, under 5 a second, each standing
    0.2 s (median). That is the かくかく.
  The video proposals of December (案5 / 5b, share/fix_share.py) did not have this: they gave each drawn frame to the browser's video encoder
  (WebCodecs VideoEncoder) stamped with its own moment i/30 s and wrote the MP4 themselves; the change to MediaRecorder + captureStream (real time)
  in fix_sharevideo.py is what made the clip depend on the device's speed.

What this does
  * every frame is drawn for its own moment i/30 s (the eye, the coming-down, the flashes, the words AND the town's own motions: cars, birds, snow
    step by 1/30 s too) and given to VideoEncoder (H.264 baseline, 720×900, 4 Mbit/s, a key frame every second) with the timestamp i/30 s; the
    encoded frames are written into an MP4 here (svMp4: one video track, every sample 1/30 s long). So the file always has exactly 30 frames a
    second at even intervals and the eye moves by the same step whatever the device; a slow device only takes longer to make it.
  * a frame is never drawn ahead of the real clock (the town's motions run on it, and the stage goes on from the real clock afterwards), so a fast
    device takes the clip's length, as before; a slow one takes (number of frames) × (its time for a frame). The encoder is never given more than
    3 frames ahead.
  * 「動画」 is offered where VideoEncoder takes this H.264 setting (asked once at the start); elsewhere the sheet has the picture only. MediaRecorder
    is no longer used (no second, uneven way to make the clip is kept).
  * stopping (閉じる, Esc, 絵, the page going to the background) closes the encoder and puts the town back, as before.

Variant 1's opening and label (--opening chips, the default for variant 1; --opening title keeps fix_sharevideo.py's title on the picture's sky, 1.3 s, and no label)
  * the clip opens with the December clip's card (svOpen), 2.8 s: on cream, 「名前からできるまち」 in red, the name big with 「の名前から」, and the chips: each
    character of the name with what it made (the picture's own tags, S.ks) and the birth month with its season; two people: a line a name and all their chips;
    more than 4 chips go in two columns; at most 6 chips a person (one person: 11); the name and the chips are made smaller together until the card fits.
    The chips are all there at about 1.1 s and stand until the card lifts at 2.7 s.
  * while the town comes down and in the close-ups a cream label stands at the top left: the town's name over 「〜 のまち」 (as in the December clip); it is
    gone when the end's title comes.

Inserted code is marked /* [sharevideo] ... */. Every anchor must occur exactly once. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'
HERE = os.path.dirname(os.path.abspath(__file__))


def base():
    """fix_sharevideo.py's names (its patch(), its pieces), without running its main()"""
    src = open(os.path.join(HERE, 'fix_sharevideo.py'), encoding='utf-8').read()
    if not src.rstrip().endswith('\nmain()'):
        sys.exit('fix_sharevideo.py: not as expected')
    ns = {}
    exec(compile(src.rstrip()[:-len('main()')], 'fix_sharevideo.py', 'exec'), ns)
    return ns


OK_NEW = r"""/* [sharevideo] the clip's frames a second, and the encoder's setting (H.264 baseline, level 3.1); svOk: this browser's VideoEncoder takes it (asked once; until then, and elsewhere, there is no 動画) */
const SVF=30,SVC={codec:'avc1.42001f',width:720,height:900,bitrate:SV.bps,framerate:SVF,avc:{format:'avc'}};let svOk=false;
if(window.VideoEncoder)VideoEncoder.isConfigSupported(SVC).then(r=>{svOk=!!r.supported}).catch(()=>{});
/* [sharevideo] the MP4 file of the encoded frames ch ([bytes, is a key frame]): one H.264 track W×H (desc: the encoder's avcC), every sample 1/SVF s long, the table the players read
   (sizes, key frames, timing) first, then the frames in one block */
const svMp4=(W,H,desc,ch)=>{const T=new TextEncoder(),n=ch.length,N=(...v)=>{const a=new Uint8Array(v.length*4),d=new DataView(a.buffer);v.forEach((x,i)=>d.setUint32(i*4,x));return a},
    box=(t,...p)=>{const a=new Uint8Array(8+p.reduce((s,x)=>s+x.length,0));new DataView(a.buffer).setUint32(0,a.length);a.set(T.encode(t),4);let o=8;p.forEach(x=>{a.set(x,o);o+=x.length});return a},
    M=N(0x10000,0,0,0,0x10000,0,0,0,0x40000000),ft=box('ftyp',T.encode('isom'),N(512),T.encode('isomiso2avc1mp41')),
    moov=o=>box('moov',box('mvhd',N(0,0,0,SVF,n,0x10000,0x1000000,0,0),M,N(0,0,0,0,0,0,2)),box('trak',box('tkhd',N(3,0,0,1,0,n,0,0,0,0),M,N(W*65536,H*65536)),
      box('mdia',box('mdhd',N(0,0,0,SVF,n,0x55c40000)),box('hdlr',N(0,0),T.encode('vide'),N(0,0,0),T.encode('VideoHandler\0')),
        box('minf',box('vmhd',N(1,0,0)),box('dinf',box('dref',N(0,1),box('url ',N(1)))),
          box('stbl',box('stsd',N(0,1),box('avc1',N(0,1,0,0,0,0,W*65536+H,0x480000,0x480000,0,0x10000),new Uint8Array(30),N(0x18ffff),box('avcC',desc))),
            box('stts',N(0,1,n,1)),box('stss',N(0,ch.filter(x=>x[1]).length,...ch.flatMap((x,i)=>x[1]?[i+1]:[]))),box('stsc',N(0,1,1,n,1)),
            box('stsz',N(0,0,n,...ch.map(x=>x[0].length))),box('stco',N(0,1,o))))))),
    head=ft.length+moov(0).length+8;return [ft,moov(head),box('mdat',...ch.map(x=>x[0]))]};
"""
REC_S = "/* recording: the fonts for the words first;"
REC_E = "$('svt').addEventListener('click',"
REC_NEW = r"""/* recording, frame by frame: the fonts for the words first; the clip's canvas goes into the sheet, so what is recorded is seen; the town is taken apart, then frame i is
   drawn for its own moment i/SVF s (the town's own motions at that moment too) and given to the video encoder stamped with that moment, so the file runs at an even
   SVF frames a second however long a frame took. A frame is never drawn ahead of the real clock, and the encoder is never more than 3 frames behind. After the last
   frame the town is put back (L.done) and the file is written; given up before that, the town is put back, the encoder is closed and nothing is kept */
const svRec=async()=>{const S=s6S,W=720,H=900,again=()=>svV&&!svR&&!svC&&S===s6S&&$('s6d').open;S6=(S6TH[S.T.time]||S6TH.昼).pal;
  if(!R3.s6ok()){/* a recording just given up is still putting the town back */setTimeout(()=>{if(again())svRec()},200);return}
  const cv=s6Cv(W,H),c=cv.getContext('2d'),L=R3.svlens(W,H),F=svFeat(S,L),ch=[];let raf=0,i=0,desc=null,enc=null;
  const end=()=>{cancelAnimationFrame(raf);svR=null;L.done();if(enc&&enc.state!=='closed')enc.close()};
  svR=end;$('svp').replaceChildren(cv);
  if(document.fonts)await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,S6T+S.who+S.T.name+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')))).catch(()=>{});
  if(svR!==end)return;
  L.take(()=>{const n=Math.round(svLen(L,F)*SVF),T0=performance.now();
    enc=new VideoEncoder({output:(k,m)=>{const d=m&&m.decoderConfig&&m.decoderConfig.description;if(d)desc=new Uint8Array(ArrayBuffer.isView(d)?d.buffer.slice(d.byteOffset,d.byteOffset+d.byteLength):d);
      const b=new Uint8Array(k.byteLength);k.copyTo(b);ch.push([b,k.type==='key'])},error:()=>{if(svR===end)svTab(false)}});enc.configure(SVC);
    const one=()=>{if(enc.encodeQueueSize>2||performance.now()<T0+i*1000/SVF){raf=requestAnimationFrame(one);return}
      svFrame(c,W,H,S,L,F,i/SVF,T0+i*1000/SVF);const f=new VideoFrame(cv,{timestamp:Math.round(i*1e6/SVF),duration:Math.round(1e6/SVF)});enc.encode(f,{keyFrame:i%SVF===0});f.close();
      if(++i<n){raf=requestAnimationFrame(one);return}
      svR=null;L.done();enc.flush().then(()=>{enc.close();if(!desc||S!==s6S||S.T!==town)return;const f=new File(svMp4(W,H,desc,ch),`${S.T.name}.mp4`,{type:'video/mp4'});
        svDrop();svC={f,u:URL.createObjectURL(f)};if(svV&&$('s6d').open)svPut()}).catch(()=>{})};
    raf=requestAnimationFrame(one)})};
"""
# variant 2 has no close-ups (as in fix_sharevideo.py)
V2 = ((",F=svFeat(S,L),ch=[]", ",ch=[]"), ("+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')", ""), ("svLen(L,F)", "svLen(L)"), ("svFrame(c,W,H,S,L,F,i/SVF,", "svFrame(c,W,H,S,L,i/SVF,"))
# ---------------------------------------------------------------- variant 1: the opening card and the name's label (--opening chips, the default)
SV_A = "const SV={b0:1.3,w:.35,fd:.8,e:2.3,bps:4e6};"
SV_B = "const SV={b0:2.8,w:.35,fd:.8,e:2.3,bps:4e6};"
CURT_A = """  /* the title's screen over everything at first: the picture's sky and clouds, the title in the middle; it lifts away like the app's curtain */
  const u=svE((s-b0+.1)/.45);if(u<1){c.translate(0,-1350*u);const bg=c.createLinearGradient(0,0,0,1350);th.sky.forEach((x,j)=>bg.addColorStop([0,.55,1][j],x));c.fillStyle=bg;c.fillRect(0,0,1080,1350);if(th.tt&&th.tt.top)veil(1350);
    s6Cloud(c,190,1010,1,th.cl);s6Cloud(c,900,1150,.8,th.cl);s6Cloud(c,820,250,.55,th.cl);c.translate(0,400);svTitle(c,S,th)}
"""
CURT_B = """  /* the opening card over everything at first (svOpen); it lifts away like the app's curtain */
  const u=svE((s-b0+.1)/.45);if(u<1){c.translate(0,-1350*u);svOpen(c,S,s)}
"""
END_A = "  /* the end: the title over the town's sky, on the picture's own sky colour fading out below it */\n"
LABEL = """  /* while the town comes down and in the close-ups: the town's name over whose town it is, on a cream card at the top left; it is gone when the end's title comes */
  if(s<e0){const a=reduce.matches?+(s>=b0):Math.min(1,Math.max(0,(s-b0-.9)/.25));if(a){s6Font(c,900,90);const nw=c.measureText(S.T.name).width,sub=S.who+' のまち';s6Font(c,700,49);
    const w=Math.min(Math.max(nw,c.measureText(sub).width,270)+116,990);c.globalAlpha=a;c.fillStyle='rgba(255,250,242,.95)';c.beginPath();c.roundRect(45,45,w,216,50);c.fill();c.textAlign='left';c.textBaseline='alphabetic';
    c.fillStyle='#26231e';s6Fit(c,S.T.name,900,90,w-116);c.fillText(S.T.name,103,147);c.fillStyle='#6b6459';s6Fit(c,sub,700,49,w-116);c.fillText(sub,103,218);c.globalAlpha=1}}
"""
FEAT_A = "/* [sharevideo] what the close-ups show, read on the standing town:"
OPEN_JS = r"""/* [sharevideo] the opening card's chips: the name's characters with what each made, as the picture's tags tell it (S.ks; at most 6 a person, one person's town 11), then the birth
   month and its season where the town has a month */
const svWhy=S=>{const w=S.ks.filter((q,j,a)=>a.slice(0,j).filter(x=>x.who===q.who).length<(S.T.two?6:11)).map(q=>[q.src,q.lab]);if(S.T.mon)w.push([S.T.mon+'月',S.T.season]);return w};
/* [sharevideo] the opening card at s seconds, in the picture's measures (1080×1350): on cream, the app's name in red over a rule with a sparkle; the name big (two people: a line
   each, ＆ between) with 「の名前から」; the chips, one width, coming in one by one (more than 4: two columns), each character in its pale disc and what it made; a little island
   where there is room; clouds at the edges. The name and the chips are made smaller together until all of it fits the height. Reduced motion: all there at once, nothing drifts */
const svOpen=(c,S,s)=>{const W=1080,H=1350,m=W,X=W/2,why=svWhy(S),n=why.length,cols=n>4?2:1,rows=Math.ceil(n/cols),nm=S.T.two?[S.P.n,S.Q.n]:[S.who],TT='名前からできるまち',still=reduce.matches,
    A=(q,d=.25)=>still?1:Math.min(1,Math.max(0,(s-q)/d)),ink=(t,wt,px)=>{s6Font(c,wt,px);const q=c.measureText(t);return [q.actualBoundingBoxAscent,q.actualBoundingBoxDescent]},
    line=(t,y,wt,px,col,w)=>{c.textBaseline='alphabetic';c.textAlign='center';c.fillStyle=col;s6Fit(c,t,wt,px,w);c.fillText(t,X,y)},
    star=(x,y,r)=>{c.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,q=i%2?r*.3:r;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.closePath();c.fill()},
    cloud=(x,y,w)=>{c.fillStyle='#fff';c.beginPath();c.roundRect(x,y-w*.2,w,w*.2,w*.1);[[.3,.17,.15],[.56,.24,.2],[.8,.14,.13]].forEach(([u,v,r])=>{c.moveTo(x+u*w+r*w,y-v*w);c.arc(x+u*w,y-v*w,r*w,0,7)});c.fill()},
    isle=(x,y,a)=>{const P=(col,...q)=>{c.fillStyle=col;c.beginPath();q.forEach(([u,v])=>c.lineTo(x+u*a,y+v*a));c.closePath();c.fill()};
      P('#a07152',[-1,.2],[0,.7],[1,.2],[.32,.95],[0,1.3],[-.36,.9]);P('#86593c',[0,.7],[1,.2],[.32,.95],[0,1.3]);P('#d39e6b',[-1,0],[0,.5],[0,.7],[-1,.2]);P('#b37f52',[0,.5],[1,0],[1,.2],[0,.7]);P('#a6d98a',[-1,0],[0,-.5],[1,0],[0,.5]);
      [[-.5,-.02,1],[.05,-.3,0],[-.18,.12,1],[.42,-.04,0],[.12,.24,1],[.62,.08,1]].forEach(([u,v,tree])=>{const x1=x+u*a,y1=y+v*a;
        if(tree){c.fillStyle='#8a6243';c.fillRect(x1-a*.02,y1-a*.08,a*.04,a*.08);c.fillStyle='#5daa5c';c.beginPath();c.arc(x1,y1-a*.14,a*.1,0,7);c.fill()}
        else{c.fillStyle='#fff6e6';c.fillRect(x1-a*.11,y1-a*.16,a*.22,a*.16);c.fillStyle=u<.2?'#e0674c':'#e8a33d';c.beginPath();c.moveTo(x1-a*.15,y1-a*.15);c.lineTo(x1,y1-a*.3);c.lineTo(x1+a*.15,y1-a*.15);c.fill()}})},
    tf=s6Fit(c,TT,900,Math.round(m*.085),W*.8),[ta,tb]=ink(TT,900,tf),cg=m*.04,cw=(W*.86-(cols-1)*cg)/cols;
  /* the sizes at scale k: the name (each line fitted to the width), 「の名前から」, the chips (fitted to their column) and the heights of the blocks */
  const at=k=>{const nf=Math.min(...nm.map(t=>s6Fit(c,t,900,Math.round(m*(nm.length>1?.19:.3)*k),W*.84))),lf=Math.round(m*.046*Math.min(1,k*1.15)),af=Math.round(nf*.4),
      L=nm.map(t=>ink(t,900,nf)),[la,lb]=ink('の名前から',700,lf),ag=nf*.16,lg=Math.max(nf*.2,lf*.9),hN=L.reduce((h,[u,v])=>h+u+v,0)+(nm.length-1)*(af+2*ag),pf0=Math.round(m*.05*k),
      nat=why.map(([a,b])=>{s6Font(c,900,pf0);const sw=c.measureText(a).width;s6Font(c,700,Math.round(pf0*.9));return [sw,c.measureText(b).width]}),
      dw=Math.max(pf0*1.9-6,...nat.map(([a])=>a+pf0*.8)),need=Math.max(0,...nat.map(([,b])=>b))+dw+pf0*1.6,pf=Math.max(8,Math.floor(pf0*Math.min(1,cw/need))),g=Math.round(pf*.55);
    return {nf,lf,af,L,la,lb,ag,lg,hN,pf,g,dw:dw*pf/pf0,pw:Math.min(cw,need*pf/pf0),hB:hN+lg+la+lb,hC:n?rows*Math.round(pf*1.9)+(rows-1)*g:0}};
  const hA=ta+tb+tf*.55+m*.012;let k=1,Z=at(k);while(k>.45&&hA+Z.hB+Z.hC+m*.3>H){k-=.04;Z=at(k)}
  /* the island where at least a little one fits; the space left as gaps: above the title, title to name, name to chips, chips to island, below */
  const room=H-hA-Z.hB-Z.hC-m*.28,ia=Math.min(m*.13,room/1.9),isl=ia>=m*.07,hD=isl?ia*1.8:0,w5=isl?[.85,1.15,1,.75,.75]:[1,1.15,1,1.15,0],
    gp=(H-hA-Z.hB-Z.hC-hD)/w5.reduce((a,b)=>a+b),yA=gp*w5[0],yB=yA+hA+gp*w5[1],yC=yB+Z.hB+gp*w5[2],yD=yC+Z.hC+gp*w5[3],dr=still?0:s*m*.012;
  const bg=c.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#fffaf2');bg.addColorStop(1,'#fbe8d6');c.fillStyle=bg;c.fillRect(0,0,W,H);
  c.globalAlpha=.85;cloud(-m*.06+dr,yA+hA*.2,m*.26);cloud(W-m*.2-dr,yB+Z.hN*.7,m*.24);if(isl){cloud(X-ia*2.4-dr,yD+hD*.82,m*.2);cloud(X+ia*1.15+dr,yD+hD*.62,m*.17)}
  const a1=A(0,.3),ry=yA+ta+tb+tf*.55;c.globalAlpha=a1;line(TT,yA+ta-(1-a1)*tf*.4,900,tf,'#cf3b1f',W*.8);c.fillStyle='#f2c9b8';
  c.fillRect(X-tf*1.9,ry-1,tf*1.4,4);c.fillRect(X+tf*.5,ry-1,tf*1.4,4);c.fillStyle='#f5bd45';star(X,ry,tf*.26);
  const a2=A(.3),sc=.9+.1*a2;let y=yB;c.globalAlpha=a2;c.save();c.translate(X,yB+Z.hB/2);c.scale(sc,sc);c.translate(-X,-yB-Z.hB/2);
  nm.forEach((t,j)=>{if(j){line('＆',y+Z.ag+Z.af*.85,900,Z.af,'#cf3b1f',W);y+=Z.af+2*Z.ag}line(t,y+Z.L[j][0],900,Z.nf,'#26231e',W*.84);y+=Z.L[j][0]+Z.L[j][1]});
  line('の名前から',y+Z.lg+Z.la,700,Z.lf,'#4d463c',W);c.restore();
  s6Font(c,900,Z.nf);const nw=Math.max(...nm.map(t=>c.measureText(t).width)),tw=still?1:.75+.25*Math.sin(s*7),sx=Math.min(nw/2+m*.03,W/2-m*.07),sy=yB-(yB-ry)*.42;
  c.globalAlpha=a2;c.fillStyle='#f5bd45';star(X-sx,sy,m*.032*tw);c.fillStyle='#f4a3a0';star(X+sx,sy+m*.03,m*.022*(1.75-tw));
  const ph=Math.round(Z.pf*1.9),rw=cols*Z.pw+(cols-1)*cg;why.forEach(([src,lab],j)=>{const a=A(.5+j*.45/Math.max(1,n),.15),px=X-rw/2+(j%cols)*(Z.pw+cg),py=yC+Math.floor(j/cols)*(ph+Z.g)+(1-a)*Z.pf*.6;
    c.globalAlpha=a;c.fillStyle='#fff';c.strokeStyle='#f1dcc6';c.lineWidth=2;c.beginPath();c.roundRect(px,py,Z.pw,ph,ph/2);c.fill();c.stroke();
    c.fillStyle='#fff0e8';c.beginPath();c.roundRect(px+3,py+3,Z.dw,ph-6,(ph-6)/2);c.fill();c.textBaseline='middle';c.textAlign='center';c.fillStyle='#cf3b1f';s6Font(c,900,Z.pf);c.fillText(src,px+3+Z.dw/2,py+ph/2+1);
    c.fillStyle='#3a2f25';s6Fit(c,lab,700,Math.round(Z.pf*.9),Z.pw-Z.dw-Z.pf*1.2);c.fillText(lab,px+3+Z.dw+(Z.pw-Z.dw-3)/2,py+ph/2+1)});
  if(isl){const a=A(.15,.35);c.globalAlpha=a;isle(X,yD+ia*.5+(1-a)*m*.04+(still?0:Math.sin(s*4)*m*.006),ia)}c.globalAlpha=1};
"""
FONT_A = "S6T+S.who+S.T.name+F.map("
FONT_B = "S6T+S.who+S.T.name+'る'+svWhy(S).join('')+F.map("
TAB_A = "$('svt').hidden=!svMime();"
TAB_A += "svTab(false);"
# nothing of the video's set-up may keep the sheet from opening: without it the sheet is the picture's, as before
TAB_B = "try{$('svt').hidden=!svOk;svTab(false)}catch(e){$('svt').hidden=true}"
CLK_A = "/* [sharevideo] the clip's frame at s seconds (now: the real clock, for the town's own motions) */"
CLK_B = "/* [sharevideo] the clip's frame at s seconds (now: that moment on the town's clock, for its own motions) */"


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, v, opening):
    ns = base()
    t = ns['patch'](t, v)
    mime = ns['COMMON1'].split('\n', 1)[1]          # the comment and svMime (after svE's line)
    t = rep(t, mime, OK_NEW)
    t = rep(t, TAB_A, TAB_B)
    t = rep(t, CLK_A, CLK_B)
    for a in (REC_S, REC_E):
        if t.count(a) != 1:
            sys.exit('anchor occurs %d times (need exactly 1): %r' % (t.count(a), a[:90]))
    new = REC_NEW
    if v == '2':
        for old, nw in V2:
            new = rep(new, old, nw)
    t = t[:t.index(REC_S)] + new + t[t.index(REC_E):]
    if opening == 'chips':
        t = rep(t, SV_A, SV_B)
        t = rep(t, CURT_A, CURT_B)
        t = rep(t, END_A, LABEL + END_A)
        t = rep(t, FEAT_A, OPEN_JS + FEAT_A)
        t = rep(t, FONT_A, FONT_B)
    if 'new MediaRecorder' in t or 'captureStream' in t or 'svMime' in t:
        sys.exit('the old recorder is still referred to')
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', choices=['1', '2'], required=True)
    ap.add_argument('--opening', choices=['chips', 'title'])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    if a.variant == '2' and a.opening:
        sys.exit('--opening is for variant 1 (variant 2 has no opening)')
    t = patch(open(a.src, encoding='utf-8').read(), a.variant, a.opening or ('chips' if a.variant == '1' else None))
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
