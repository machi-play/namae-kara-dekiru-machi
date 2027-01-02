#!/usr/bin/env python3
"""[tapcard] タップしたら説明文まで出す、ただし効果を隠さない・説明書きを揺らさない
(「タップした時の効果でカードを出さないみたいなのあるけど、カードは説明文まで出してくれてもいい気がしてきた。ただし、効果が見えないことがないように。
また、説明書きが揺れないようにしたい」).

Before (callout 11, later_list 342 「カードで反応が隠れることが多い…「噴水」とだけさりげなく出す」):
 - a tap on a thing that reacts (poke() gives something) showed only a small name tag beside it (.cotag) for 4.5 s; the card with its text opened only on a
   second tap on the thing or a tap on the tag, and then it stood over the thing, so it hid the reaction after all.
 - every frame the card was set again at the thing's point (pin(): above it, tail on the point). A point that moves (an animal hopping, a boat rolling, the train,
   a person, a car: their point is the top of their own box, so it follows them) carried the card with it; the tag was set every frame at the thing's animated box.
   The text box's height was re-measured every frame (maxHeight cleared, the card measured, maxHeight set to the room on that side, which changes with the point's
   height), and both were placed on fractions of a pixel (toFixed(1)) -- the words slid and shimmered while the thing moved.
After: a tap opens the whole card at once, and the thing reacts as it opens (a second tap on the same thing makes it react again; the card stays). The card is set
where it covers neither the thing nor what it does: the box of the thing and its motion on the stage (for the fireworks barge, the sky its shells open in).
It stays where it was set while the thing moves; it is set again only when the view moves (it glides there). Its width and text height are fixed
when it is set and it sits on whole pixels, so the words never reflow or shimmer.
  --variant 1  説明文まで出す＋カードを効果からよける: beside the thing (above, below, right or left, where the whole card fits), its tail toward it
               (ref: a map app's place card that stands clear of its pin; a museum caption set beside the exhibit, not on it)
  --variant 2  説明文は下にまとめる: a panel along the stage's bottom (the top when the thing is low; a corner on a wide stage), a ring on the thing
               (ref: the caption bar of a museum audio guide's screen; a game's dialogue box at the screen edge with a marker on the speaker)
The tour's cards (and the chips' cards) keep their place (pin()) as they are. Cards with no text by design (cards2: 道路, 運動場, ...) stay title-only.
usage: fix_tapcard.py --variant 1|2 (--check | [--src IN] -o OUT)   (never writes inside /home/user/name-town/; IN defaults to the main file)"""
import os, re, sys, argparse
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


TAG_CSS = ("\n.cotag{position:absolute;left:0;top:0;padding:4px 12px 5px;border-radius:999px;background:#fffaf2;color:#3a2f25;border:1.5px solid #f1dcc6;font-weight:800;"
           "font-size:13.5px;line-height:1.3;letter-spacing:.03em;white-space:nowrap;box-shadow:0 2px 8px rgba(80,50,20,.2);pointer-events:auto;cursor:pointer;opacity:0;"
           "transition:opacity .4s ease;visibility:hidden}\n.cotag.on{opacity:1}.cotag:focus-visible{outline:2px solid #e8835f;outline-offset:2px}\n"
           "@media(max-width:600px){.cotag{font-size:12.5px;padding:3px 10px 4px}}\n")
CSS = {1: "\n.cocard.nt::after{display:none}\n/* [noscroll] a card always shows all of its text: no scroll bar, nothing to scroll (「カードにスクロールさせる余地を残さない」) */.cocard .coin{max-height:none!important;overflow:visible}\n",
       2: "\n.cocard.cobar{max-width:none;border-radius:14px}.cocard.nt::after{display:none}.cocard.cobar.pop{animation:cofade .25s ease-out backwards}@keyframes cofade{from{opacity:0}}\n"}

