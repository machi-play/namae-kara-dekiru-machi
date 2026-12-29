#!/usr/bin/env python3
"""まちを送る, 案6 「空にうかぶまち」 (after the user's mock): fix_share.py with one more variant, 6. Variants 1–5 are untouched.

  python3 fix_share6.py --check [--src IN]                 verify every anchor of variants 1..6 occurs exactly once
  python3 fix_share6.py --src IN -o OUT --variant 6        write the patched app
  python3 fix_share6.py ... --layout FILE.json             the same, with the picture's layout values from FILE.json (see LAYOUT)

  6  空にうかぶまち  the button beside 「このまちを残す」; a 4:5 picture (1080×1350) on a soft sky: a coral label 「名前からできたまち」,
                     the town's name big in navy in 「」, whose town it is between two thin lines, the town itself cut out of its sky as a floating
                     island (the app's own render, drawn twice on black and on white with the sky, sun, moon and clouds put away: the difference
                     gives each pixel's cover), then a cream card: a pink pill per character with its meaning (up to 3), a blue pill with the birth
                     month and season, and six of the profile's rows: 季節・時間 / 地形・人口 / シンボル・名物.
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_share as F

# the picture's layout (SH6L in the app), in px of the 1080×1350 picture. --layout FILE.json (as the tuning page's 「値をコピー」 gives it;
# any of these keys, the rest stay as here) bakes other values in.
LAYOUT = dict(
    labelY=30, labelH=82,          # the coral label: its top, its height (its type and padding follow the height)
    nameY=224, nameMax=152,        # the name: its baseline before the size's share (baseline = nameY + size*.36), its largest size
    whoY=372,                      # 「〜のまち」: its baseline (the two thin lines 17 above it)
    isleTop=30, isleBottom=-16,    # the town: the room from 「〜のまち」 to its top; the gap from its foot to the card (under 0: it overlaps the card)
    isleSide=45, isleMax=1.25,     # the room left and right of it; its largest scale
    isleDY=0,                      # then moved down (or up, under 0) by this
    cardSide=60, cardBottom=50,    # the cream card: the room left and right of it, below it
    cardH=404, cardR=56,           # its height, its corners' radius
    pillY=28, tableY=122,          # in the card: the pills' row and the table, from the card's top
    rowH=88, cardPad=48,           # the table's row pitch; the room inside the card left and right
    cloudY=470, cloudS=1)          # the clouds: the left one's base (the right one 20 lower), their size

BARE_OLD = "R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};"
BARE_NEW = BARE_OLD + r"""
  /* [share] 案6: the town alone, to be cut out of its sky. m 1: the sky put away (backdrop, dome, sun, moon, stars: everything on the scene but the town and the lights),
     the clouds and the haze; m 2: the town as well (the empty backdrop); m 0: all put back. R3.clear(c): the backdrop's plain colour meanwhile */
  R3.bare=m=>{const s=R3.bareS;if(s){s.hid.forEach(o=>o.visible=true);scene.background=s.bg;if(scene.fog){scene.fog.near=s.fn;scene.fog.far=s.ff}renderer.setClearColor(s.cc,s.ca);R3.bareS=null}if(!m)return;
    const t={bg:scene.background,fn:scene.fog&&scene.fog.near,ff:scene.fog&&scene.fog.far,cc:renderer.getClearColor(new THREE.Color()),ca:renderer.getClearAlpha(),hid:[]},off=o=>{if(o.visible){o.visible=false;t.hid.push(o)}};
    scene.children.forEach(o=>{if(o!==world&&!o.isLight)off(o)});world.children.forEach(o=>{if(o.renderOrder===6)off(o)});if(m===2)off(world);
    scene.background=null;if(scene.fog){scene.fog.near=1e6;scene.fog.far=2e6}R3.bareS=t};
  R3.clear=c=>renderer.setClearColor(c,1);"""

JS6 = r"""/* 案6 空にうかぶまち (after the user's mock): a soft sky, a coral label, the town's name big in navy, the town as a floating island cut out of its sky,
   and a cream card: the characters' meanings and the birth month in pills, six of the profile's rows in two columns */