TAG_JS = (
    "    /* 11: a tap on a thing that reacts shows only its name, in a small tag beside it, so its motion is seen whole; a tap on the tag, or a second tap on the thing, opens its card.\n"
    "       The tag keeps beside the thing (right of it, else left, else under it) and fades after a few seconds */\n"
    "    let tag=null;\n"
    "    function tagOff(){if(!tag)return;const e=tag.el;tag=null;e.classList.remove('on');setTimeout(()=>e.remove(),450)}\n"
    "    function tagOn(f,r){tagOff();const e=document.createElement('div');e.className='cotag';e.textContent=r.n;e.setAttribute('role','button');e.tabIndex=0;L.appendChild(e);\n"
    "      const t={el:e,k:f.k,n:r.n,bb:r.bb,t0:performance.now()};tag=t;\n"
    "      const op=ev=>{ev.stopPropagation();ev.preventDefault();if(tag!==t)return;tagOff();openCard(f.k,f.pt,null,!f.pt)};e.addEventListener('click',op);e.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' ')op(ev)});\n"
    "      requestAnimationFrame(()=>e.classList.add('on'));tagPlace()}\n"
    "    function tagPlace(){if(!tag)return;if(performance.now()-tag.t0>4500){tagOff();return}const b=tag.bb&&tag.bb(),R=b&&scrRect(b),e=tag.el,w=cvs.clientWidth,h=cvs.clientHeight;\n"
    "      if(!R||R.r<0||R.l>w||R.b<0||R.t>h){e.style.visibility='hidden';return}const tw=e.offsetWidth,th=e.offsetHeight,G=8;/* clear of the buttons along the top and the bottom of the picture */const Y0=58,Y1=h-64;let x,y=Math.min(Y1-th,Math.max(Y0,R.t+(R.b-R.t)*.4-th/2));\n"
    "      /* the side is chosen once, when the tag first shows, so it does not hop from side to side while the thing moves */\n"
    "      const fr=R.r+G+tw<=w-6,fl=R.l-G-tw>=6;if(!tag.sd)tag.sd=fr?'r':fl?'l':'u';const sd=tag.sd==='r'&&(fr||!fl)||tag.sd==='l'&&!fl&&fr?'r':tag.sd==='u'?'u':'l';\n"
    "      if(sd==='r')x=Math.min(R.r+G,w-6-tw);else if(sd==='l')x=Math.max(6,R.l-G-tw);else{x=Math.min(w-6-tw,Math.max(6,(R.l+R.r)/2-tw/2));y=R.b+G+th<=Y1?R.b+G:Math.max(Y0,R.t-G-th)}\n"
    "      e.style.visibility='visible';e.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`}\n")

# shared: the card of a tap, set once and held still (fxPut), with the variant's choice of where (fxSize: its size; fxPick: its place)
FX_HEAD = r"""    /* [tapcard] a tap opens the whole card at once (a thing that reacts reacts as it opens). The card is set where it covers neither the thing nor what it does
       (its box on the stage, or its boxes: the thing and its motion, when it is tapped), and stays there while the thing moves: it is set again only when the view
       moves (it glides there). Its width and text height are fixed when it is set and it sits on whole pixels, so its words never reflow or shimmer while the thing moves.
       %s */
    const ovl=(a,b)=>Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1])),ovs=(r,Rs)=>Rs.reduce((a,R)=>a+ovl(r,R),0),FXV=new THREE.Vector3();
    /* the thing's rectangles on the stage now (of its box or boxes, else a little square round its point), with a margin; none out of view */
    function fxRects(){const w=cvs.clientWidth,h=cvs.clientHeight,b=card.bb&&card.bb();let rs=b?[].concat(b).map(scrRect).filter(Boolean).map(R=>[R.l,R.t,R.r,R.b]):[];
      /* a 名所, or a thing on its plot, whether it reacts or not (「名所が隠れないようにカードは出す」): the card keeps clear of the whole of it (the middle of its plot, .22 of it in from each edge, from its ground up to its top), so it never stands over the landmark it tells of */
      if(card.pt&&TT){if(card.lb===undefined){const lc=lmCellAt(TT,world.worldToLocal(card.pt().clone()));card.lb=lc?(()=>{const r=lc.o.ref,S=r.S||2,n=TT.lay.N,x0=r.gi-1-n/2,z0=r.gj-1-n/2,m=S*.22;
          return new THREE.Box3().setFromPoints([[x0+m,lc.e*.3,z0+m],[x0+S-m,lmPin(lc)().y,z0+S-m]].map(([a,b,c])=>world.localToWorld(new THREE.Vector3(a,b,c))))})():null}
        if(card.lb){const R=scrRect(card.lb);if(R)rs.push([R.l,R.t,R.r,R.b])}}
      if(!rs.length){const p=card.pt&&card.pt(),q=p&&proj(p,0);if(q)rs=[[q.x-16,q.y-16,q.x+16,q.y+16]]}
      return rs.filter(r=>r[2]>0&&r[0]<w&&r[3]>0&&r[1]<h).map(r=>[r[0]-6,r[1]-6,r[2]+6,r[3]+6])}
    /* the part of the stage on the screen, top to bottom (a stage taller than a phone held sideways is seen in part) */
    const fxVis=()=>{const r=cvs.getBoundingClientRect(),h=cvs.clientHeight,a=Math.max(0,Math.round(-r.top)),b=Math.min(h,Math.round(innerHeight-r.top));return b-a<160?[0,h]:[a,b]};
    /* where the view is: the stage's size, its part on the screen, and four points round the view's target on the stage (they move whenever the view does) */
    const fxSig=()=>{const c=controls.target,o=[cvs.clientWidth,cvs.clientHeight].concat(fxVis());[[0,0,0],[1,0,0],[0,1,0],[0,0,1]].forEach(([a,b,e])=>{const q=proj(FXV.set(c.x+a,c.y+b,c.z+e),0);o.push(q?q.x:1e5,q?q.y:1e5)});return o};
    function fxPut(){const d=card.el,w=cvs.clientWidth,h=cvs.clientHeight,now=performance.now(),Rs=fxRects(),sg=fxSig(),o=card.sg;
      if(!o||o[0]!==sg[0]||o[1]!==sg[1])fxSize(w,h);let to=card.to;
      if(!to||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4));if(!to||c.s!==to.s||c.w!==to.w||c.ih!==to.ih||c.r.some((v,i)=>Math.abs(v-to.r[i])>2))to=c;card.sg=sg}
      if(to!==card.to){card.to=to;d.style.width=to.w;d.style.maxWidth=to.w&&'none';['dn','rt','lf','nt'].forEach(s=>d.classList.toggle(s,to.s===s));d.style.setProperty('--tx',to.tx+'px');d.style.setProperty('--ty',to.ty+'px');if(!card.xy)card.xy=to.r.slice(0,2)}
      const k=reduce.matches?1:1-Math.exp(-(now-(card.t||now))/90);card.t=now;card.xy=card.xy.map((v,i)=>Math.abs(to.r[i]-v)<.5?to.r[i]:v+(to.r[i]-v)*k);
      const x=Math.round(card.xy[0]),y=Math.round(card.xy[1]);if(x!==card.px||y!==card.py){card.px=x;card.py=y;d.style.translate=`${x}px ${y}px`}d.style.visibility='visible';card.vis=1}
"""
V1 = (r"""案1: next to the thing -- above or below it (in a gap between what it does: a firework's burst over its barge), or right or left of it, where the
       whole card fits (a card as wide as the stage, which is lower, is tried too) -- its tail toward the thing; where none fits (the thing fills the stage),
       at the top or the bottom edge, over as little of it as can be""",
r"""    function fxSize(w){const d=card.el,ib=d.firstChild;ib.style.maxHeight='';d.style.width=d.style.maxWidth='';const a=d.offsetWidth,W=w-12;card.sz=[['',a,d.offsetHeight,0]];
      if(W>a+24){d.style.width=W+'px';d.style.maxWidth='none';card.sz.push([W+'px',W,d.offsetHeight,30]);d.style.width=d.style.maxWidth=''}card.to=null}
    function fxPick(Rs,w,h,V){const S=keepOff(),M=6,G=10,p=card.pt&&card.pt(),q=p&&proj(p,0),C=[],
        U=Rs.length?[Math.min(...Rs.map(r=>r[0])),Math.min(...Rs.map(r=>r[1])),Math.max(...Rs.map(r=>r[2])),Math.max(...Rs.map(r=>r[3]))]:null,
        cx=U?(q&&q.x>U[0]&&q.x<U[2]?q.x:(U[0]+U[2])/2):w/2,cy=U?(q&&q.y>U[1]&&q.y<U[3]?q.y:(U[1]+U[3])/2):h/2;
      /* the room from top to bottom over x..x+bw, on the screen: the view buttons and 「まん中に戻る」 (S[1], S[2]) are never under the card; the name card (S[0]) may be, for the while it is open */
      const lim=(x,bw)=>{let t=V[0]+M,b=V[1]-M;S.slice(1).forEach(r=>{if(r[0]<x+bw&&r[2]>x){if(r[1]+r[3]<h)t=Math.max(t,r[3]);else b=Math.min(b,r[1])}});return [t,b]};
      const add=(s,[wd,bw,nh,pen],x,y,ih)=>{ih=Math.ceil(ih);x=Math.round(x);y=Math.round(y);const r=[x,y,x+bw,y+ih];C.push({s,w:wd,r,ih,ov:ovs(r,Rs),ko:ovl(r,S[0]),pen,
        /* the tail (7 px each way from its middle) keeps clear of the card's rounded corners (16 px), so it never sits half on a corner */tx:Math.round(Math.min(bw-26,Math.max(26,cx-x))),ty:Math.round(Math.min(ih-26,Math.max(26,cy-y)))})};
      card.sz.forEach(z=>{const bw=z[1],nh=z[2],x=Math.min(w-M-bw,Math.max(M,cx-bw/2)),[t,b]=lim(x,bw);let y0=t;const gs=[];
        Rs.filter(r=>r[0]<x+bw&&r[2]>x).sort((a,c)=>a[1]-c[1]).forEach(r=>{if(r[1]>y0)gs.push([y0,r[1]]);y0=Math.max(y0,r[3])});if(b>y0)gs.push([y0,b]);
        if(U){gs.forEach(([g0,g1])=>{const up=g1<=cy,a0=g0+(g0>t?G:0),a1=g1-(g1<b?G:0),ih=nh;/* [noscroll] only where the whole card fits: it is never cut short */if(a1-a0>=nh)add(up?'':'dn',z,x,up?a1-ih:a0,ih)});
          for(const [s,sx] of [['rt',U[2]+G],['lf',U[0]-G-bw]])if(sx>=M&&sx+bw<=w-M){const [t2,b2]=lim(sx,bw),ih=nh;add(s,z,sx,Math.max(t2,Math.min(b2-ih,cy-ih/2)),ih)}}
        add('nt',z,x,t,nh);add('nt',z,x,Math.max(t,b-nh),nh)});
      /* covering the thing is worst; then (the text box is never cut short and never scrolls: [noscroll]) lying over the name card, the wider card, then the order above */
      return C.map((c,i)=>[c,c.ov*1e3+c.ko*.1+c.pen+i]).sort((a,b)=>a[1]-b[1])[0][0]}
""")
V2 = (r"""案2: a panel along the edge of the stage (of its part on the screen), as wide as the stage (on a wide stage, a corner's panel under half its width): at the bottom, or at the top when
       the thing is low; it keeps off the name card and the view buttons. It has no tail; the ring marks the thing""",
r"""    function fxSize(w,h){const d=card.el,ib=d.firstChild;ib.style.maxHeight='';d.classList.add('cobar');card.w=(w>h*1.15?Math.min(360,Math.floor(w*.46)):Math.min(w-16,520))+'px';
      d.style.width=card.w;card.bw=d.offsetWidth;card.nh=d.offsetHeight;card.to=null}
    function fxPick(Rs,w,h,V){const S=keepOff(),M=8,bw=card.bw,wide=w>h*1.15,ih=Math.floor(Math.min(card.nh,(V[1]-V[0])*(wide?.5:.36))),C=[];
      /* a dock along an edge of the stage's part on the screen, moved off the name card and the view buttons (down from the top, up from the bottom) */
      const add=(x,top)=>{let y=top?V[0]+M:V[1]-M-ih;for(let k=0;k<4;k++){const o=S.find(b=>ovl([x,y,x+bw,y+ih],b)>0);if(!o)break;y=top?o[3]+4:o[1]-4-ih}
        y=Math.round(y);const r=[x,y,x+bw,y+ih];C.push({s:'nt',w:card.w,r,ih,ov:ovs(r,Rs),ko:ovs(r,S),tx:0,ty:0})};
      if(wide){add(M,false);add(w-M-bw,false);add(w-M-bw,true);add(M,true)}else{const x=Math.round((w-bw)/2);add(x,false);add(x,true)}
      return C.map((c,i)=>[c,c.ov*1e3+c.ko*2+i]).sort((a,b)=>a[1]-b[1])[0][0]}
""")
FX_V = {1: V1, 2: V2}