const SH6={navy:'#1d3766',coral:'#f2857a',pink:'#fcd7d3',blue:'#d5e8fb',lab:'#4a86c8',cream:'#fffaf1',rule:'#dfe5ec'},
  SH6SKY={昼:['#86ccf4','#bfe4fa','#eaf7fe'],朝:['#93d2f5','#c8e9fb','#eef8fe'],夕方:['#f6c3a4','#fde2cd','#fff4e8'],夜:['#9fb8e3','#cad9f1','#edf2fb'],},
  SH6T='名前からできたまち季節時間地形人口シンボル名物月のまち「」＆・0123456789,人';
/* the picture's layout, in px of the 1080×1350 picture (fix_share6.py --layout FILE.json bakes other values in) */
const SH6L=@SH6L@;
/* the town cut out of its sky, W×H: drawn on black, on white, and the empty backdrop on white; a pixel's cover is how little it changed between black and white.
   Trimmed to the island (rows and columns with a few covered pixels: a stray snowflake does not count) */
const shIsle=(W,H)=>{const L=R3.lens(W,H),cv=()=>{const v=shCv(W,H);return v.getContext('2d',{willReadFrequently:true})},a=cv(),b=cv(),e=cv();
  R3.bare(1);R3.clear('#000000');L.draw(a,0,0);R3.clear('#ffffff');L.draw(b,0,0);R3.bare(2);L.draw(e,0,0);R3.bare(0);L.done();
  const A=a.getImageData(0,0,W,H),d=A.data,B=b.getImageData(0,0,W,H).data,E=e.getImageData(0,0,1,1).data,k=[0,1,2].map(j=>Math.max(1,E[j])),rw=new Uint16Array(H),cl=new Uint16Array(W);
  for(let i=0,p=0;i<d.length;i+=4,p++){let s=0;for(let j=0;j<3;j++)s+=(B[i+j]-d[i+j])/k[j];const al=Math.min(1,Math.max(0,1-s/3));
    if(al<.01){d[i]=d[i+1]=d[i+2]=d[i+3]=0;continue}for(let j=0;j<3;j++)d[i+j]=Math.min(255,d[i+j]/al);d[i+3]=Math.round(al*255);if(al>.5){rw[(p/W)|0]++;cl[p%W]++}}
  const lo=(v,n)=>{let i=0;while(i<n-1&&v[i]<4)i++;return i},hi=(v,n)=>{let i=n-1;while(i>0&&v[i]<4)i--;return i},x0=lo(cl,W),x1=hi(cl,W),y0=lo(rw,H),y1=hi(rw,H);
  a.putImageData(A,0,0);return {cv:a.canvas,x:x0,y:y0,w:Math.max(1,x1-x0+1),h:Math.max(1,y1-y0+1)}};
/* a soft cloud of round puffs with a flat base, (x,y) its base's middle, s its size */
const shCloud=(c,x,y,s)=>{const g=c.createLinearGradient(0,y-110*s,0,y);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#e4f0fa');c.fillStyle=g;c.beginPath();
  [[-95,-26,42],[-40,-58,60],[30,-72,70],[95,-38,48],[-10,-30,50]].forEach(([dx,dy,r])=>{c.moveTo(x+dx*s+r*s,y+dy*s);c.arc(x+dx*s,y+dy*s,r*s,0,Math.PI*2)});c.roundRect(x-130*s,y-34*s,270*s,34*s,17*s);c.fill()};
/* short yellow strokes sparkling out from the corner (x,y) of the name, at angles q (degrees, screen), apart from each other */
const shSpark=(c,x,y,q,s)=>{c.strokeStyle='#f7d548';c.lineCap='round';c.lineWidth=12*s;q.forEach(a=>{const u=Math.cos(a*Math.PI/180),v=Math.sin(a*Math.PI/180);c.beginPath();c.moveTo(x+u*44*s,y+v*44*s);c.lineTo(x+u*92*s,y+v*92*s);c.stroke()})};
/* a pill: (x,y), height h, its parts [text, weight, size] side by side with gap g; returns its width (dry run with draw false) */
const shPill=(c,x,y,h,bg,parts,g,pad,draw=true)=>{let w=pad*2-g;parts.forEach(([s,wt,px])=>{shFont(c,wt,px);w+=c.measureText(s).width+g});if(!draw)return w;
  c.fillStyle=bg;c.beginPath();c.roundRect(x,y,w,h,h/2);c.fill();c.textBaseline='middle';c.textAlign='left';c.fillStyle=SH6.navy;let cx=x+pad;
  parts.forEach(([s,wt,px])=>{shFont(c,wt,px);c.fillText(s,cx,y+h/2+px*.04);cx+=c.measureText(s).width+g});return w};
/* the profile's value without its reasons in brackets, nested ones too (two people's シンボル keeps both landmarks) */
const sh6Val=k=>{const dt=[...$('prof').querySelectorAll('dt')].find(x=>x.textContent===k);if(!dt)return '';let v=dt.nextElementSibling.textContent;while(/（[^（）]*）/.test(v))v=v.replace(/（[^（）]*）/g,'');return v.trim()};
const shCard=(c,W,H,S)=>{const L=SH6L,T=S.T,sk=SH6SKY[T.time]||SH6SKY.昼,bg=c.createLinearGradient(0,0,0,H);bg.addColorStop(0,sk[0]);bg.addColorStop(.55,sk[1]);bg.addColorStop(1,sk[2]);c.fillStyle=bg;c.fillRect(0,0,W,H);
  const hg=c.createRadialGradient(W/2,240,30,W/2,240,460);hg.addColorStop(0,'rgba(255,255,255,.75)');hg.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=hg;c.fillRect(0,0,W,H);
  shCloud(c,120,L.cloudY,L.cloudS);shCloud(c,W-110,L.cloudY+20,.82*L.cloudS);
  /* the label, its type and padding in step with its height */const lk=L.labelH/82;c.letterSpacing=5*lk+'px';shFont(c,900,40*lk);const lt='名前からできたまち',lw=c.measureText(lt).width+86*lk;c.fillStyle=SH6.coral;c.beginPath();c.roundRect((W-lw)/2,L.labelY,lw,L.labelH,L.labelH/2);c.fill();
  c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';c.fillText(lt,W/2+2.5*lk,L.labelY+L.labelH/2+2*lk);c.letterSpacing='0px';
  /* the name, as big as fits */const nt=`「${T.name}」`,nf=shFit(c,nt,900,L.nameMax,W-260),nw=c.measureText(nt).width;c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle=SH6.navy;c.fillText(nt,W/2,L.nameY+nf*.36);
  shSpark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],1);shSpark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],1);
  /* whose town, between two thin lines */c.letterSpacing='6px';const wt=`${S.who} のまち`,wf=shFit(c,wt,900,50,W-380),ww=c.measureText(wt).width;c.fillStyle=SH6.navy;c.fillText(wt,W/2+3,L.whoY);c.letterSpacing='0px';
  {const ll=Math.min(110,(W-ww)/2-60);if(ll>24){c.fillStyle=SH6.navy;c.fillRect(W/2-ww/2-26-ll,L.whoY-17,ll,3);c.fillRect(W/2+ww/2+26,L.whoY-17,ll,3)}}
  /* the card's place */const cx=L.cardSide,cw=W-2*L.cardSide,cy=H-L.cardBottom-L.cardH,ch=L.cardH;
  /* the town, as large as fits between whose town it is and the card (its foot just over the card's edge: a gap below it under 0), then moved up or down by isleDY, on a soft shadow */
  const I=shIsle(1200,1100),y0=L.whoY+L.isleTop,y1=cy-L.isleBottom,s=Math.min((W-2*L.isleSide)/I.w,(y1-y0)/I.h,L.isleMax),iw=I.w*s,ih=I.h*s,ix=(W-iw)/2,iy=y1-ih+L.isleDY;
  const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)');sg.addColorStop(1,'rgba(60,110,165,0)');c.save();c.translate(W/2,iy+ih*.8);c.scale(iw*.5,ih*.16);c.fillStyle=sg;c.beginPath();c.arc(0,0,1,0,Math.PI*2);c.fill();c.restore();
  c.save();c.shadowColor='rgba(40,90,140,.16)';c.shadowBlur=36;c.shadowOffsetY=10;c.fillStyle=SH6.cream;c.beginPath();c.roundRect(cx,cy,cw,ch,L.cardR);c.fill();c.restore();
  c.imageSmoothingQuality='high';c.drawImage(I.cv,I.x,I.y,I.w,I.h,ix,iy,iw,ih);
  /* the pills: the characters with what they made (pink; characters that made the same thing share one, as in the app's story; up to 3), the birth month and its season (blue);
     all on one line, smaller if need be (padding and gaps too), fewer if still too small */
  const ks=[];S.hits.forEach(h=>{const l=S.lab(h);if(!l)return;const q=ks.find(x=>x.lab===l);if(q){if(!q.src.includes(h.src))q.src+=h.src}else if(!ks.some(x=>x.src.includes(h.src)))ks.push({src:h.src,lab:l})});
  const px=cx+L.cardPad,pw=cw-2*L.cardPad,
    row=(n,k)=>[...ks.slice(0,n).map(q=>[SH6.pink,[[q.src,900,Math.round(48*k)],[q.lab,700,Math.round(30*k)]],Math.round(24*k)]),
      [SH6.blue,T.mon?[[T.mon+'月',900,Math.round(42*k)],[T.season,900,Math.round(42*k)]]:[[T.season,900,Math.round(42*k)]],Math.round(34*k)]],
    wid=(n,k)=>row(n,k).reduce((s,[b,p,g])=>s+shPill(c,0,0,0,b,p,g,30*k,false),0)+n*20*k,fitK=n=>{let k=1;for(let i=0;i<4;i++)k=Math.min(1,k*pw/wid(n,k));return wid(n,k)>pw?k*.97:k};
  let n=Math.min(3,ks.length),k=fitK(n);while(k<.72&&n>1)k=fitK(--n);
  /* one character: as in the mock, its pill centred over the left column and the month's over the right one, when each fits its column */
  const R=row(n,k),ws=R.map(([b,p,g])=>shPill(c,0,0,0,b,p,g,30*k,false)),colw=(pw-56)/2;
  if(n===1&&k===1&&ws.every(w=>w<=colw))R.forEach(([b,p,g],i)=>shPill(c,px+i*(colw+56)+(colw-ws[i])/2,cy+L.pillY,76,b,p,g,30));
  else{let x=px+(pw-wid(n,k))/2;R.forEach(([b,p,g])=>{x+=shPill(c,x,cy+L.pillY,76,b,p,g,30*k)+20*k})}
  /* six of the profile's rows, in two columns */const tr=[['季節','時間'],['地形','人口'],['シンボル','名物']],gw=56,ty=cy+L.tableY;
  c.fillStyle=SH6.rule;c.fillRect(px+colw+gw/2-1,ty+14,2,3*L.rowH-28);
  tr.forEach((r,i)=>r.forEach((key,j)=>{const x=px+j*(colw+gw),y=ty+i*L.rowH;shLine(c,key,x,y+28,700,25,SH6.lab,colw);shLine(c,sh6Val(key)||'—',x,y+70,900,36,SH6.navy,colw);
    if(i<2){c.fillStyle=SH6.rule;c.fillRect(x,y+L.rowH-4,colw,2)}}))};