# which cards are set by fxPut: 案1 a tap's card on a thing (a thing of the bare sky keeps its place under the name card); 案2 every tap's card
TAP = {1: "tap:!!tap&&!!(pt||tap.bb)", 2: "tap:!!tap"}

UP_OLD = ("const f=kindAt(x,y);if(!f){closeCard();tagOff();return}const r=poke(TT,f);if(r){const again=tag&&tag.k===f.k&&tag.n===r.n;tagOff();if(!again){closeCard();tagOn(f,r);return}openCard(f.k,f.pt,null,!f.pt);return}"
          "tagOff();if(card&&!card.chip&&card.k===f.k&&card.pt&&f.pt){const a=card.pt().clone(),b=f.pt();if(a.distanceTo(b)<.6){closeCard();return}}openCard(f.k,f.pt,null,!f.pt)};")
UP_NEW = ("const f=kindAt(x,y);if(!f){closeCard();return}const r=poke(TT,f);\n"
          "      /* the same thing again: one that reacts reacts again and its card stays; else its card closes */\n"
          "      if(card&&!card.chip&&card.k===f.k&&(!card.pt||!f.pt||card.pt().clone().distanceTo(f.pt())<.6)&&(card.tap||!r)){if(!r){closeCard();return}card.bb=r.bb;return}\n"
          "      openCard(f.k,f.pt,null,!f.pt,{bb:r?r.bb:f.pt&&f.pt.bb})};")