const shText=S=>`${shOpen(S)}わたしの名前からできたまちは「${S.T.name}」。${shWhyTxt(S)}。 #名前からできるまち`;"""

SHOW6 = r"""const shShow=async()=>{if(!shS)return;const S=shS;if(document.fonts)await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,SH6T+S.who+S.T.name))).catch(()=>{});
  if(S!==shS||!$('shd').open)return;const [W,H]=SHZ[shK],cv=shCv(W,H);shCard(cv.getContext('2d'),W,H,S);cv.toBlob(b=>{if(b)shUse(b,new Image())},'image/png')};"""

def variant6(lay):
    F.V[6] = dict(
        sizes=[('tall', '縦長')], data=False,
        btn_old=F.V[1]['btn_old'], btn_new=F.V[1]['btn_new'],
        css="#shb svg{vertical-align:-3px}#keep:disabled~#shb{opacity:.45;pointer-events:none}#shz{display:none}\n",
        js=JS6.replace('@SH6L@', json.dumps(lay, separators=(',', ':'))), show=SHOW6, extra=[(BARE_OLD, BARE_NEW)])


def load_layout(path):
    """LAYOUT with the values in the JSON file at path (an object of LAYOUT's keys and numbers) put in"""
    with open(path, encoding='utf-8') as f:
        got = json.load(f)
    if not isinstance(got, dict):
        sys.exit('--layout: %s is not a JSON object' % path)
    bad = [k for k, v in got.items() if k not in LAYOUT or isinstance(v, bool) or not isinstance(v, (int, float))]
    if bad:
        sys.exit('--layout: unknown key or not a number: %s (keys: %s)' % (', '.join(bad), ', '.join(LAYOUT)))
    return {**LAYOUT, **got}


variant6(LAYOUT)
F.SIZES[6] = "{tall:[1080,1350]}"

if __name__ == '__main__':
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument('--layout')
    a, rest = ap.parse_known_args()
    if a.layout:
        variant6(load_layout(a.layout))
    sys.argv[1:] = rest
    F.main()