def apply(t, v):
    t = rep(t, "line-height:1.65;color:#3a3128}\n" + TAG_CSS, "line-height:1.65;color:#3a3128}\n" + CSS[v])
    t = rep(t, TAG_JS, "")
    t = rep(t, "    const closeCard=()=>{", FX_HEAD % FX_V[v][0] + FX_V[v][1] + "    const closeCard=()=>{")
    t = rep(t, "function openCard(k,pt,chip,sky){closeCard();const el=cardEl(k);if(!el)return;card={k,el,pt,chip,sky:!pt||sky,show:1};",
            "function openCard(k,pt,chip,sky,tap){closeCard();const el=cardEl(k);if(!el)return;card={k,el,pt,chip,sky:!pt||sky,show:1,%s,bb:tap&&tap.bb};" % TAP[v])
    t = rep(t, "function tplace(){tagPlace();if(!card)return;", "function tplace(){if(!card)return;")
    t = rep(t, "      if(card.chip&&!inV){const cr=card.chip.getBoundingClientRect();",
            "      if(card.tap){fxPut();card.at=inV?q0:null}\n      else if(card.chip&&!inV){const cr=card.chip.getBoundingClientRect();")
    t = rep(t, "else card.scr=null;\n      if(card.scr)lay([card]);else pin(q0&&q0.in?q0:null);",
            "else card.scr=null;\n      if(card.scr)lay([card]);else if(!card.tap)pin(q0&&q0.in?q0:null);")
    t = rep(t, UP_OLD, UP_NEW)
    t = rep(t, "function tstop(){clearTimeout(ct);closeCard();tagOff();", "function tstop(){clearTimeout(ct);closeCard();")
    # poke gives the box of what reacted ({bb}); the short names were for the tag only
    t = rep(t, "(for the name tag of 11 and for keeping a card off them)", "(for keeping a card off them and off what they do)")
    t = rep(t, "Gives what reacted ({n: its short name, bb: its box}) or nothing", "Gives what reacted ({bb: its box, with its motion}) or nothing")
    t = rep(t, "const k=f.k,tt=x=>(CARD[x]&&CARD[x].t)||null,night=", "const k=f.k,night=")
    t = rep(t, "if(Math.hypot(l.x,l.z)<.55){rxFountain(top);return {n:'噴水',bb:f.pt&&f.pt.bb||rxBB([top])}}return null}",
            "if(Math.hypot(l.x,l.z)<.55){rxFountain(top);return {bb:rxFB(top)}}return null}")
    t = rep(t, "if(k==='fireworks'){const b=rxShell();return b?{n:'花火',bb:rxBB([b])}:null}", "if(k==='fireworks'){const b=rxShell();return b?{bb:rxFW(b)}:null}")
    t = rep(t, "if(b.userData.barge&&night)rxShell();return {n:tt(k)||'ふね',bb:rxBB([b])}}", "if(b.userData.barge&&night)rxShell();return {bb:b.userData.barge&&night?rxFW(b):rxBB([b])}}")
    t = rep(t, "    const rxBB=os=>()=>{",
            "    /* the barge, and the sky its shells open in: a shell opens 1.7 to 2 over it (give or take .2 to the side); its stars spread about .5 and sink as they fade */\n"
            "    /* the fountain of the square (its basin, .55 round its middle) and its jet, up to 1.45 over its ground */\n"
            "    const rxFB=o=>()=>new THREE.Box3(new THREE.Vector3(-.55,0,-.55),new THREE.Vector3(.55,1.45,.55)).applyMatrix4(o.matrixWorld);\n"
            "    const rxFW=b=>()=>{const p=rxWP(b);return [rxBB([b])(),wbox(new THREE.Box3(new THREE.Vector3(p.x-.75,p.y+1.1,p.z-.75),new THREE.Vector3(p.x+.75,p.y+2.2,p.z+.75)))]};\n"
            "    const rxBB=os=>()=>{")
    a = t.find("    function rxLm(T,k,i,up,top,lp){")
    b = t.find("    /* 8 カメラで案内", a)
    if a < 0 or b < 0 or t.count("    function rxLm(T,k,i,up,top,lp){") != 1:
        sys.exit('anchor: rxLm .. tour')
    seg, n = re.subn(r"\{n:(?:tt\(k\)\|\|)?'[^']*',bb:", "{bb:", t[a:b])
    if n != 24:
        sys.exit('reaction names: %d, not 24' % n)
    return t[:a] + seg + t[b:]


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=(1, 2), required=True)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t, a.variant)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)
