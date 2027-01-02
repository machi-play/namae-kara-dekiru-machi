#!/usr/bin/env python3
"""[callout] 名前の字の吹き出し: when the town has been made (after 「できました」), show which character of the name became which thing, at the thing itself.

  python3 fix_callout.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never onto the main app)
  python3 fix_callout.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 1  吹き出しが順番に: one bubble a character pops in beside its thing, one after another, then they all fade (ref: picture-book annotations, museum diorama labels)
  --variant 2  小さなピン: small round pins with the character stay on the things; hover or tap opens the bubble; pins fade while the town is turned (ref: Google Maps pins, 観光案内図)
  --variant 3  カメラで案内: a short guided tour, the view gliding to each thing with its one bubble, then back to the whole island; any touch ends it (ref: museum audio guide)
  --variant 4  名前の札からたどる: the characters as chips on the town's name card; tapping one draws a leader line to its thing, a ring glows there and its bubble pops up (ref: 図鑑の索引・引き出し線)
  --variant 5  タップで説明: tap or click a thing of the town (a landmark, the sea, a river, the mountain, a field, a grove, a pond, flowers, snow, the sun, the moon,
               a star, the rainbow, a bird, a house...) and a 名所紹介 card opens beside it: its name, the character it came from, the real place it was made after
               and what happens there; a soft ring pulses on the thing. The chips of 4 open the same cards (ref: a game's 名所紹介 / encyclopedia cards, museum touch maps)
  --variant 6  1 + 5: the bubbles of 1 play once, then taps and the chips open the cards of 5
  --variant 7  6 with the cards written as a game's place introductions (ref: RPG town guides, picture-book encyclopedia entries): what the place is, not how it works
  --variant 8  カメラで案内＋紹介カード: the tour of 3 (then up to 3 of the town's other landmarks), with the thing's card of 5 at each stop (texts of cards8.js, one paragraph, the model note last and small), each stop held
               0.22 s a character (5 to 11 s); afterwards (or once a touch has ended the tour) taps and the chips open the cards (ref: museum audio guide, picture-book encyclopedia)
  --variant 9  8 where a tap almost anywhere opens a card: the town's ordinary things too (trees, lawn, streets, bridges, tunnels, steps, lamps, benches, people, each car model,
               the train out on the line, the island's earth and rock, the beach and its umbrellas, houses / flats / shops, each flower, each zoo or farm animal, the crane);
               a card on a moving thing follows it. Texts: cards8.js, then src/cards9.js (the new keys; a key there replaces 8's card)
  --variant 10 9 + the parts of a landmark told apart (the new district's finished towers and its shops; the city hall's fountain) + タップで反応: the thing tapped moves a little
               and settles within a few seconds (swings swing high, a boat rocks with rings of ripples, a zoo animal turns its head to you and shakes it (the elephant
               raises its trunk), a fountain's jet shoots up once, the library's open book turns a few pages, a cherry in spring lets fall a flurry of petals, a snowy tree
               in winter drops a clump of snow). Code: src/rx10.js (ref: picture-book toys that answer a touch, Animal Crossing / Pikmin small object reactions)

Every replacement is exact-once. Nothing here draws from the town's random stream or changes the town: the bubbles are HTML over the stage, placed each frame
from the finished town (a landmark's top, a cell of the sea/river/field/grove/pond, the summit, a bird, the sun, the moon); a thing of the whole sky
(a clear sky, the stars, the rainbow) is shown at the top of the view. Prefers-reduced-motion: no pop, no glide (3 shows the bubbles in place one at a time).
"""
import argparse, hashlib, os, sys
MAIN = '/home/user/name-town/index.html'
P = {}
P['common.css']=r'''/* [callout] the name's characters at their things: cream bubbles (the colours of the name card and 「まん中に戻る」), the character in its red disc as in the opening's chips */
.co{position:absolute;inset:0;z-index:4;pointer-events:none;overflow:hidden;transition:opacity .6s ease}.co.out{opacity:0}.fig.pre .co{display:none}
.co svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.co circle{fill:#fffaf2;stroke:#c8452b;stroke-width:2}.co line{stroke:#c8452b;stroke-width:1.6;stroke-linecap:round}
.cob{position:absolute;left:0;top:0;display:flex;align-items:center;gap:7px;padding:4px 14px 4px 4px;border-radius:999px;background:#fffaf2;color:#26231e;font-weight:700;font-size:15px;line-height:1.25;white-space:nowrap;box-shadow:0 4px 14px rgba(80,50,20,.22);visibility:hidden;transform-origin:var(--tx,50%) 100%;transition:opacity .35s}
.cob b{display:grid;place-items:center;min-width:30px;height:30px;padding:0 7px;border-radius:999px;background:#fff0e8;color:#cf3b1f;font-size:17px;font-weight:900}
.cob::after{content:'';position:absolute;left:var(--tx,50%);top:100%;margin-left:-7px;border:7px solid transparent;border-top-color:#fffaf2;border-bottom:0}
.cob.dn{transform-origin:var(--tx,50%) 0}.cob.dn::after{top:auto;bottom:100%;border-top:0;border-bottom:7px solid #fffaf2}.cob.gone{opacity:0}
.cob.pop{animation:copop .5s cubic-bezier(.3,1.6,.5,1) backwards}@keyframes copop{from{opacity:0;scale:.5}to{opacity:1;scale:1}}
@media(max-width:600px){.cob{font-size:13px;gap:5px;padding:3px 10px 3px 3px}.cob b{min-width:24px;height:24px;padding:0 5px;font-size:14px}}
@media (prefers-reduced-motion:reduce){.co,.cob{transition:none}.cob.pop{animation:none}}
'''
P['v2.css']=r'''.cop{position:absolute;left:0;top:0;width:32px;height:32px;padding:0;border:0;border-radius:50% 50% 50% 4px;rotate:-45deg;background:#fffaf2;box-shadow:0 3px 10px rgba(80,50,20,.28);cursor:pointer;pointer-events:auto;font:inherit;visibility:hidden}
.cop.sk{border-radius:50%}.cop b{display:block;rotate:45deg;color:#cf3b1f;font-weight:900;font-size:16px;line-height:32px}
.cop[aria-expanded=true]{background:#cf3b1f}.cop[aria-expanded=true] b{color:#fff}.cop:focus-visible{outline:3px solid #ff5a3c;outline-offset:2px}
.co.hid .cop,.co.hid .cob{opacity:0;pointer-events:none}.cop{transition:opacity .2s}.cop.pop{animation:coin .4s cubic-bezier(.3,1.6,.5,1) backwards}@keyframes coin{from{opacity:0;scale:.3}to{opacity:1;scale:1}}
@media(max-width:600px){.cop{width:28px;height:28px}.cop b{font-size:14px;line-height:28px}}
@media (prefers-reduced-motion:reduce){.cop{transition:none}.cop.pop{animation:none}}
'''
P['v4.css']=r'''.coc{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.coc:empty{display:none}
.coc button{font:inherit;font-weight:900;font-size:17px;min-width:36px;height:36px;padding:0 8px;border:1.5px solid #f2d3c6;border-radius:999px;background:#fff6f3;color:#cf3b1f;cursor:pointer}
.coc button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}.coc button:focus-visible{outline:3px solid #ff5a3c;outline-offset:2px}
.coc button.pop{animation:coin .4s cubic-bezier(.3,1.6,.5,1) backwards}@keyframes coin{from{opacity:0;scale:.3}to{opacity:1;scale:1}}
.co line.ld{stroke-dasharray:4 4;stroke-width:1.5}
.cor{position:absolute;left:-22px;top:-22px;width:44px;height:44px;border-radius:50%;border:3px solid #ff8a5c;box-shadow:0 0 12px rgba(255,170,90,.8);animation:coring 1.1s ease-out 2 both}
@keyframes coring{from{opacity:1;scale:.3}to{opacity:0;scale:1.4}}
@media(max-width:600px){.coc button{font-size:15px;min-width:32px;height:32px}}
@media (prefers-reduced-motion:reduce){.coc button.pop{animation:none}.cor{animation:none;opacity:.9;scale:.8}}
'''
P['tap.css']=r'''.cocard{display:block;width:max-content;max-width:min(300px,calc(100% - 24px));padding:0;border-radius:16px;white-space:normal;font-weight:500;font-size:14px;line-height:1.5;text-align:left;pointer-events:auto}
.cocard .coin{max-height:330px;overflow:auto;overscroll-behavior:contain;padding:10px 13px 11px}
.cocard .coH{display:flex;align-items:center;gap:6px;margin:0 0 2px}.cocard .coH b{flex:none}.cocard .coN{font-size:17px;font-weight:900;letter-spacing:.02em;margin-left:2px;line-height:1.3}
.cocard .cot{font-size:12.5px;color:#7a6a58;margin-top:3px}
.cocard .com{font-size:13px;font-weight:700;color:#5f4b38;background:#fbf0e3;border-left:3px solid #e8835f;border-radius:8px;padding:5px 8px;margin-top:6px}
.cocard .coh{font-size:11.5px;font-weight:800;color:#c8452b;letter-spacing:.06em;margin-top:7px}
.cocard .coL{position:relative;padding-left:14px;margin-top:2px}.cocard .coL::before{content:'';position:absolute;left:3px;top:.62em;width:5px;height:5px;border-radius:50%;background:#e8835f}
.cor.cot2{animation:copulse 1.6s ease-out infinite}@keyframes copulse{0%{opacity:.95;scale:.45}70%{opacity:0;scale:1.25}100%{opacity:0;scale:1.25}}
@media(max-width:600px){.cocard{font-size:13px;max-width:min(286px,calc(100% - 16px))}.cocard .coin{padding:8px 11px 9px}.cocard .coN{font-size:15.5px}}
@media (prefers-reduced-motion:reduce){.cor.cot2{animation:none;opacity:.85;scale:.75}}
'''
P['common.js']=r'''  /* [callout] once the town stands: which character of the name became what, shown at the thing itself (a cream speech bubble, the character in red as in the
     opening's chips). Anchors are found on the finished town: a landmark's top, a cell of the sea, river, field, grove or pond, the summit, a flying bird, the sun,
     the moon or the first star; a thing of the whole sky (a clear sky, the stars) is shown in the sky at the top of the view. Nothing here draws from the town's
     random stream or changes the town */
  R3.co=(()=>{
    const fig=$('fig'),L=document.createElement('div'),SV='http://www.w3.org/2000/svg',svg=document.createElementNS(SV,'svg');L.className='co';L.setAttribute('aria-hidden','true');L.appendChild(svg);fig.insertBefore(L,$('home'));
    const ray=new THREE.Raycaster(),DN=new THREE.Vector3(0,-1,0),V=new THREE.Vector3(),W=new THREE.Vector3(),F=new THREE.Vector3();
    let items=[],tm=[],live=()=>false;
    const later=(f,ms)=>tm.push(setTimeout(()=>{if(live())f()},ms)),clear=()=>{tm.forEach(clearTimeout);tm=[]};
    /* the ground or roof right under a point: the first solid surface (no bird, no cloud puff, no sprite, no hidden part) */
    const puff=o=>o.geometry&&o.geometry.type==='SphereGeometry'&&o.material&&o.material.roughness===1&&o.material.emissiveIntensity>0&&o.parent&&o.parent.parent===world;
    const solid=o=>{if(!o.isMesh||puff(o))return false;for(let q=o;q;q=q.parent)if(q.visible===false||q.userData.bird)return false;return true};
    const topAt=(x,z,y0)=>{world.updateMatrixWorld(true);ray.set(world.localToWorld(V.set(x,60,z)),DN);ray.far=200;ray.camera=camera;/* sprites (the lamps' glows) need it */const h=ray.intersectObject(world,true).find(i=>solid(i.object));return h?world.worldToLocal(h.point.clone()).y:y0};
    /* the one cell of a set that stands for it: the one nearest the set's middle, a little toward the starting view's side */
    const rep=cs=>{if(!cs.length)return null;const m=cs.reduce((a,c)=>[a[0]+c.i/cs.length,a[1]+c.j/cs.length],[0,0]);let b=null,bs=1e9;cs.forEach(c=>{const s=Math.hypot(c.i-m[0],c.j-m[1])-.12*(c.i+c.j);if(s<bs){bs=s;b=c}});return b};
    const cellPt=(c,water)=>{const n=town.lay.N,x=c.i-n/2+.5,z=c.j-n/2+.5;return [x,water?.2:topAt(x,z,c.e*.3)+.08,z]};
    const fixed=p=>{const q=new THREE.Vector3(...p);return ()=>world.localToWorld(W.copy(q))};
    /* a landmark's top (c: one of its cells): the highest roof over its plot */
    const lmTop=c=>{const r=c.o.ref,S=r.S||2,x0=r.gi-1-town.lay.N/2,z0=r.gj-1-town.lay.N/2;let y=-9;
      for(let a=.2;a<S;a+=(S-.4)/4)for(let b=.2;b<S;b+=(S-.4)/4)y=Math.max(y,topAt(x0+a,z0+b,-9));return fixed([x0+S/2,Math.max(y,c.e*.3)+.03,z0+S/2])};
    /* where each character's thing is: a function giving its point in the world (null: not there now), or 'sky' */
    function where(T,h,lab){const Lay=T.lay,all=Lay.all,e=h.e[4],f=e.fx||[],cells=q=>all.filter(q),at=(cs,water)=>{const c=rep(cs);return c?fixed(cellPt(c,water)):null};
      const mv=f=>{f.mv=1;return f},spr=s=>s?mv(()=>s.material.opacity>.25?W.copy(s.position):null):null;
      const bird=()=>{const b=[];world.traverse(o=>{if(o.userData.bird)b.push(o)});return b.length?mv(()=>world.localToWorld(W.copy(b[0].position))):null};
      const summit=()=>{const mx=Math.max(...all.map(c=>c.e));return at(cells(c=>c.e===mx&&!isW(c)))};
      const mid=()=>at(cells(c=>!isW(c)&&Math.abs(c.i-Lay.N/2)<3&&Math.abs(c.j-Lay.N/2)<3))||summit();
      /* single characters with their own picture (as their label says): the first star, the crescent, the new moon's stars, the Dipper, the comet, the calm sea, the whale, the fall, the lake */
      const CV={'一':['estar','star'],'壱':['estar','star'],'三':['crescent','moon'],'朔':['nomoon','sky'],'斗':['dipper','sky'],'彗':['comet','sky'],'凪':['calm','sea'],'鯨':['whale','sea'],'滝':['fall','hill'],'湖':['lake','lake'],'雲':[null,'sky']}[h.src];
      if(CV&&(!CV[0]||T.cv.has(CV[0]))){const k=CV[1];if(k==='star')return spr(estar)||'sky';if(k==='moon')return spr(moon)||'sky';if(k==='sea')return at(cells(c=>c.t==='sea'),1)||'sky';if(k==='hill')return summit();if(k==='lake')return at(cells(c=>c.pond))||summit();return 'sky'}
      if(e.lm){const c=all.find(c=>c.o&&c.o.k==='lm'&&c.o.ref&&c.o.ref.lm===e.lm);if(c)return lmTop(c)}
      if(f.includes('birds'))return bird()||'sky';
      if(f.includes('boats'))return at(cells(c=>c.o&&c.o.k==='boat'),1)||at(cells(c=>c.t==='sea'),1);
      if(f.includes('flowers')||e.sflk)return at(cells(c=>c.fld))||at(cells(c=>c.flw))||at(cells(c=>c.pond))||mid();
      if(f.includes('fields'))return at(cells(c=>c.t==='field'))||mid();
      if(f.includes('orchard'))return at(cells(c=>c.o&&c.o.k==='orc'))||mid();
      if(f.includes('bamboo'))return at(cells(c=>c.o&&c.o.k==='bam'))||mid();
      if(f.includes('forest'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();
      if(f.includes('lake'))return at(cells(c=>c.pond))||mid();
      if(f.includes('traffic'))return at(cells(c=>c.t==='road'))||mid();
      if(f.includes('lights')||e.pal!==undefined)return at(cells(c=>c.o&&c.o.k==='b'))||mid();
      if(e.ter==='海辺')return at(cells(c=>c.t==='sea'),1)||mid();
      if(e.ter==='川沿い')return at(cells(c=>c.t==='river'),1)||mid();
      if(e.ter==='山あい'||e.ter==='丘の上')return summit();
      /* the rainbow: the top of its bow, where it is drawn (round the eye); out of view it shows no bubble */
      if(f.includes('rainbow')){const g=world.children.find(o=>o.isGroup&&o.children.length&&o.children.every(m=>m.geometry&&m.geometry.type==='TorusGeometry'));if(g){const r=g.children[0].geometry.parameters.radius;return mv(()=>g.localToWorld(W.set(0,r,0)))}return 'sky'}
      if(f.includes('stars')||f.includes('fireworks')||f.includes('clear')||f.includes('nocloud'))return 'sky';
      if(e.time==='夕方'||e.time==='朝')return spr(sunSpr)||'sky';
      if(e.time==='夜')return spr(moon)||'sky';
      if(e.season||f.includes('snow'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();
      return f.includes('big')||f.includes('small')?mid():'sky'}
    /* the list for this town: the characters the making-of show named (each once), each with its thing */
    function list(T,hits,lab){return hits.map(h=>{let w;try{w=where(T,h,lab)}catch(err){w='sky'}return {src:h.src,lab:lab(h),pt:w==='sky'?null:w,sky:w==='sky',mv:!!(w&&w.mv)}})}
    /* a point on screen: x, y in the stage's pixels, in = inside the stage (with a margin), or null behind the eye */
    const proj=(p,m=10)=>{const w=cvs.clientWidth,h=cvs.clientHeight;camera.getWorldDirection(F);if(V.copy(p).sub(camera.position).dot(F)<=0)return null;V.copy(p).project(camera);const x=(V.x+1)/2*w,y=(1-V.y)/2*h;return {x,y,in:x>m&&x<w-m&&y>m&&y<h-m,w,h}};
    /* the parts of the stage a bubble keeps off: the town's name card, the view buttons, 「まん中に戻る」 */
    const keepOff=()=>{const r0=L.getBoundingClientRect();return ['.sign','.rot','#home:not(.off)'].map(s=>fig.querySelector(s)).filter(e=>e&&e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [r.left-r0.left-4,r.top-r0.top-4,r.right-r0.left+4,r.bottom-r0.top+4]})};
    const hit=(a,b)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];
    /* a bubble: the character in its red disc, then what it became */
    const bubble=it=>{const d=document.createElement('div');d.className='cob';d.innerHTML=`<b>${esc(it.src)}</b><span>${esc(it.lab)}</span>`;L.appendChild(d);return d};
    /* lays out bubbles over their things: each above its point (below it near the top edge; a thing of the whole sky at the top of the view, its tail up),
       kept inside the stage and off the cards and the other bubbles; a bubble pushed off its point keeps a thin leader line to it. A thing out of view (or gone) shows no bubble */
    function lay(list){const S=keepOff(),out=[],ln=[],w=cvs.clientWidth,h=cvs.clientHeight,ph=w<600,ns=list.filter(o=>o.sky&&o.show).length;let skyX=0;
      list.forEach(it=>{const d=it.el;if(!d)return;let q=null;
        if(it.show&&it.scr)q=it.scr;else if(it.show&&it.sky){const k=skyX++;q={x:w*(k+1)/(ns+1),y:Math.max(ph?60:56,h*.1),sky:1}}else if(it.show){const p=it.pt&&it.pt();q=p&&proj(p);if(q&&!q.in)q=null}
        if(!q){d.style.visibility='hidden';it.vis=0;return}
        const bw=d.offsetWidth,bh=d.offsetHeight,G=ph?10:12;let x=Math.min(w-6-bw,Math.max(6,q.x-bw/2)),y=q.sky?q.y:q.y-G-bh,dn=!!q.sky;
        if(!q.sky&&y<6){y=q.y+(q.bh||0)+G;dn=true}
        for(let k=0;k<24;k++){const r=[x,y,x+bw,y+bh],o=S.concat(out).find(b=>hit(r,b));if(!o)break;const up=y-(r[3]-o[1])-4,dw=o[3]+4;
          if(!dn&&up>6)y=up;else if(dw+bh<h-6){y=dw;dn=true}else x=o[2]+4>w-6-bw?Math.max(6,o[0]-4-bw):o[2]+4}
        out.push([x,y,x+bw,y+bh]);d.style.visibility='visible';it.vis=1;it.at=q;d.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`;
        const tx=Math.min(bw-16,Math.max(16,q.x-x));d.style.setProperty('--tx',tx.toFixed(1)+'px');d.classList.toggle('dn',dn);
        if(!q.sky&&!it.scr){const ty=dn?y-G+2:y+bh+G-2,far=Math.hypot(q.x-(x+tx),q.y-ty)>3;ln.push(`<circle cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="${ph?3.5:4}"/>`+(far?`<line x1="${q.x.toFixed(1)}" y1="${q.y.toFixed(1)}" x2="${(x+tx).toFixed(1)}" y2="${(dn?y:y+bh).toFixed(1)}"/>`:''))}});
      svg.innerHTML=ln.join('')}
'''
P['cards.js']=r'''    /* ---- [callout] 名所紹介: one card per kind of thing. Edit the texts here.
       t: the title; m: the real place the design was made after (only where the app's code or its design notes record one; no m, no line);
       l: what happens there, 2-4 short lines, each true of the app. A line is 'text' or [when, 'text']: it shows only when `when` holds for the town
       (lit = 夕方 or 夜, night = 夜, dusk = 夕方, noon = 昼, tw = 朝 or 夕方 (the clocks' hour is kept inside them), 春/夏/秋/冬 = the season, sea = a seaside town, xing = the railway crosses a street,
        whale / calm = the sea's own picture, water = the town has sea or a river, !x = not x). {mon} is the birthday's month ('10月の'), or nothing when a character set the season ---- */
    const CARD={
      light:{t:'白い灯台',m:'入口は野島埼灯台など、明治の石づくりの灯台がモデル',l:[['lit','灯りが2本の光の帯を、ぐるりと回している'],['lit','光の帯は海の上だけ。船のための灯りだから'],['!lit','夕方になると灯りがともり、光の帯が回りだす'],'雪の日も、ランタンの屋根だけは積もらない（灯りのぬくもり）']},
      clock:{t:'時計台',l:['青い屋根に、金のふちの時計が4面',['!tw','針は、町ができたときの本当の時刻をさしている'],['tw','分針は、町ができたときの本当の「分」をさしている'],['lit','夕方と夜は、文字盤と窓にあかりがともる']]},
      mill:{t:'風車',m:'スペイン・ラ・マンチャ地方の白い風車がモデル',l:['羽根はいつも、ゆっくり回りつづける','帽子ごと風上を向く。町の旗や船と同じ風','軸は少し上向き。本物の塔の風車と同じつくり']},
      wheel:{t:'観覧車',l:['大きな輪がゆっくり回る。ゴンドラはいつも水平','ゴンドラは輪の外にぶら下がって進む',['lit','夕方と夜は、ゴンドラがぜんぶ明るく光る']]},
      torii:{t:'丘の鳥居',l:['参道はなし。鳥居だけが野にすっと立つ','海辺の町では、海のきわに立つこともある']},
      hall:{t:'市役所',m:'地方都市によくある、本庁舎と議会棟が並ぶ市役所がモデル',l:['車寄せの「市役所」は、ブロンズの切り文字',['!night','議会棟の屋上で、旗が風にはためく'],['night','夜は旗をおろして、ポールだけ。文字のうしろがふんわり光る'],'前庭の噴水が、ぽこぽこ吹き上がる']},
      hospital:{t:'病院',l:['屋上にはヘリポート。吹き流しが風にゆれる','救急車が、いつでも出られるように止まっている',['lit','夕方と夜は、救急車の赤いランプが点滅']]},
      school:{t:'学校',l:[['!tw','階段の塔の時計は、町ができたときの本当の時刻'],['tw','階段の塔の時計は、町ができたときの本当の「分」'],'校庭にはゴールと鉄棒']},
      park:{t:'公園',l:['ブランコが、ゆらゆらゆれている','黄色い2本すべり台と、砂場もある']},
      stage:{t:'野外ステージ',l:['LEDの大画面の色が、くるくる変わる','スポットライトが左右にスイング','観客はぴょんぴょん跳ねてノリノリ！',['night','夜はスポットの光が、ひときわ明るい']]},
      stadium:{t:'スタジアム',l:['赤いトラックに芝のピッチ、ゴールが2つ','うしろのスコアボードにはボールのマーク',['lit','夕方と夜は照明塔がともり、入口が明るい']]},
      tower:{t:'展望タワー',l:['赤と白の鉄塔の上に、丸い展望デッキ',['lit','夜はてっぺんの赤いライトが点滅する'],['春','春は広場の桜が満開']]},
      fountain:{t:'噴水広場',l:['2段の噴水から、水が吹き上がっては流れ落ちる','水面に、波紋がゆっくり広がっていく']},
      library:{t:'図書館',l:['前庭には、開いた本の形の像','平らな屋根に、青い天窓が3つ']},
      newtown:{t:'新しいビルの工事',l:['タワークレーンが資材をつり上げ、最上階へそっと下ろす','また次の資材へ。工事は休まず続く','クレーンの先の赤いランプが、チカチカ点滅']},
      heart:{t:'ハートの広場',m:'まん中の花壇は、日本の公園の毛氈花壇とイギリスのカーペット花壇がお手本',l:['広場ぜんたいが、大きなハートの形',['!冬','花壇は季節の花で、ハートが入れ子になる'],['冬','冬の花壇は葉ボタンのハート'],'ベンチでは人がひと休み']},
      castle:{t:'お城',m:'ノイシュヴァンシュタイン城の流れをくむ、白いおとぎ話のお城がモデル',l:['白い壁に、ピンクのとんがり屋根','塔のてっぺんの旗が、風にはためく','門の前には、見物の人がふたり']},
      zoo:{t:'動物園',l:['ゾウが鼻をゆらして、耳をぱたぱた','キリンはアカシアの下、ライオンは岩の上でごろり','ペンギンの親が頭を下げると、ヒナが羽をぱたぱた']},
      farm:{t:'ふれあい牧場',l:['馬とヒツジが、頭を下げて草をもぐもぐ','ゾウが鼻をゆらして、耳をぱたぱた','池ではアヒルが、くるくる泳ぐ']},
      temple:{t:'お寺と五重塔',l:['五重塔の5つの屋根は、上ほど小さく','鐘つき堂と、石灯籠もある',['lit','夕方と夜は、五重塔をライトが照らす']]},
      station:{t:'駅',m:'日本の地方の小さな駅がモデル。駅名標はJRの駅名標がお手本',l:['3両の電車が入ってきて、止まって、また走りだす',['xing','踏切が鳴ると遮断機が下り、車は止まって待つ'],'ホームには時計とベンチ、自動販売機']},
      arcade:{t:'商店街',m:'日本の商店街がモデル。魚屋は月島やアメ横、八百屋は戸越銀座がお手本',l:['入口には、通りの名前の赤い大きな幕','透明な屋根の下に、お店が左右に3軒ずつ',['lit','夜はお店の中にあかりがともる']]},
      onsen:{t:'温泉街',l:['露天風呂から、湯けむりがゆらゆら立ちのぼる','湯けむりは、町の風に流されていく','のれんに温泉マーク。道ばたには足湯']},
      lookout:{t:'見晴らし公園',m:'金沢・卯辰山公園の見晴らし台がモデル',l:['丘のいちばん上。木のデッキから町を見わたせる','デッキには望遠鏡とベンチ、うしろに東屋']},
      sea:{t:'海',l:['{mon}海。波が砂浜に寄せては返す','沖から岸へ、うねりがまっすぐやってくる',['whale','沖では、ときどき鯨がジャンプ！'],['calm','今日は凪。波がほとんど立たない']]},
      calm:{t:'凪の海',l:['ガラスのように、しずかな海','白い波がしらも、ほとんど立たない']},
      whale:{t:'鯨',l:['沖でザトウクジラが、海から高くジャンプ！','どぼんと白い泡の輪。潮をふいて、深く潜っていく']},
      river:{t:'川',l:['澄んだ青緑の水が、町を横切って流れる','岸は石積み。道が渡るところだけ橋がかかる']},
      mountain:{t:'山',m:'富士山がモデル',l:['町のうしろにそびえる山。てっぺんには火口','ふもとは森、その上はカラマツ、上は赤茶の火山の砂利',['冬','冬は山の上半分が、雪にすっぽり'],['春','春の雪はまだ少し。谷にすじが残る'],['秋','秋は火口のふちに、はじめての雪']]},
      hill:{t:'丘',l:['町が段々の丘に広がる','段のふちは、芝がまあるくかぶさる','道が丘につきあたると、トンネルになる']},
      fall:{t:'滝',l:['丘の上の池から、水がガラスのように流れ落ちる','落ちるほど白いすじになって、滝つぼへ',['冬','冬は滝が凍っている']]},
      lake:{t:'湖',l:['桟橋にボート。ボートは小さくゆれている','岸をめぐる小道に、湖を向いたベンチ']},
      pond:{t:'池',l:['水の下をコイが泳ぐ','飛び石と、雪見灯籠のある日本庭園の池']},
      flowers:{t:'花畑',l:['花が、畑いっぱいに咲いている','花はふんわり列になって並ぶ（チューリップ畑のように）']},
      fields:{t:'田んぼ',l:[['春','春は水を張った田に、若い苗。水面がきらり'],['夏','夏は青々とした稲がそろう'],['秋','秋は黄金色の稲穂'],['冬','冬の田んぼは、雪でまっしろ'],'ぽってりしたあぜで区切られた田んぼ']},
      forest:{t:'森',l:['町のあちこちに木がこんもり','深い森の中に、町がある']},
      bamboo:{t:'竹林',l:['節のある高い竹が、すらりと並ぶ','てっぺんには、羽のような葉がふさふさ']},
      orchard:{t:'果樹園',l:['日本の果樹園のように、木が季節で姿を変える','実りの季節には、実がたわわ']},
      apple:{t:'りんご園',m:'青森・長野の観光りんご園がモデル',l:[['春','白い花に、濃いピンクのつぼみ。お花見のお客さん'],['夏','小さな青い実に、紙の袋をかける'],['秋','赤いふじと黄色いりんごが実り、りんご狩り！'],['冬','冬は枝を切りそろえ、直売所は冬期休業']]},
      boats:{t:'帆船',l:['沖に2〜6そうの帆船','波に合わせて上下し、かたむく']},
      birds:{t:'鳥',l:['町ごとに1種類。海辺の町ならカモメ','羽ばたいては、すーっと長くすべる','夜は鳥もおやすみ。空には出てこない']},
      snow:{t:'雪',l:[['冬','冬の町に、雪がしんしんと降る'],'動くもの（車・ゴンドラ・鳥）には雪が積もらない']},
      rainbow:{t:'虹',l:['昼の空に、大きな虹がかかる','太陽が42°より低いときだけ出る。本物の虹と同じ']},
      stars:{t:'満天の星',l:['月のない夜は、天の川まで見える','町を回すと、星空もいっしょに回る']},
      estar:{t:'一番星',l:['日が沈んだ西の空に、ひとつだけ光る星','西を向いたときだけ見える。ゆっくりまたたく']},
      moon:{t:'月',l:['月明かりは、月の方角から町を照らす','町を回すと、月もいっしょに回る']},
      crescent:{t:'三日月',l:['細い三日月。光り方も三日月の形','月明かりは、月の方角から町を照らす']},
      nomoon:{t:'新月の星空',l:['新月の夜。空は星たちにおまかせ','町を回すと、星空もいっしょに回る']},
      dipper:{t:'北斗七星',l:['北の空の低いところに、7つ星のひしゃく','ひしゃくの先の2つの星は、北極星のほうを向く']},
      comet:{t:'ほうき星',m:'ヘール・ボップ彗星（1997年）の写真がモデル',l:['まっすぐな青い尾と、ふわっと広がるクリーム色の尾','尾は、沈んだ太陽と反対の向きにのびる']},
      sun:{t:'太陽',l:[['dusk','夕日のまわりに、あたたかい光の帯'],['dusk','町を回すと、夕焼けもいっしょに回る'],['!dusk','太陽は空に止まっていて、町を回すといっしょに回る'],['noon','お昼の太陽の高さは季節で変わる。12月は低く、6月は高い']]},
      clear:{t:'雲ひとつない青空',l:['雲のない、まっさおな空','青空は昼だけのお楽しみ']},
      clouds:{t:'雲',l:['まあるい雲が、ゆっくり島のまわりを流れる','夜でも雲は消えずに残る']},
      fireworks:{t:'花火',l:['花火玉がきらきら上がって、菊の花のように開く','開いた光は、先が明るく、しだれて消えていく',['water','台船から打ち上げ。屋形船が見物している']]},
      lights:{t:'町のあかり',l:[['lit','家々の窓と街灯に、あかりがともる'],['!lit','夕方になると、窓と街灯にあかりがともる']]},
      traffic:{t:'車がたくさん走る道',l:['車は左側通行。交差点で曲がり、信号を守る','トンネルや島のはしから、出たり入ったり']},
      banners:{t:'染め物の旗',l:['通りに、背の高いのぼり旗が並ぶ','旗は風下へ少しなびいて、ゆらゆら']},
      house:{t:'家',l:['まちのにぎわい。屋根の色は一軒ずつちがう']},
      season:{t:'季節',l:['名前の字で、町の季節が決まった','花も田んぼも木の色も、その季節のすがた']},
      size:{t:'町の大きさ',l:['名前の字で、町の大きさが決まった']}};
'''
P['tap.js']=r'''    /* 5 タップで説明 (a game's 名所紹介 / a museum's touch-screen map): a short tap or click on a thing of the town opens its card beside it — the title, the name's
       character it came from, the real place it was made after and what happens there. One card at a time; a tap elsewhere or a drag closes it. A tap is a press that
       ends within 600 ms (by the events' own times) without moving 8 px, so it never fires while the town is turned or zoomed. The characters also stand as chips on the town's name card
       (as in 4): a chip draws a leader line to its thing and opens the same card. Houses get a short card; roads, lawns and plazas get none */
    L.removeAttribute('aria-hidden');const row=document.createElement('span');row.className='coc';fig.querySelector('.sign').appendChild(row);
    let TT=null,HL=null,card=null,ring=null,rmo=null;const SR=new THREE.Raycaster(),NDC=new THREE.Vector2(),Q=new THREE.Vector3();
    const tcond=(T,w)=>{if(w[0]==='!')return !tcond(T,w.slice(1));const tm=T.time,cs=T.lay.all;return w==='lit'?tm==='夕方'||tm==='夜':w==='night'?tm==='夜':w==='dusk'?tm==='夕方':w==='noon'?tm==='昼':w==='tw'?tm==='朝'||tm==='夕方':
      w==='sea'?T.ter==='海辺':w==='whale'||w==='calm'?T.cv.has(w):w==='xing'?cs.some(c=>c.rail&&c.t==='road'):w==='water'?cs.some(c=>c.t==='sea'||c.t==='river'):T.season===w};
    /* the kind of thing a character of the name became (as where() finds it) */
    function kindOf(T,h){const e=h.e[4],f=e.fx||[];const CV={'一':'estar','壱':'estar','三':'crescent','朔':'nomoon','斗':'dipper','彗':'comet','凪':'calm','鯨':'whale','滝':'fall','湖':'lake'}[h.src];
      if(CV&&T.cv.has(CV))return CV;if(h.src==='雲')return 'clouds';
      if(e.lm)return e.lm==='zoo'&&T.fx.has('small')?'farm':e.lm;
      for(const k of ['birds','boats','flowers','fields','orchard','bamboo','forest','lake','traffic','banners','rainbow','stars','fireworks'])if(f.includes(k))return k==='orchard'&&T.lay.all.some(c=>c.o&&c.o.k==='orc'&&c.o.fc==='#e03131')?'apple':k==='lake'&&!T.cv.has('lake')?'pond':k;
      if(e.sflk)return 'flowers';if(f.includes('lights'))return 'lights';if(e.pal!==undefined)return 'house';
      if(e.ter)return {海辺:'sea',川沿い:'river',山あい:'mountain',丘の上:'hill'}[e.ter]||null;
      if(f.includes('clear')||f.includes('nocloud'))return 'clear';
      if(e.time)return e.time==='夜'?(T.cv.has('crescent')?'crescent':'moon'):'sun';
      if(f.includes('snow'))return 'snow';if(e.season)return 'season';if(f.includes('big')||f.includes('small'))return 'size';return null}
    /* the thing under a point of the stage: {k, pt} (pt gives its point in the world, following it if it moves), or null */
    function kindAt(cx,cy){const T=TT;if(!T)return null;const w=cvs.clientWidth,h=cvs.clientHeight;NDC.set(cx/w*2-1,-(cy/h)*2+1);SR.setFromCamera(NDC,camera);SR.far=400;
      /* the sun, the moon, the first star: within 44 px of where it stands (their sprites carry wide glows, so the sprite itself is far too big a target) */
      const sp=[[estar,'estar'],[moon,T.cv.has('crescent')?'crescent':'moon'],[sunSpr,'sun']].filter(([s])=>s&&s.visible&&s.material.opacity>.25);
      let best=null,land=0;for(const [s,k] of sp){const q=proj(s.position,0);if(q&&Math.hypot(q.x-cx,q.y-cy)<44){best={d:camera.position.distanceTo(s.position),k,pt:()=>W.copy(s.position)};break}}
      /* a bird is small and on the move: a tap within 28 px of one counts as on it */
      {let bd=null,dm=28;world.traverse(o=>{if(!o.userData.bird||!o.visible)return;const q=proj(o.getWorldPosition(Q));if(q){const d=Math.hypot(q.x-cx,q.y-cy);if(d<dm){dm=d;bd=o}}});if(bd)return {k:'birds',pt:()=>bd.getWorldPosition(W)}}
      /* the whale's vertices are moved on the CPU every frame, but its bounds are those it was made with: refresh them, so a tap on the whale where it shows finds it */
      world.traverse(o=>{if(o.isMesh&&o.material&&o.material.customProgramCacheKey&&o.material.customProgramCacheKey()==='whale'){o.geometry.computeBoundingSphere();o.geometry.computeBoundingBox()}});
      world.updateMatrixWorld(true);const hs=SR.intersectObject(world,true);
      for(const i of hs){const o=i.object;if(!o.isMesh||puff(o))continue;let vis=true,bird=null,bow=null;for(let q=o;q;q=q.parent){if(q.visible===false)vis=false;if(q.userData.bird)bird=q;if(q.isGroup&&q.parent===world&&q.children.length&&q.children.every(m=>m.geometry&&m.geometry.type==='TorusGeometry'))bow=q}
        if(!vis)continue;if(o.material&&(o.material.opacity<.05||o.material.visible===false))continue;
        if(best&&best.d<i.distance)break;
        if(bird)return {k:'birds',pt:()=>bird.getWorldPosition(W)};
        if(bow){const r=bow.children[0].geometry.parameters.radius;return {k:'rainbow',pt:()=>bow.localToWorld(W.set(0,r,0))}}
        const lp=world.worldToLocal(i.point.clone()),k=cellKind(T,lp,o);if(k===undefined)continue;if(!k)return null;land=1;
        const p=lp.clone();return {k,pt:()=>world.localToWorld(W.copy(p))}}
      if(best)return best;
      /* the bare sky (with no card open): the name's own thing of the whole sky, if it has one */
      if(!land&&!card){const sk=['comet','dipper','nomoon','stars','fireworks','clear','clouds'].find(k=>HL.has(k));if(sk)return {k:sk,pt:null}}return null}
    /* a point on the island: the kind its cell stands for (undefined: look past it, null: nothing to tell) */
    function cellKind(T,p,o){const Lay=T.lay,N=Lay.N,i=Math.floor(p.x+N/2),j=Math.floor(p.z+N/2),c=Lay.C[i]&&Lay.C[i][j];
      if(o.material&&o.material.customProgramCacheKey&&o.material.customProgramCacheKey()==='whale')return 'whale';
      const lm=Lay.all.find(q=>q.o&&q.o.k==='lm'&&q.o.ref&&(()=>{const r=q.o.ref,S=r.S||2;return i>=r.gi-1&&i<r.gi-1+S&&j>=r.gj-1&&j<r.gj-1+S})());
      if(lm){const k=lm.o.ref.lm;return k==='zoo'&&T.fx.has('small')?'farm':k}
      if(!c)return Math.hypot(p.x,p.z)>N*.75?undefined:null;
      const F=Lay.fall;if(F&&F.c&&T.cv.has('fall')&&[F.c,F.n].some(q=>Math.abs(q.i-i)<=1&&Math.abs(q.j-j)<=1)&&(c.pond||p.y>.25))return 'fall';
      /* the mountain's cone stands over the cells at its foot: a point well above its cell's own ground (and above anything built there) is the mountain */
      if(T.ter==='山あい'&&p.y>c.e*.3+.75)return 'mountain';
      if(c.t==='sea'){if(c.o&&c.o.k==='boat'&&p.y>.24)return 'boats';return T.cv.has('calm')?'calm':'sea'}
      if(c.t==='sand')return 'sea';
      if(c.t==='river'||c.t==='bridge'&&p.y<.26)return 'river';
      if(c.pond)return T.cv.has('lake')?'lake':'pond';/* only 湖 makes a lake; 池 and the lotus make a garden pond */
      if(c.t==='field')return 'fields';
      if(c.fld||c.flw)return 'flowers';
      const ok=c.o&&c.o.k;
      if(ok==='b')return 'house';
      if(ok==='orc')return c.o.fc==='#e03131'?'apple':'orchard';
      if(ok==='bam')return 'bamboo';
      if(ok==='boat')return 'boats';
      if(T.ter==='山あい'&&c.t==='grass'&&(c.e>=3||p.y>1.2))return 'mountain';
      if(ok==='t'&&T.fx.has('forest'))return 'forest';
      if((c.t==='road'||c.t==='bridge')&&T.fx.has('traffic'))return 'traffic';
      if(T.season==='冬'&&T.fx.has('snow')&&(ok==='t'||c.t==='grass'))return 'snow';
      if(T.ter==='丘の上'&&c.t==='grass'&&c.e>=1)return 'hill';
      return null}
    /* the card: title, the characters it came from, the model line, what happens there */
    function cardEl(k){const T=TT,D=CARD[k];if(!D)return null;const src=(HL.get(k)||[]),d=document.createElement('div');d.className='cob cocard';d.setAttribute('role','dialog');
      const mon=T.mon?T.mon+'月の':'',ls=D.l.filter(x=>typeof x==='string'||tcond(T,x[0])).map(x=>(typeof x==='string'?x:x[1]).replace('{mon}',mon)).slice(0,4);
      const title=k==='flowers'||k==='orchard'||k==='season'||k==='size'||k==='house'&&src.length?(src[0]&&src[0].lab)||D.t:D.t;
      d.setAttribute('aria-label',title);
      /* plain divs and spans only (the app styles some bare elements); the inner box scrolls, so the tail outside the card is not clipped */
      d.innerHTML=`<div class="coin"><div class="coH">${src.map(s=>`<b>${esc(s.src)}</b>`).join('')}<span class="coN">${esc(title)}</span></div>`+
        (src.length&&src[0].lab!==title?`<div class="cot">${src.map(s=>`「${esc(s.src)}」→ ${esc(s.lab)}`).join('　')}</div>`:'')+
        (D.m?`<div class="com">${esc(D.m)}</div>`:'')+(ls.length?`<div class="coh">ここで起きること</div>${ls.map(x=>`<div class="coL">${esc(x)}</div>`).join('')}`:'')+'</div>';
      L.appendChild(d);return d}
    const closeCard=()=>{if(!card)return;card.el.remove();if(card.chip)card.chip.setAttribute('aria-pressed','false');card=null;if(ring){ring.remove();ring=null}svg.innerHTML=''};
    function openCard(k,pt,chip,sky){closeCard();const el=cardEl(k);if(!el)return;card={k,el,pt,chip,sky:!pt||sky,show:1};el.style.setProperty('--coh',cvs.clientHeight+'px');if(!reduce.matches)el.classList.add('pop');
      if(chip)chip.setAttribute('aria-pressed','true');if(pt&&!sky){ring=document.createElement('i');ring.className='cor cot2';L.appendChild(ring)}tplace()}
    /* a chip on the name card: its character's card at its thing (the view turns toward a thing out of view first, as in 4) */
    let ct=0;function pickChip(it){clearTimeout(ct);if(card&&card.chip===it.chip){closeCard();return}const p=!it.sky&&!it.mv&&it.pt&&it.pt();let wait=0;
      if(p&&!(proj(p)||{}).in){const O=camera.position.clone().sub(controls.target),d=Math.atan2(p.x,p.z)-Math.atan2(O.x,O.z);rotLeft=Math.atan2(Math.sin(d),Math.cos(d));wait=reduce.matches?0:700}
      closeCard();const f=()=>{if(live())openCard(it.k,it.sky?null:it.pt,it.chip,it.sky)};if(wait)ct=setTimeout(f,wait);else f()}
    /* each frame: the card at its thing (above it, or below near the top), the ring on the point; from a chip, a dashed leader line; a thing of the whole sky
       (or one out of view while opened from its chip) has the card under the name card */
    function tplace(){if(!card)return;const r0=L.getBoundingClientRect(),sr=fig.querySelector('.sign').getBoundingClientRect();let p=null,q0=null;
      if(card.pt){p=card.pt();q0=p&&proj(p)}const inV=q0&&q0.in;
      if(card.chip&&!inV){const cr=card.chip.getBoundingClientRect();card.scr={x:cr.left-r0.left+cr.width/2,y:sr.bottom-r0.top+10,sky:1}}
      else if(!card.pt){card.scr={x:sr.left-r0.left+Math.min(sr.width/2,60),y:sr.bottom-r0.top+10,sky:1}}else card.scr=null;
      if(card.scr)lay([card]);else pin(q0&&q0.in?q0:null);const q=card.vis&&!card.scr?card.at:null;
      if(ring){ring.style.visibility=q?'visible':'hidden';if(q)ring.style.translate=`${q.x.toFixed(1)}px ${q.y.toFixed(1)}px`}
      if(q&&card.chip){const cr=card.chip.getBoundingClientRect();svg.insertAdjacentHTML('afterbegin',`<line class="ld" x1="${(cr.left-r0.left+cr.width/2).toFixed(1)}" y1="${(cr.bottom-r0.top+2).toFixed(1)}" x2="${q.x.toFixed(1)}" y2="${q.y.toFixed(1)}"/>`)}}
    /* a card at its thing: above it, or below it when there is more room there, never over it (it may pass over the name card for the while it is open);
       its text box gets the height left on that side and scrolls if it needs more */
    function pin(q){const d=card.el,ib=d.firstChild;if(!q){d.style.visibility='hidden';card.vis=0;svg.innerHTML='';return}
      const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,up=q.y-G-6,dw=h-q.y-G-6;ib.style.maxHeight='';const bh0=d.offsetHeight,dn=bh0>up&&dw>up;
      ib.style.maxHeight=Math.max(60,Math.min(dn?dw:up,330))+'px';const bw=d.offsetWidth,bh=d.offsetHeight,x=Math.min(w-6-bw,Math.max(6,q.x-bw/2)),y=dn?q.y+G:q.y-G-bh;
      d.style.visibility='visible';card.vis=1;card.at=q;d.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`;const tx=Math.min(bw-18,Math.max(18,q.x-x));d.style.setProperty('--tx',tx.toFixed(1)+'px');d.classList.toggle('dn',dn);
      svg.innerHTML=`<circle cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="${w<600?3.5:4}"/>`}
    /* taps: a press that stays put (8 px) and is short (450 ms), with one finger; a drag closes the card */
    let pd=null,hov=0;const rel=e=>{const r=cvs.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]};
    cvs.addEventListener('pointerdown',e=>{if(!TT)return;if(pd&&pd.id!==e.pointerId){pd.multi=1;return}const [x,y]=rel(e);pd={id:e.pointerId,x,y,t:e.timeStamp,mv:0}},true);
    cvs.addEventListener('pointermove',e=>{if(!TT)return;const [x,y]=rel(e);if(pd&&pd.id===e.pointerId){if(Math.hypot(x-pd.x,y-pd.y)>8){pd.mv=1;closeCard()}return}
      if(e.pointerType==='mouse'&&!e.buttons){const n=performance.now();if(n-hov<90)return;hov=n;cvs.style.cursor=kindAt(x,y)?'pointer':''}});
    const up=e=>{if(!pd||pd.id!==e.pointerId)return;const d=pd;pd=null;if(e.type!=='pointerup'||d.mv||d.multi||e.timeStamp-d.t>600||!TT)return;
      const [x,y]=rel(e);if(Math.hypot(x-d.x,y-d.y)>8)return;const f=kindAt(x,y);if(!f){closeCard();return}if(card&&!card.chip&&card.k===f.k&&card.pt&&f.pt){const a=card.pt().clone(),b=f.pt();if(a.distanceTo(b)<.6){closeCard();return}}openCard(f.k,f.pt,null,!f.pt)};
    cvs.addEventListener('pointerup',up);cvs.addEventListener('pointercancel',up);cvs.addEventListener('pointerleave',()=>{if(!pd)cvs.style.cursor=''});
    addEventListener('keydown',e=>{if(e.key==='Escape')closeCard()});
    function tstop(){clearTimeout(ct);closeCard();row.innerHTML='';TT=null;HL=null;cvs.style.cursor=''}
    function tgo(T,hits,lab){tstop();TT=T;HL=new Map();const its=list(T,hits,lab);
      its.forEach((it,i)=>{let k=null;try{k=kindOf(T,hits[i])}catch(err){}it.k=k&&CARD[k]?k:null;if(!it.k)return;if(!HL.has(it.k))HL.set(it.k,[]);HL.get(it.k).push({src:it.src,lab:it.lab})});
      its.forEach((it,i)=>{if(!it.k)return;const c=document.createElement('button');c.type='button';c.textContent=it.src;c.setAttribute('aria-label',`${it.src} → ${it.lab}`);c.setAttribute('aria-pressed','false');
        if(!reduce.matches){c.className='pop';c.style.animationDelay=(.3+i*.12)+'s'}c.addEventListener('click',()=>pickChip(it));it.chip=c;row.appendChild(c)})}
'''
P['v1.js']=r'''    /* 1 吹き出しが順番に (picture-book annotations, museum diorama labels): a little after 「できました」, one bubble a character pops in beside its thing, one after
       another; they stay a few seconds and fade together. Any touch, wheel or key fades them at once; afterwards nothing is left on the stage */
    let run=false;
    const wipe=()=>{L.querySelectorAll('.cob').forEach(e=>e.remove());svg.innerHTML='';items=[];L.classList.remove('out')};
    const end=quick=>{if(!run)return;run=false;clear();L.classList.add('out');const t=setTimeout(wipe,reduce.matches?0:quick?260:650);tm.push(t)};
    function stop(){clear();run=false;wipe()}
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;const rm=reduce.matches,n=hits.length,gap=rm?0:Math.min(850,3400/n);
      later(()=>{items=list(T,hits,lab);run=true;items.forEach((it,i)=>later(()=>{it.el=bubble(it);it.show=1;if(!rm)it.el.classList.add('pop')},gap*i));later(()=>end(false),gap*(n-1)+(rm?6500:4600))},2400)}
    const quit=()=>end(true);fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    return {go,stop,place:()=>{if(items.length)lay(items)},list}})();
'''
P['v2.js']=r'''    /* 2 小さなピン (map pins, a sightseeing map's numbered pins): a small round pin with the character stays on each thing; pointing at it (hover) or tapping it opens
       its bubble above the pin. While the town is being turned or zoomed the pins fade out, and they come back a moment after it is left still */
    L.removeAttribute('aria-hidden');let pins=[],open=null,idle=0;
    const wipe=()=>{L.querySelectorAll('.cob,.cop').forEach(e=>e.remove());svg.innerHTML='';items=[];pins=[];open=null};
    function stop(){clear();clearTimeout(idle);L.classList.remove('hid');wipe()}
    const show=it=>{if(open&&open!==it){open.el.remove();open.el=null;open.pin.setAttribute('aria-expanded','false')}open=it;if(!it.el){it.el=bubble(it);it.el.classList.add('pop')}it.pin.setAttribute('aria-expanded','true')},
      hide=it=>{if(!it||open!==it)return;if(it.el)it.el.remove();it.el=null;it.pin.setAttribute('aria-expanded','false');open=null};
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;
      later(()=>{items=list(T,hits,lab);items.forEach((it,i)=>{const p=document.createElement('button');p.type='button';p.className='cop'+(reduce.matches?'':' pop');p.style.animationDelay=(i*.12)+'s';
          p.innerHTML=`<b>${esc(it.src)}</b>`;p.setAttribute('aria-label',`${it.src} → ${it.lab}`);p.setAttribute('aria-expanded','false');it.pin=p;it.show=1;
          p.addEventListener('click',()=>open===it?hide(it):show(it));p.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')show(it)});p.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hide(it)});
          p.addEventListener('blur',()=>hide(it));L.appendChild(p);pins.push(it)})},2400)}
    /* the pins: centred on their points, the dot of the pin's tip on the thing; one out of view or nudged far off its point is not shown */
    function place(){if(!pins.length)return;const w=cvs.clientWidth,ph=w<600,P=ph?28:32,out=[];
      pins.forEach(it=>{const p=it.pt?it.pt():null;let q=it.sky?{x:w*(pins.filter(o=>o.sky).indexOf(it)+1)/(pins.filter(o=>o.sky).length+1),y:ph?60:56,in:1,sky:1}:p&&proj(p,16);
        if(!q||!q.in){it.pin.style.visibility='hidden';if(open===it&&it.el)it.el.style.visibility='hidden';return}
        let x=q.x-P/2,y=q.sky?q.y:q.y-P-6;for(let k=0;k<8;k++){const o=out.find(b=>Math.abs(b[0]-x)<P&&Math.abs(b[1]-y)<P);if(!o)break;x=o[0]+(x>=o[0]?P+2:-P-2)}
        out.push([x,y]);it.scr=q.sky?{x:x+P/2,y:y+P+4,sky:1}:{x:x+P/2,y:y+2,bh:P};it.pin.style.visibility='visible';it.pin.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`;it.pin.classList.toggle('sk',!!q.sky)});
      lay(open&&open.el&&open.pin.style.visibility==='visible'?[open]:[]);svg.innerHTML=''}
    /* turning or zooming: the pins step aside, and come back 1.2 s after the last move */
    const away=()=>{if(!pins.length)return;L.classList.add('hid');hide(open);clearTimeout(idle)},back=()=>{clearTimeout(idle);idle=setTimeout(()=>L.classList.remove('hid'),1200)};
    controls.addEventListener('start',away);controls.addEventListener('end',back);fig.addEventListener('wheel',()=>{away();back()},{passive:true});
    cvs.addEventListener('pointerdown',()=>hide(open));
    return {go,stop,place,list}})();
'''
# the guided tour's camera (3 and 8): the views of the stops and the glide between two of them
P['tour.js']=r'''    let tour=null;const S0=new THREE.Spherical(),S1=new THREE.Spherical(),O=new THREE.Vector3();
    const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
    /* the view for one stop: the island's whole view for a thing of the sky; otherwise nearer, looking at the thing, turned a little toward its side */
    const pose=(it,P0,k)=>{const p=!it.sky&&!it.mv&&it.pt&&it.pt();if(!p)return P0;const az=Math.atan2(p.x,p.z),th=P0.th+(Math.hypot(p.x,p.z)>1?THREE.MathUtils.clamp(wrap(az-P0.th),-.7,.7)*.6:0),ph=Math.min(P0.ph+.04,controls.maxPolarAngle-.05),
        /* the app keeps the eye on a low point when near, so a tall thing is framed by looking beyond it: k of the way to where its top would be in the middle
           (3: a little below the middle, for its bubble; 8: lower, leaving room above it for its card) */
        s=Math.max(0,p.y-.35)*Math.tan(ph)*k,m=N/2*.85,cl=x=>THREE.MathUtils.clamp(x,-m,m);
      return {x:cl(p.x-Math.sin(th)*s),z:cl(p.z-Math.cos(th)*s),r:Math.max(controls.minDistance*1.2,P0.r*.6),ph,th}};
    /* the view now (the app's own turn and zoom glides stopped), the tour's start and end */
    const here=()=>{zoomTo=null;rotLeft=0;O.copy(camera.position).sub(controls.target);S0.setFromVector3(O);return {x:controls.target.x,z:controls.target.z,r:S0.radius,ph:S0.phi,th:S0.theta}};
    /* the view a share u (eased) of the way from a to b; set each frame right after the controls (the app keeps the height it looks at, as for any zoom;
       ey: that height for the view's distance and slant, set at once) */
    const glide=(a,b,u,ey)=>{const c={x:a.x+(b.x-a.x)*u,z:a.z+(b.z-a.z)*u,r:a.r+(b.r-a.r)*u,ph:a.ph+(b.ph-a.ph)*u,th:a.th+wrap(b.th-a.th)*u};
      controls.target.x=c.x;controls.target.z=c.z;if(ey)controls.target.y=ey(c.r,c.ph);S1.set(c.r,c.ph,c.th);camera.position.copy(controls.target).add(O.setFromSpherical(S1));camera.lookAt(controls.target)};
'''
P['v3.js']=r'''    /* 3 カメラで案内 (a museum audio guide, a guided tour for families): a little after 「できました」 the view glides to each character's thing in turn and shows its
       one bubble there, then glides back to the whole island. A thing of the sky (or a bird, the sun, the moon) is shown from the whole view. Any touch, wheel or key
       ends the tour where it is (the view stays, the bubble fades). With reduced motion the view does not move: the bubbles are shown one at a time in place */
''' + P['tour.js'] + r'''    const wipe=()=>{L.querySelectorAll('.cob').forEach(e=>e.remove());svg.innerHTML='';items=[];L.classList.remove('out')};
    function stop(){clear();tour=null;wipe()}
    const show=it=>{L.querySelectorAll('.cob').forEach(e=>e.remove());items.forEach(o=>{o.show=0;o.el=null});it.el=bubble(it);it.show=1;if(!reduce.matches)it.el.classList.add('pop')};
    const fadeAll=(quick)=>{L.classList.add('out');tm.push(setTimeout(wipe,reduce.matches?0:quick?260:650))};
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;
      later(()=>{items=list(T,hits,lab).filter(it=>!it.mv||it.sky||(it.pt()&&(proj(it.pt())||{}).in));if(!items.length)return;
        if(reduce.matches){items.forEach((it,i)=>later(()=>show(it),i*2600));later(()=>fadeAll(),items.length*2600);return}
        const P0=here(),st=[];let t=0;items.forEach(it=>{const P=pose(it,P0,.5),far=P!==P0;st.push({it,P,t0:t,g:far?1300:500});t+=(far?1300:500)+2100});st.push({P:P0,t0:t,g:1400});
        tour={st,P0,t0:performance.now(),k:-1}},2400)}
    /* each frame, after the controls: the view set along the tour */
    function tick(){if(!tour)return;const e=performance.now()-tour.t0,st=tour.st;let k=st.length-1;while(k>0&&e<st[k].t0)k--;const s=st[k],u=ease(Math.min(1,(e-s.t0)/s.g));
      if(k!==tour.k){tour.k=k;if(s.it)tour.pend=s.it;else{L.querySelectorAll('.cob').forEach(e=>e.classList.add('gone'));tm.push(setTimeout(wipe,400))}}
      if(tour.pend&&u>=1){show(tour.pend);tour.pend=null}
      glide(k?st[k-1].P:tour.P0,s.P,u);
      if(!s.it&&u>=1)tour=null}
    const quit=()=>{if(!tour&&!items.length)return;tour=null;clear();fadeAll(true)};
    fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    return {go,stop,place:()=>{if(items.length)lay(items)},tick,list}})();
'''
P['v4.js']=r'''    /* 4 名前の札からたどる (a picture encyclopedia's index and leader lines): the characters come onto the town's name card as small chips; tapping one draws a leader
       line from it to its thing, a ring glows there twice and the bubble pops up beside it. A thing out of view turns the view toward it first. Any touch on the
       town (or 5 s) puts it away; the chips stay on the card as part of the name */
    L.removeAttribute('aria-hidden');const row=document.createElement('span');row.className='coc';fig.querySelector('.sign').appendChild(row);let cur=null,ring=null;
    const close=()=>{if(!cur)return;if(cur.el)cur.el.remove();cur.el=null;cur.show=0;cur.chip.setAttribute('aria-pressed','false');cur=null;if(ring){ring.remove();ring=null}svg.innerHTML=''};
    function stop(){clear();close();row.innerHTML='';items=[]}
    function pick(it){const again=cur===it;close();clear();if(again)return;cur=it;it.chip.setAttribute('aria-pressed','true');
      /* out of view: the view turns (eased, at once with reduced motion) until it faces the thing, then the bubble comes */
      let wait=0;const p=!it.sky&&!it.mv&&it.pt&&it.pt();if(p&&!(proj(p)||{}).in){const O=camera.position.clone().sub(controls.target),d=Math.atan2(p.x,p.z)-Math.atan2(O.x,O.z);rotLeft=Math.atan2(Math.sin(d),Math.cos(d));wait=reduce.matches?0:700}
      later(()=>{if(cur!==it)return;it.el=bubble(it);it.show=1;if(!reduce.matches)it.el.classList.add('pop');if(!it.sky){ring=document.createElement('i');ring.className='cor';L.appendChild(ring)}},wait);later(close,wait+5000)}
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;items=list(T,hits,lab);
      items.forEach((it,i)=>{const c=document.createElement('button');c.type='button';c.textContent=it.src;c.setAttribute('aria-label',`${it.src} → ${it.lab}`);c.setAttribute('aria-pressed','false');
        if(!reduce.matches){c.className='pop';c.style.animationDelay=(.3+i*.12)+'s'}c.addEventListener('click',()=>pick(it));it.chip=c;row.appendChild(c)})}
    /* each frame: the bubble at its thing, the ring on the point, and the leader line from the chip (under the card's edge) to the point or the bubble */
    /* each frame: the bubble at its thing, the ring on the point, and the leader line from the chip to the point. A thing of the whole sky, or one out of view
       (the rainbow round the eye), has its bubble right under the card instead, tail up to its chip */
    function place(){if(!cur||!cur.el)return;const r0=L.getBoundingClientRect(),cr=cur.chip.getBoundingClientRect(),sr=fig.querySelector('.sign').getBoundingClientRect(),cx=cr.left-r0.left+cr.width/2,cy=cr.bottom-r0.top+2;
      const p=!cur.sky&&cur.pt&&cur.pt(),q0=p&&proj(p);cur.scr=q0&&q0.in?null:{x:cx,y:sr.bottom-r0.top+10,sky:1};lay([cur]);
      const q=cur.vis&&!cur.scr?cur.at:null;if(ring){ring.style.visibility=q?'visible':'hidden';if(q)ring.style.translate=`${q.x.toFixed(1)}px ${q.y.toFixed(1)}px`}
      if(q)svg.insertAdjacentHTML('afterbegin',`<line class="ld" x1="${cx.toFixed(1)}" y1="${cy.toFixed(1)}" x2="${q.x.toFixed(1)}" y2="${q.y.toFixed(1)}"/>`)}
    cvs.addEventListener('pointerdown',close);fig.addEventListener('wheel',close,{passive:true});
    return {go,stop,place,list}})();
'''
P['v5.js']=r'''    function go(T,hits,lab,alive){live=alive;tgo(T,hits,lab)}
    return {go,stop:tstop,place:tplace,list}})();
'''
P['v6.js']=r'''    /* 6 = 1 + 5: the bubbles of 1 pop in one after another once, a little after 「できました」, and fade; the chips are on the name card from the start, and taps
       open the cards (the first touch also fades the bubbles, as in 1) */
    let run=false,seq=[];
    const wipe=()=>{seq.forEach(it=>it.el&&it.el.remove());seq=[];if(!card)svg.innerHTML=''};
    const end=quick=>{if(!run)return;run=false;clear();seq.forEach(it=>it.el&&it.el.classList.add('gone'));const t=setTimeout(wipe,reduce.matches?0:quick?360:650);tm.push(t)};
    function stop(){clear();run=false;wipe();tstop()}
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;tgo(T,hits,lab);const rm=reduce.matches,n=hits.length,gap=rm?0:Math.min(850,3400/n);
      later(()=>{seq=list(T,hits,lab);run=true;seq.forEach((it,i)=>later(()=>{it.el=bubble(it);it.show=1;if(!rm)it.el.classList.add('pop')},gap*i));later(()=>end(false),gap*(n-1)+(rm?6500:4600))},2400)}
    const quit=()=>end(true);fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    /* the bubbles fade one by one (.gone); a card opened meanwhile stays. The card is placed last, so its dot and line are the ones drawn */
    function place(){if(seq.length)lay(seq);tplace()}
    return {go,stop,place,list}})();
'''


P['cards7.js']=r'''    /* ---- [callout] 名所紹介 7: the same cards as 5/6, with texts written as a game's place introductions (a town guide in an RPG, a picture-book encyclopedia):
       what kind of place this is and why it is nice to have, not how the app makes it. Each line is still true of the app. Same keys and conditions as cards.js ---- */
    const CARD={
      light:{t:'白い灯台',m:'モデル：野島埼灯台など、明治の石づくりの灯台',l:[['lit','今夜も灯台はおしごと中。光の帯が、海の上をぐるりとなでていく'],['!lit','岬に立つ、白い石づくりの灯台。夕方になると、光の帯が回りはじめる'],['冬','雪の日も、ランタンの屋根だけはほんのりあたたかい']]},
      clock:{t:'時計台',l:['青い屋根に金色の時計。町のみんなの待ち合わせ場所',['!tw','針がさしているのは、この町が生まれた時刻'],['tw','長い針がさしているのは、この町が生まれた「分」'],['lit','夜は文字盤がやさしく光って、帰り道を見守る']]},
      mill:{t:'風車',m:'モデル：スペイン・ラ・マンチャ地方の白い風車',l:['丘の上で、白い風車がのんびり回る','帽子をくるりと風上に向けて、町の風を受けとめる']},
      wheel:{t:'観覧車',l:['町じゅうから見える、大きな観覧車','ゆっくり一周するあいだに、町をまるごと見わたせる',['lit','夜はゴンドラがぜんぶ灯って、光の輪になる']]},
      torii:{t:'丘の鳥居',l:['野原にぽつんと立つ、赤い鳥居','くぐった先は、きっと町の神さまのいるところ',['sea','海のきわに立つ日は、海の向こうを静かに見つめている']]},
      hall:{t:'市役所',m:'モデル：地方都市によくある、本庁舎と議会棟が並ぶ市役所',l:['町のことは、ここでみんなで決める','前庭では、噴水がぽこぽこ元気にお出むかえ',['night','夜は旗をおろして、ひと休み']]},
      hospital:{t:'病院',l:['町のみんなの元気を守る病院','救急車は、いつでも出られるようにスタンバイ。屋上にはヘリポートも']},
      school:{t:'学校',l:['町の子どもたちが通う学校','校庭にはサッカーゴールと鉄棒。今日はなにして遊ぼう？']},
      park:{t:'公園',l:['ブランコ、すべり台、砂場。子どもたちのお気に入り','ブランコが、だれかを待ってゆらゆらゆれている']},
      stage:{t:'野外ステージ',l:['今日もライブで大もりあがり！','大画面の色がくるくる変わって、観客はぴょんぴょん',['night','夜のライブは、スポットライトがいちばん映える']]},
      stadium:{t:'スタジアム',l:['町じまんのスタジアム。今日はどのチームが勝つかな','赤いトラックに、まっさおな芝のピッチ',['lit','照明がともると、試合はいよいよ本番']]},
      tower:{t:'展望タワー',l:['赤と白の鉄塔は、町のシンボル','てっぺんの展望デッキからは、町も海も見わたせる',['春','春は足もとの広場で、桜が満開'],['lit','夜はてっぺんで、赤いライトがまたたく']]},
      fountain:{t:'噴水広場',l:['水しぶきがきらきら光る、町の広場','ひと休みするのにぴったりの場所']},
      library:{t:'図書館',l:['町の本が、ぜんぶここにある','前庭の本の像が目じるし。天窓からやわらかな光がさしこむ']},
      newtown:{t:'新しいビルの工事',l:['町はまだまだ大きくなる途中','クレーンが今日も、ひとつずつ資材を運んでいく']},
      heart:{t:'ハートの広場',m:'お手本：日本の公園の毛氈花壇と、イギリスのカーペット花壇',l:['上から見ると、広場がまるごとハートの形',['!冬','季節の花でつくった、ハートのなかのハート'],['冬','冬は葉ボタンで、ハートをえがく'],'ベンチでひと休みする人も']},
      castle:{t:'お城',m:'モデル：ノイシュヴァンシュタイン城の流れをくむ、おとぎ話のお城',l:['白いかべにピンクの屋根。おとぎ話から出てきたようなお城','門の前では、見物の人がうっとり見上げている']},
      zoo:{t:'動物園',l:['ゾウにキリン、ライオンにペンギン。動物たちに会える町','ペンギンの親子は、今日もなかよし']},
      farm:{t:'ふれあい牧場',l:['馬もヒツジもゾウもアヒルも、のんびり暮らす牧場','動物たちに会いに行こう']},
      temple:{t:'お寺と五重塔',l:['五重塔のある、古いお寺','鐘つき堂と石灯籠。ここだけ時間がゆっくり流れる',['lit','夜は五重塔がライトアップされる']]},
      station:{t:'駅',m:'モデル：日本の地方の小さな駅。駅名標はJRがお手本',l:['町の玄関口。電車に乗って、どこへ行こう？','ホームには時計とベンチ、自動販売機']},
      arcade:{t:'商店街',m:'お手本：魚屋は月島やアメ横、八百屋は戸越銀座',l:['魚屋さん、八百屋さん……お店がずらり','透明な屋根の下で、のんびりお買いもの',['lit','夜はお店のあかりが、通りをあたたかく照らす']]},
      onsen:{t:'温泉街',l:['湯けむりがゆらゆら。温泉のある町','歩きつかれたら、道ばたの足湯でひと休み']},
      lookout:{t:'見晴らし公園',m:'モデル：金沢・卯辰山公園の見晴らし台',l:['丘のいちばん上にある、とっておきの場所','ここから見る町は、またちがって見える']},
      sea:{t:'海',l:['{mon}海。砂浜に、波が寄せては返す',['whale','沖のほうに、なにか大きなものがいるみたい……？'],['calm','今日はおだやかな凪の海']]},
      calm:{t:'凪の海',l:['鏡のように、しずかな海','こんな日は、海もひと休み']},
      whale:{t:'鯨',l:['沖で、ザトウクジラが大ジャンプ！','運がよければ、また見られるかも']},
      river:{t:'川',l:['澄んだ水が、町をゆったり横切っていく','橋をわたれば、川の向こうへ']},
      mountain:{t:'山',m:'モデル：富士山',l:['町を見守る、大きな山',['冬','冬は山のてっぺんが、雪でまっしろ'],['春','春の山には、まだ雪のすじが残る'],['秋','秋は山頂に、その年はじめての雪'],['夏','夏の山は、ふもとの森が青々']]},
      hill:{t:'丘',l:['段々の丘に広がる町','坂をのぼると、景色がひらける']},
      fall:{t:'滝',l:['丘の上から流れ落ちる、しぶきの白い滝',['冬','冬は滝まで凍りつく、きびしい寒さ']]},
      lake:{t:'湖',l:['ボートがゆれる、しずかな湖','湖のほとりのベンチで、のんびりしよう']},
      pond:{t:'池',l:['コイが泳ぐ、日本庭園の池','飛び石をわたって、雪見灯籠のそばへ']},
      flowers:{t:'花畑',l:['いちめんに広がる花畑','花の季節に、ようこそ']},
      fields:{t:'田んぼ',l:[['春','水を張った田んぼに、若い苗がそよぐ'],['夏','青々とした稲が、風にゆれる'],['秋','秋の田んぼは、黄金色の稲穂でいっぱい'],['冬','雪にねむる、まっしろな田んぼ']]},
      forest:{t:'森',l:['緑につつまれた、森の中の町','木かげで、ひと休み']},
      bamboo:{t:'竹林',l:['すらりとのびた竹が、どこまでも続く','見上げると、葉っぱのすきまから空がのぞく']},
      orchard:{t:'果樹園',l:['季節ごとに、木が姿を変える果樹園','実りの季節が待ちどおしい']},
      apple:{t:'りんご園',m:'モデル：青森・長野の観光りんご園',l:[['春','りんごの白い花が満開。お花見日和'],['夏','小さな実が、すくすく育つ季節'],['秋','赤いりんごに黄色いりんご。りんご狩りの季節！'],['冬','りんごの木も、春までひと休み']]},
      boats:{t:'帆船',l:['沖をゆく帆船たち','どこの港を目指しているのかな']},
      birds:{t:'鳥',l:['空をすーっとわたっていく鳥たち',['sea','海辺のこの町では、カモメが空をわたる'],['night','夜は鳥たちもおやすみ中']]},
      snow:{t:'雪',l:[['冬','しんしんと雪がふる、冬の町'],'雪の日は、町がしずかになる']},
      rainbow:{t:'虹',l:['空に、大きな虹がかかった！','いいことがありそうな日']},
      stars:{t:'満天の星',l:['月のない夜は、天の川まで見える','町じゅうが、星空の下']},
      estar:{t:'一番星',l:['夕焼けの西の空に、一番星','みつけたら、ちょっとうれしい']},
      moon:{t:'月',l:['月明かりが、町をやさしく照らす']},
      crescent:{t:'三日月',l:['細い三日月が、空にかかる夜','三日月のあかりが、町をほんのり照らす']},
      nomoon:{t:'新月の星空',l:['新月の夜。今夜の空は、星たちが主役']},
      dipper:{t:'北斗七星',l:['北の空に、7つ星のひしゃく','ひしゃくの先をたどれば、北極星']},
      comet:{t:'ほうき星',m:'モデル：ヘール・ボップ彗星（1997年）',l:['空に、ほうき星があらわれた！','青い尾とクリーム色の尾を、ふわりとなびかせて']},
      sun:{t:'太陽',l:[['dusk','町が夕焼け色にそまる時間'],['!dusk','今日も、おひさまが町を照らす']]},
      clear:{t:'雲ひとつない青空',l:['どこまでも青い、雲ひとつない空','おでかけ日和！']},
      clouds:{t:'雲',l:['まあるい雲が、島のまわりをのんびり流れる']},
      fireworks:{t:'花火',l:['夜空に、大輪の花火！','今夜はお祭り',['water','屋形船からも、みんなが見上げている']]},
      lights:{t:'町のあかり',l:[['lit','家々の窓にあかりがともる。おかえりなさい'],['!lit','夕方になると、窓に街灯にあかりがともる']]},
      traffic:{t:'車がたくさん走る道',l:['車が行きかう、にぎやかな町','信号を守って、今日も安全運転']},
      banners:{t:'染め物の旗',l:['通りにずらりと並ぶ、のぼり旗','風にゆれて、町をにぎやかにいろどる']},
      house:{t:'家',l:['ひとつひとつ、屋根の色がちがう家','どの家にも、だれかの暮らしがある']},
      season:{t:'季節',l:['あなたの名前から、この町の季節が決まった','花も田んぼも木の色も、この季節のすがた']},
      size:{t:'町の大きさ',l:['あなたの名前から、この町の大きさが決まった']}};
'''
# 7: the card body as a game's place introduction: the lines as short sentences (no heading, no bullets), the model note last and small
_COP=".cocard .coP{margin-top:6px;font-size:14.5px;line-height:1.65;color:#3a3128}"
_COM7=".cocard .com7{font-size:11.5px;color:#8a7866;margin-top:7px;padding-top:5px;border-top:1px dashed #ead9c6}\n"
P['tap7.css']=_COP+".cocard .coP+.coP{margin-top:2px}\n"+_COM7
_R6="(D.m?`<div class=\"com\">${esc(D.m)}</div>`:'')+(ls.length?`<div class=\"coh\">ここで起きること</div>${ls.map(x=>`<div class=\"coL\">${esc(x)}</div>`).join('')}`:'')+'</div>';"
_R7="ls.map(x=>`<div class=\"coP\">${esc(x)}</div>`).join('')+(D.m?`<div class=\"com7\">${esc(D.m)}</div>`:'')+'</div>';"
assert P['tap.js'].count(_R6)==1
P['tap7.js']=P['tap.js'].replace(_R6,_R7)


P['cards8.js']=r'''    /* ---- [callout] 名所紹介 8: the texts of 7, rewritten as flowing prose (a picture-book encyclopedia entry, a museum curator's word on an exhibit):
       each line is a whole sentence ending in 。, and the lines that hold for the town are read as one paragraph. Same keys and conditions as cards.js; each line still true of the app ---- */
    const CARD={
      light:{t:'灯台',m:'モデル：野島埼灯台など、明治の石づくりの灯台',l:['岬のはしに立つ、白い石づくりの灯台。',['lit','日が暮れると灯りがともり、2本の光の帯で、船の行く海をぐるりと照らしつづけています。'],['!lit','夕方になると灯りがともり、2本の光の帯が海の上を回りはじめます。'],['冬','雪の日でも、灯りのぬくもりで、ランタンの屋根にだけは雪が積もりません。']]},
      clock:{t:'時計台',l:['青い屋根に金のふちの時計をのせた、町の時計台です。',['!tw','じつはこの針、あなたの町が生まれたときの時刻をさしたまま、ずっと町を見守っているのです。'],['tw','じつはこの長い針、あなたの町が生まれたときの「分」をさしているのです。'],['lit','夜には文字盤と窓にあかりがともって、帰り道の目じるしになります。']]},
      mill:{t:'風車',m:'モデル：スペイン・ラ・マンチャ地方の白い風車',l:['白い塔の風車が、羽根をゆっくりと回しています。','帽子ごとくるりと風上を向いて、町に吹く風をいっぱいに受けとめているのです。']},
      wheel:{t:'観覧車',l:['町のどこからでも見える、大きな観覧車です。','ゴンドラはいつも水平のまま、ゆっくりと空をひとめぐりします。',['lit','夜にはゴンドラがひとつ残らず灯って、空に光の輪がうかびます。']]},
      torii:{t:'丘の鳥居',l:['参道もお社もなく、赤い鳥居だけが野にすっと立っています。','いつからそこにあるのか、町の人もよく知らないのだとか。',['sea','海のきわに立つ鳥居は、海の向こうを静かに見つめています。']]},
      hall:{t:'市役所',m:'モデル：地方都市によくある、本庁舎と議会棟が並ぶ市役所',l:['町のだいじなことを決める、町の市役所です。','前庭では噴水がぽこぽこと吹き上がって、訪れる人をむかえています。',['!night','議会棟の屋上では、町の旗が風にはためいています。'],['night','夜は旗をおろして、ブロンズの「市役所」の文字だけがふんわり光ります。']]},
      hospital:{t:'病院',l:['町のみんなの元気を守っている病院です。','救急車はいつでも出られるように待っていて、屋上にはヘリポートもあります。',['lit','夜も、救急車の赤いランプが静かに点滅しています。']]},
      school:{t:'学校',l:['町の子どもたちが毎日かよう学校です。','校庭にはゴールと鉄棒があって、休み時間はきっと大にぎわい。',['!tw','階段の塔の時計は、町が生まれた時刻をさしています。']]},
      park:{t:'公園',l:['ブランコに黄色いすべり台、砂場もある、子どもたちのお気に入りの公園です。','だれもいないときでも、ブランコはゆらゆらとゆれています。']},
      stage:{t:'野外ステージ',l:['今日もライブで大もりあがりの野外ステージです。','大画面の色がくるくる変わり、スポットライトがゆれるたびに、観客がぴょんぴょん跳ねています。',['night','夜のライブでは、スポットライトがいっそう明るくかがやきます。']]},
      stadium:{t:'スタジアム',l:['赤いトラックに芝のピッチ、町じまんのスタジアムです。','スコアボードのボールのマークが、次の試合を待っています。',['lit','照明塔に灯りがともったら、いよいよナイターのはじまりです。']]},
      tower:{t:'展望タワー',l:['赤と白の鉄塔は、町のシンボル。','てっぺんの丸い展望デッキからは、町も海も山も、ぜんぶ見わたせます。',['春','春には足もとの広場で、桜が満開になります。'],['lit','夜はてっぺんの赤いライトが、空の上でまたたいています。']]},
      fountain:{t:'噴水広場',l:['2段の噴水から水が吹き上がっては、きらきらと流れ落ちる広場です。','水面にひろがる波紋をながめていると、時間を忘れてしまいそう。']},
      library:{t:'図書館',l:['平らな屋根に青い天窓が3つ並んだ、町の図書館です。','前庭の「開いた本」の像が、本好きの人たちの目じるしになっています。']},
      newtown:{t:'新しいビルの工事',l:['この町は、まだまだ大きくなっているところ。','タワークレーンが資材をつり上げては最上階へそっと下ろし、休まず工事をつづけています。']},
      heart:{t:'ハートの広場',m:'お手本：日本の公園の毛氈花壇と、イギリスのカーペット花壇',l:['上から見ると、広場がまるごと大きなハートの形をしています。',['!冬','まん中の花壇も季節の花でハートがえがかれていて、ハートの中にハートが入れ子になっているのです。'],['冬','冬の花壇には、葉ボタンでハートがえがかれています。'],'ベンチでひと休みする人のすがたも見えます。']},
      castle:{t:'お城',m:'モデル：ノイシュヴァンシュタイン城の流れをくむ、おとぎ話のお城',l:['白いかべにピンクのとんがり屋根、まるでおとぎ話から出てきたようなお城です。','塔のてっぺんの旗が風にはためき、門の前では見物の人が見上げています。']},
      zoo:{t:'動物園',l:['ゾウにキリン、ライオンにペンギンまでいる動物園です。','ゾウは耳をぱたぱた、ライオンは岩の上でごろり、ペンギンの親子は今日もなかよしです。']},
      farm:{t:'ふれあい牧場',l:['馬やヒツジが頭を下げて、のんびり草を食べている牧場です。','池ではアヒルがくるくる泳ぎ、ゾウも耳をぱたぱたさせています。']},
      temple:{t:'お寺と五重塔',l:['上へいくほど小さくなる5つの屋根が美しい、五重塔のあるお寺です。','鐘つき堂と石灯籠もあって、ここだけ時間がゆっくり流れているよう。',['lit','夜には、五重塔がライトに照らしだされます。']]},
      station:{t:'駅',m:'モデル：日本の地方の小さな駅。駅名標はJRがお手本',l:['3両の電車がやってきては、また走りだしていく、町の玄関口です。','ホームには時計とベンチ、それに自動販売機もあります。',['xing','踏切が鳴ると遮断機が下りて、車はちゃんと止まって待っています。']]},
      arcade:{t:'商店街',m:'お手本：魚屋は月島やアメ横、八百屋は戸越銀座',l:['入口の赤い大きな幕が目じるしの商店街です。','透明な屋根の下には、魚屋さんや八百屋さんが左右にずらりと並んでいます。',['lit','夜はお店のあかりが、通りをあたたかく照らします。']]},
      onsen:{t:'温泉街',l:['露天風呂から湯けむりがゆらゆらと立ちのぼる、温泉のある町です。','のれんには温泉マーク、道ばたには足湯もあって、歩きつかれたらひと休みできます。']},
      lookout:{t:'見晴らし公園',m:'モデル：金沢・卯辰山公園の見晴らし台',l:['丘のいちばん上にある、とっておきの場所です。','木のデッキの望遠鏡をのぞけば、町がいつもとちがって見えるかもしれません。']},
      sea:{t:'海',l:['{mon}海は、砂浜に波が寄せては返しています。','沖のほうから、うねりがまっすぐに岸へやってきます。',['whale','運がよければ、沖で鯨がジャンプするすがたが見られるかも。'],['calm','今日の海は凪で、とてもおだやかです。']]},
      calm:{t:'凪の海',l:['波ひとつ立たない、ガラスのように静かな海です。','こんな日は、海もひと休みしているのかもしれません。']},
      whale:{t:'鯨',l:['沖でザトウクジラが、海から高くジャンプしました！','どぼんと白い泡の輪を残して、潮をふいて深く潜っていきます。']},
      river:{t:'川',l:['澄んだ青緑の水が、町をゆったりと横切って流れています。','石積みの岸にそって歩けば、橋のかかったところで向こう岸へわたれます。']},
      mountain:{t:'山',m:'モデル：富士山',l:['町のうしろにそびえて、いつも町を見守っている山です。','てっぺんには火口があり、ふもとの森からカラマツ、火山の砂利へと、上るほど景色が変わります。',['冬','冬には山の上半分が、すっぽりと雪におおわれます。'],['春','春の山には、谷すじにまだ雪が残っています。'],['秋','秋には、火口のふちにその年はじめての雪がおります。']]},
      hill:{t:'丘',l:['段々になった丘に、町が広がっています。','坂をのぼって段の上に出ると、ぱっと景色がひらけます。']},
      fall:{t:'滝',l:['丘の上の池からあふれた水が、ガラスのように流れ落ちる滝です。','落ちるほど白いすじになって、滝つぼへと注いでいます。',['冬','冬のきびしい寒さで、滝はすっかり凍りついています。']]},
      lake:{t:'湖',l:['桟橋につながれたボートが、小さくゆれている湖です。','岸をめぐる小道には、湖を向いたベンチが置かれています。']},
      pond:{t:'池',l:['飛び石と雪見灯籠のある、日本庭園の池です。','のぞきこむと、水の下をコイがゆったり泳いでいます。']},
      flowers:{t:'花畑',l:['畑いっぱいに花が咲きそろった、色あざやかな花畑です。','チューリップ畑のように、花がふんわりと列になって並んでいます。']},
      fields:{t:'田んぼ',l:['ぽってりしたあぜで区切られた、町の田んぼです。',['春','春は水を張った田に若い苗が並び、水面がきらりと光ります。'],['夏','夏は青々とした稲が、風にそよいでいます。'],['秋','秋は黄金色の稲穂が、重たそうに頭をたれています。'],['冬','冬の田んぼは、雪におおわれてまっしろです。']]},
      forest:{t:'森',l:['町のあちこちに、木がこんもりと茂っています。','深い森につつまれた、緑ゆたかな町なのです。']},
      bamboo:{t:'竹林',l:['節のある高い竹が、すらりと並んだ竹林です。','てっぺんでは、羽のような葉がふさふさとゆれています。']},
      orchard:{t:'果樹園',l:['日本の果樹園のように、季節ごとに木が姿を変えていきます。','実りの季節には、枝もたわわに実がなります。']},
      apple:{t:'りんご園',m:'モデル：青森・長野の観光りんご園',l:[['春','春のりんご園は、白い花と濃いピンクのつぼみでいっぱい。お花見のお客さんも来ています。'],['夏','夏は、小さな青い実にひとつずつ紙の袋をかけて、だいじに育てています。'],['秋','秋には赤いふじと黄色いりんごが実って、りんご狩りのお客さんでにぎわいます。'],['冬','冬は枝を切りそろえて、直売所も春までお休みです。']]},
      boats:{t:'帆船',l:['沖を、帆船がゆっくりと進んでいます。','波に合わせて上下にゆれながら、どこの港をめざしているのでしょう。']},
      birds:{t:'鳥',l:['羽ばたいては、すーっと長くすべるように、鳥たちが空をわたっていきます。',['sea','海辺のこの町の空を飛んでいるのは、カモメです。'],['night','夜になると、鳥たちもどこかでおやすみ中です。']]},
      snow:{t:'雪',l:[['冬','冬の町に、雪がしんしんと降りつもっています。'],'走る車やゴンドラ、飛ぶ鳥には、ふしぎと雪が積もりません。']},
      rainbow:{t:'虹',l:['昼の空に、大きな虹がかかりました。','太陽が低いときにだけあらわれる、本物の虹と同じしくみの虹です。']},
      stars:{t:'満天の星',l:['月のない夜には、天の川まで見えるほどの星空が広がります。','町を回すと、星空もいっしょにめぐります。']},
      estar:{t:'一番星',l:['日が沈んだばかりの西の空に、ひとつだけ光る星があります。','ゆっくりまたたくその星は、西を向いたときにだけ見つけられます。']},
      moon:{t:'月',l:['夜空にうかぶ月が、その方角から町をやさしく照らしています。']},
      crescent:{t:'三日月',l:['夜空にかかる、細い三日月です。','三日月の光が、その方角から町をほんのりと照らしています。']},
      nomoon:{t:'新月の星空',l:['今夜は新月。月のかわりに、星たちが夜空の主役です。']},
      dipper:{t:'北斗七星',l:['北の空の低いところに、7つの星のひしゃくがうかんでいます。','ひしゃくの先の2つの星をたどっていくと、北極星が見つかります。']},
      comet:{t:'ほうき星',m:'モデル：ヘール・ボップ彗星（1997年）',l:['空に、ほうき星があらわれました！','まっすぐな青い尾と、ふわっと広がるクリーム色の尾を、沈んだ太陽と反対の向きにのばしています。']},
      sun:{t:'太陽',l:[['dusk','夕日のまわりにあたたかい光の帯が広がって、町が夕焼け色にそまっていきます。'],['!dusk','空の太陽が、今日も町を明るく照らしています。'],['noon','お昼の太陽の高さは、季節によって変わります。']]},
      clear:{t:'雲ひとつない青空',l:['どこまでも青い、雲ひとつない空が広がっています。','こんな日は、絶好のおでかけ日和です。']},
      clouds:{t:'雲',l:['まあるい雲が、島のまわりをのんびりと流れています。','夜になっても、雲は消えずに空に残っています。']},
      fireworks:{t:'花火',l:['夜空に花火玉がきらきらと上がって、菊の花のように開きました。','開いた光は、しだれるように消えていきます。',['water','台船から打ち上げられる花火を、屋形船からも見物しています。']]},
      lights:{t:'町のあかり',l:[['lit','家々の窓と街灯にあかりがともって、町がやさしい光につつまれています。'],['!lit','夕方になると、家々の窓と街灯にあかりがともります。']]},
      traffic:{t:'車がたくさん走る道',l:['たくさんの車が行きかう、にぎやかな町です。','車はちゃんと信号を守って、交差点を曲がっていきます。']},
      banners:{t:'染め物の旗',l:['通りには、背の高いのぼり旗がずらりと並んでいます。','旗は風にふかれて、ゆらゆらとなびいています。']},
      house:{t:'家',l:['屋根の色が一軒ずつちがう、町の家々です。','どの家にも、それぞれの暮らしがあるのでしょう。']},
      season:{t:'季節',l:['あなたの名前の字から、この町の季節が決まりました。','花も田んぼも木の色も、みんなその季節のすがたをしています。']},
      size:{t:'町の大きさ',l:['あなたの名前の字から、この町の大きさが決まりました。']}};
'''
# 8: the tour of 3 with the cards of 5 at its stops; the card's lines that hold for the town are one paragraph, the model note last and small.
# tgo hands the tour its list (each character's thing and card kind), so the tour and the taps share one list
P['tap8.css']=_COP+"\n"+_COM7
_R8="(ls.length?`<div class=\"coP\">${esc(ls.join(''))}</div>`:'')+(D.m?`<div class=\"com7\">${esc(D.m)}</div>`:'')+'</div>';"
_G5="c.addEventListener('click',()=>pickChip(it));it.chip=c;row.appendChild(c)})}\n"
assert P['tap.js'].count(_G5)==1
# the tour's low card (a tall thing at the edge, seen from the front): at the stage's foot under the thing, a dashed leader line from the thing to its tail
_P5=("dn=bh0>up&&dw>up;", "y=dn?q.y+G:q.y-G-bh;", "svg.innerHTML=`<circle cx=\"${q.x.toFixed(1)}\" cy=\"${q.y.toFixed(1)}\" r=\"${w<600?3.5:4}\"/>`}")
_P8=("dn=card.low||bh0>up&&dw>up;", "y=card.low?h-6-bh:dn?q.y+G:q.y-G-bh;",
     "svg.innerHTML=`<circle cx=\"${q.x.toFixed(1)}\" cy=\"${q.y.toFixed(1)}\" r=\"${w<600?3.5:4}\"/>`+(card.low?`<line class=\"ld\" x1=\"${q.x.toFixed(1)}\" y1=\"${q.y.toFixed(1)}\" x2=\"${(x+tx).toFixed(1)}\" y2=\"${(y-7).toFixed(1)}\"/>`:'')}")
P['tap8.js']=P['tap.js'].replace(_R6,_R8).replace(_G5,_G5[:-2]+";return its}\n")
for a,b in zip(_P5,_P8):
    assert P['tap8.js'].count(a)==1
    P['tap8.js']=P['tap8.js'].replace(a,b)
P['v8.js']=r'''    /* 8 カメラで案内＋紹介カード (a museum audio guide, a picture-book encyclopedia's entries): the tour of 3 — a little after 「できました」 the view glides to each
       character's thing in turn, then to the town's other landmarks, and at last back to the whole island — with that thing's card of 5 at each stop instead of the bubble. The glides take 2.1 s to a
       thing (0.8 s to a thing of the sky, 2.2 s back to the whole island); a stop holds about 0.22 s a character of its card (5 to 11 s). A thing of the sky (or a bird, the sun, the moon) is shown from the whole view. Any touch, wheel or key ends the tour where it
       is (the view stays, the card closes); the taps and the chips of 5 work from the start. With reduced motion the view does not move: the cards of the things
       in view are shown one at a time in place */
''' + P['tour.js'] + r'''    function stop(){clear();tour=null;tstop()}
    /* a landmark's stop (L: the town's landmarks by their card's kind) is found by trying views, as the app will show them (eyeY: the height it looks at):
       the whole landmark (all that is built on its plot; the box round it on the stage) stands at about 0.3 of the stage's height, as near the middle as the view can
       be panned, inside the stage and clear of the name card and the view buttons, with its card's room above it. The views tried: the tour's slant (at most 66°, where the app starts tilting the eye
       up), turned from its own as little as will do (by 20° steps, all round if need be), near to far; the eye's point stays where the app lets it pan (reach), so a touch that ends the tour
       anywhere leaves the view as it is, over the island. Its card points at its top */
    const C=new THREE.Vector3(),E=new THREE.Vector3(),RT=new THREE.Vector3(),FW=new THREE.Vector3(),cam=camera.clone();
    /* the landmark's outermost corners in the world: of the meshes standing on its plot (above its ground), the farthest out in each of 124 directions
       (its outline on the stage is theirs, near enough). A part that has moved since 「できました」 (pose: each part's own matrix then; a windmill's sails, a wheel)
       is taken as all it sweeps: the ball round the highest moving part above it (its pivot), as far out as its corners reach */
    let pose0=new Map();const D=[];for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)for(let k=-2;k<=2;k++)if(i||j||k)D.push(new THREE.Vector3(i,j,k));
    const lmPts=c=>{const r=c.o.ref,S=r.S||2,x0=r.gi-1-town.lay.N/2,z0=r.gj-1-town.lay.N/2,b=new THREE.Box3(),P=[],mv=new Map();world.updateMatrixWorld(true);
      world.traverse(o=>{if(!solid(o)||o.isInstancedMesh)return;b.setFromObject(o);if(b.isEmpty()||b.getSize(C).length()>S*4)return;const l=world.worldToLocal(b.getCenter(C)),y=world.worldToLocal(E.copy(b.max)).y;
        if(!(l.x>x0&&l.x<x0+S&&l.z>z0&&l.z<z0+S&&y>c.e*.3+.06))return;let pv=null;for(let q=o;q&&q!==world;q=q.parent){const m=pose0.get(q);if(!m||q.matrix.elements.some((v,i)=>Math.abs(v-m[i])>1e-6))pv=q}
        const a=o.geometry.attributes.position,to=pv?(mv.get(pv)||mv.set(pv,[]).get(pv)):P;for(let i=0;i<a.count;i++)to.push(new THREE.Vector3().fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld))});
      mv.forEach((V,pv)=>{const ct=pv.getWorldPosition(new THREE.Vector3());let rd=0;for(const p of V)rd=Math.max(rd,p.distanceTo(ct));for(const d of D)P.push(d.clone().setLength(rd).add(ct))});
      const out=new Set();if(P.length)for(const d of D){let m=-1e9,q=null;for(const p of P){const v=d.dot(p);if(v>m){m=v;q=p}}out.add(q)}return [...out]};
    /* the landmark on the stage from a view P: [left, top, right, bottom] */
    const rectOf=(B,P)=>{cam.position.setFromSpherical(S1.set(P.r,P.ph,P.th)).add(C.set(P.x,eyeY(P.r,P.ph),P.z));cam.lookAt(C);cam.updateMatrixWorld(true);
      const w=cvs.clientWidth,h=cvs.clientHeight,R=[1e9,1e9,-1e9,-1e9];for(const p of B){E.copy(p).project(cam);
        const x=(E.x+1)/2*w,y=(1-E.y)/2*h;R[0]=Math.min(R[0],x);R[1]=Math.min(R[1],y);R[2]=Math.max(R[2],x);R[3]=Math.max(R[3],y)}return R};
    /* the eye's point for distance r, slant ph and turn th that puts the box's middle at (cx, cy) on the stage (Broyden's method: J, the shift on the
       stage for a step of the eye's point sideways and forward, measured once, then corrected by each step) */
    const aim=(B,r,ph,th,cx,cy,c)=>{const P={x:c.x,z:c.z,r,ph,th};RT.set(Math.cos(th),0,-Math.sin(th));FW.set(-Math.sin(th),0,-Math.cos(th));
      const mid=Q=>{const R=rectOf(B,Q);return [(R[0]+R[2])/2,(R[1]+R[3])/2]};let m=mid(P);const a=mid({...P,x:P.x+RT.x,z:P.z+RT.z}),b=mid({...P,x:P.x+FW.x,z:P.z+FW.z}),
        J=[a[0]-m[0],b[0]-m[0],a[1]-m[1],b[1]-m[1]];
      for(let k=0;k<5;k++){const ex=cx-m[0],ey=cy-m[1];if(Math.hypot(ex,ey)<1)break;const det=J[0]*J[3]-J[1]*J[2];if(Math.abs(det)<1e-9)break;
        const u=(ex*J[3]-ey*J[1])/det,v=(J[0]*ey-J[2]*ex)/det;P.x+=RT.x*u+FW.x*v;P.z+=RT.z*u+FW.z*v;const n=mid(P),q=u*u+v*v,
        fx=n[0]-m[0]-J[0]*u-J[1]*v,fy=n[1]-m[1]-J[2]*u-J[3]*v;J[0]+=fx*u/q;J[1]+=fx*v/q;J[2]+=fy*u/q;J[3]+=fy*v/q;m=n}return P};
    const lmAt=(it,P0,c)=>{const B=lmPts(c);if(!B.length)return null;cam.copy(camera);const mc=new THREE.Box3().setFromPoints(B).getCenter(new THREE.Vector3());const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,f=fig.getBoundingClientRect(),
        /* the parts of the stage the landmark keeps off (「まん中に戻る」 too, which shows once the view has left the middle) */
        ko=['.sign','.rot','#home'].map(s=>fig.querySelector(s)).filter(e=>e&&e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [r.left-f.left-4,r.top-f.top-4,r.right-f.left+4,r.bottom-f.top+4]}),
        /* its card's height, as it will open (a long one scrolls in the top half) */
        ce=cardEl(it.k);if(!ce)return null;ce.style.setProperty('--coh',h+'px');const yt=6+G+Math.min(ce.offsetHeight,h/2-G-6);ce.remove();
      const q=pose(it,P0,1),ph=Math.min(q.ph,THREE.MathUtils.degToRad(66));let best=null;
      const r0=controls.minDistance*1.05,r1=controls.maxDistance*.95,tr=(r,dt)=>{if(r<r0||r>r1)return;const e=reach(r);let yb=h-8,P,R,o;for(let k=0;k<2;k++){P=aim(B,r,ph,q.th+dt,w/2,(yt+yb)/2,mc);P.x=THREE.MathUtils.clamp(P.x,-e,e);P.z=THREE.MathUtils.clamp(P.z,-e,e);R=rectOf(B,P);o=ko.filter(b=>hit(R,b));if(!o.length)break;yb=Math.min(...o.map(b=>b[1]))}
        if(o.length||R[0]<8||R[2]>w-8||R[1]<yt||R[3]>h-8||cam.position.y<floorAt(cam.position.x,cam.position.z)+.2)return;
        const s=Math.abs((R[3]-R[1])/h-.3)+.1*Math.abs(dt)+.3*Math.abs((R[0]+R[2])/w-1);if(!best||s<best.s)best={s,P}};
      /* each turn (while it could still do better): near to far in steps of a fifth, then finer round the best */
      for(let i=0;i<18;i++){const dt=(i&1?-1:1)*Math.ceil(i/2)*Math.PI/9;if(best&&.1*Math.abs(dt)>=best.s)break;const b0=best;
        for(let r=r0;r<r1;r*=1.2)tr(r,dt);if(best!==b0)for(const k of [.9,.95,1.05,1.1])tr(best.P.r*k,dt)}
      if(!best)return null;/* the card's point: the landmark's top as seen from there */rectOf(B,best.P);let A=B[0],ay=-1e9;for(const p of B){const y=E.copy(p).project(cam).y;if(y>ay){ay=y;A=p}}
      return {it,P:best.P,g:2100,pt:()=>W.copy(A)}};
    /* a stop: its view, with room above the thing for its card, and the glide's time. A tall thing at the island's edge (the mountain) can not be looked beyond:
       it is seen whole from the front (the town's side), from a little farther, and its card stands low on the stage under it (low) */
    const at=(it,P0,rm,L)=>{if(rm)return {it,P:P0,g:0};const P=pose(it,P0,1.6),m=N/2*.85-1e-3;if(P===P0)return {it,P,g:800};
      const s=L.has(it.k)&&lmAt(it,P0,L.get(it.k));if(s)return s;
      return Math.max(Math.abs(P.x),Math.abs(P.z))<m?{it,P,g:2100}:{it,P:{...pose(it,P0,-.6),r:P0.r*.85},g:2100,low:1}};
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;const its=tgo(T,hits,lab);pose0=new Map();world.updateMatrixWorld(true);world.traverse(o=>pose0.set(o,o.matrix.elements.slice()));
      later(()=>{const rm=reduce.matches,ks=new Set(),P0=here(),inV=it=>(proj(it.pt())||{}).in,
          /* the town's own landmarks, each with its card's kind */
          n=T.lay.N,refs=new Set(),all=T.lay.all.filter(c=>c.o&&c.o.k==='lm'&&c.o.ref&&!refs.has(c.o.ref)&&refs.add(c.o.ref)).map(c=>{const r=c.o.ref,S=r.S||2,x=r.gi-1-n/2+S/2,z=r.gj-1-n/2+S/2,pt=lmTop(c),q=pt();
            return {k:cellKind(T,new THREE.Vector3(x,0,z),{}),c,pt,d:Math.hypot(x,z),x:q.x,z:q.z}}),L=new Map(all.map(it=>[it.k,it.c]).reverse()),
          st=its.filter(it=>it.k&&!ks.has(it.k)&&(it.sky||!rm&&!it.mv||inV(it))&&ks.add(it.k)).map(it=>at(it,P0,rm,L));
        /* then the landmarks that no stop has shown (no character made them, so their cards have none): at most 3, those nearest the middle,
           each time the one nearest the last stop */
        const lm=all.filter(it=>CARD[it.k]&&!ks.has(it.k)&&(!rm||inV(it))&&ks.add(it.k)).sort((a,b)=>a.d-b.d).slice(0,3);
        let p=st.length?st[st.length-1].P:P0;while(lm.length){lm.sort((a,b)=>Math.hypot(a.x-p.x,a.z-p.z)-Math.hypot(b.x-p.x,b.z-p.z));p=lm.shift();st.push(at(p,P0,rm,L))}
        if(!st.length)return;st.push({P:P0,g:rm?0:2200});tour={st,rm,a:P0,k:0,t0:performance.now(),hold:0}},2400)}
    /* each frame, after the controls: the glide to the stop, then its card for its time; the last stop is the whole island again */
    function tick(){if(!tour)return;const n=performance.now(),s=tour.st[tour.k],u=s.g?ease(Math.min(1,(n-tour.t0)/s.g)):1;if(!tour.rm)glide(tour.a,s.P,u,eyeY);if(u<1)return;
      if(!s.it){tour=null;return}
      if(!tour.hold){const it=s.it;openCard(it.k,it.sky?null:s.pt||it.pt,null,it.sky);if(card&&s.low){card.low=1;tplace()}tour.hold=card?THREE.MathUtils.clamp(220*card.el.textContent.replace(/\s/g,'').length,5000,11000):1;tour.t1=n}
      if(n-tour.t1>=tour.hold){closeCard();tour.a=s.P;tour.k++;tour.t0=n;tour.hold=0}}
    const quit=()=>{clear();if(tour){tour=null;closeCard()}};
    fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    return {go,stop,place:tplace,tick,list}})();
'''

# 9: the cards of 8, and a tap almost anywhere opens one: the town's ordinary things get kinds of their own (the tour of 8 is unchanged; these are for taps only).
# The card texts are CARD of cards8.js with the kinds of cards9.js added to it (src/cards9.js: Object.assign(CARD,{...}); a key given there again replaces 8's card)
P['cards9.js']=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','cards9.js'),encoding='utf-8').read()
P['tap9.css']=P['tap8.css']
_K8=("const lp=world.worldToLocal(i.point.clone()),k=cellKind(T,lp,o);if(k===undefined)continue;if(!k)return null;land=1;\n"
     "        const p=lp.clone();return {k,pt:()=>world.localToWorld(W.copy(p))}}")
_K9="const h=hitAt(T,i,cx,cy);if(h===undefined)continue;if(!h)return null;land=1;return h}"
_C9=r'''    /* 9: a hit on the town: {k, pt}. pt follows a thing that moves (a person, a car, the train, an animal, the crane's slewing part), else it stays at the point.
       People and cars are small: a tap on a street or a lawn within 12 px of one is taken as on it */
    function hitAt(T,i,cx,cy){let fo=null,at=null;const lp=world.worldToLocal(i.point.clone());let k=cellKind(T,lp,i.object,i,f=>{fo=f});if(!k)return k;
      if(!fo&&(k==='road'||k==='traffic'||k==='lawn')){let dm=12;world.traverse(o=>{if(!(o.userData.person||o.userData.rvCar)||!o.visible)return;const q=proj(o.getWorldPosition(Q));if(q){const d=Math.hypot(q.x-cx,q.y-cy);if(d<dm){dm=d;fo=o}}});
        if(fo){k=fo.userData.person?'person':carKey(fo);at=new THREE.Vector3()}}
      if(fo){const off=at||fo.worldToLocal(i.point.clone());return {k,pt:()=>fo.localToWorld(W.copy(off))}}
      return {k,pt:()=>world.localToWorld(W.copy(lp))}}
    /* a car's model (car_sedan, car_hatchback, car_stationwagon, car_taxi, car_police) by its parts' geometries: a car on the road, one parked in a landmark or on a lot */
    let CG=null;const carKey=o=>{if(!CG){CG=new Map();Object.keys(MODELS).forEach(m=>{if(/^car_/.test(m))MODELS[m].parts.forEach(q=>CG.set(q.g,m))})}let k=null;o.traverse(m=>{if(!k&&m.geometry)k=CG.get(m.geometry)||null});return k};
    /* inside a landmark: the zoo's four animals (each set in its own corner pen), the farm's horses, sheep and ducks, the crane over the building site (its slewing part, and its mast
       by where it stands), the ambulance in its bay at the hospital. A: the landmark's own part the hit is in */
    const AMB=new THREE.Vector3(.83,.023,-.054);
    function lmThing(T,k,top,A,i){if(!top||!top.userData.rvLm)return null;
      if(k==='newtown'&&(!A||!A.isGroup)){const l=top.worldToLocal(i.point.clone());return Math.abs(l.x-.54)<.1&&Math.abs(l.z+.74)<.1&&l.y>.2?['crane',null]:null}
      if(!A||!A.isGroup||A.userData.person||A.userData.tree)return null;const P=A.position;
      if(k==='zoo'&&!T.fx.has('small'))return A.userData.y0===undefined?null:[P.x<0?(P.z<0?'an_elephant':'an_lion'):P.z<0?'an_giraffe':'an_penguin',A];
      if(k==='zoo'){const n={};A.traverse(m=>{if(m.isMesh)n[m.geometry.type]=(n[m.geometry.type]||0)+1});return n.ConeGeometry?['an_duck',A]:n.CapsuleGeometry?['an_horse',A]:n.SphereGeometry>=8?['an_sheep',A]:null}
      if(k==='newtown')return ['crane',A];
      if(k==='hospital'&&P.distanceTo(AMB)<.02)return ['car_ambulance',null];
      return null}
    /* a road or a railway running into a hill two steps or more above it: the tunnel's mouth, on the hill's face or on the headwall that stands out over the road's own cell */
    const tunnel=(T,c,p,i,j)=>{const N=T.lay.N,ax=(r,a)=>r.rail||r.t==='road'&&(r.dir==='x'||r.dir===(a?'i':'j'));
      return [[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const r=T.lay.C[i+a]?.[j+b];if(!r)return false;const ed=a?Math.abs(p.x-(i-N/2+(a>0?1:0))):Math.abs(p.z-(j-N/2+(b>0?1:0)));
        if(c.t!=='road'&&c.t!=='bridge'&&c.t!=='sea'&&c.t!=='river'&&!c.pond&&!c.rail)return ax(r,a)&&c.e>=r.e+2&&p.y<c.e*.3-.05&&ed<.45;
        return (c.t==='road'||c.rail)&&ax(c,a)&&r.t!=='road'&&!r.rail&&r.e>=c.e+2&&p.y>c.e*.3+.06&&ed<.2})};
    /* a flight of steps: the town's steps are built in their own stones (the flights along walls and their landings, the broad flights up to a level, the floor of a stair notch),
       and the static parts are drawn in one batch per colour, so the stone's colour tells a step */
    const STC=new Set(['cfc6b6','d8d0c2','e4ded2']),stairs=i=>!!(i.object.material&&i.object.material.color)&&STC.has(i.object.material.color.getHexString());
    /* a point on the island: the kind of thing there (undefined: look past it, null: nothing to tell). fol(o): the card follows o */
    function cellKind(T,p,o,i,fol){const Lay=T.lay,N=Lay.N,C=Lay.C,ii=Math.floor(p.x+N/2),jj=Math.floor(p.z+N/2),c=C[ii]&&C[ii][jj];
      if(o.material&&o.material.customProgramCacheKey&&o.material.customProgramCacheKey()==='whale')return 'whale';
      /* the river's fall over the island's edge (its sheet and its lip), outside the island */
      if(o.userData&&o.userData.edgefall)return 'fall';
      /* the rock under the island, and the earth of its sides */
      if(p.y<-.69)return 'rock';
      {const q=C[Math.min(N-1,Math.max(0,ii))][Math.min(N-1,Math.max(0,jj))];if(Math.max(Math.abs(p.x),Math.abs(p.z))>N/2-.03&&p.y<(q.t==='sea'||q.t==='river'||q.pond?-.05:q.e*.3-.03))return 'earth'}
      /* a person (standing, or sitting), a car by its model; the train at the platform stays the station's */
      const up=[];if(o.isObject3D)for(let q=o;q&&q!==world;q=q.parent)up.push(q);
      {const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return 'person'}}
      if(up.length){const cr=up.find(q=>q.userData.rvCar),k=carKey(cr||o);if(k){if(cr)fol(cr);return k}}
      /* a signal at a crossroads; on a fireworks night the launch barge (台船) and the yakatabune on the water (they bob: the card follows) */
      if(up.some(q=>q.userData.signal))return 'signal';
      {const b=up.find(q=>q.userData.barge||q.userData.yakata);if(b){fol(b);return b.userData.barge?'barge':'yakata'}}
      const lm=Lay.all.find(q=>q.o&&q.o.k==='lm'&&q.o.ref&&(()=>{const r=q.o.ref,S=r.S||2;return ii>=r.gi-1&&ii<r.gi-1+S&&jj>=r.gj-1&&jj<r.gj-1+S})());
      if(lm){const k=lm.o.ref.lm,x=lmThing(T,k,up[up.length-1],up[up.length-2],i);if(x){if(x[1])fol(x[1]);return x[0]}return k==='zoo'&&T.fx.has('small')?'farm':k}
      /* the station's train out on the line, a bench, a street lamp */
      {const tr=up.find(q=>q.userData.train);if(tr){fol(tr);return 'train'}}
      if(up.some(q=>q.isGroup&&q.userData.nosnow&&q.parent===world&&q.children.length&&q.children.every(m=>m.isMesh&&m.geometry.type==='BoxGeometry')))return 'bench';
      if(o.isInstancedMesh&&MODELS.lamp&&MODELS.lamp.parts.some(q=>q.g===o.geometry))return 'lamp';
      /* a tree, also where it leans out over the next cell (it stands at its lot's edge); an orchard's, a bamboo grove's and the mountain's trees stay theirs */
      if(c&&up.some(q=>q.userData.tree)&&!(c.o&&(c.o.k==='orc'||c.o.k==='bam')||T.ter==='山あい'&&c.e>=3))return T.fx.has('forest')?'forest':T.season==='冬'&&T.fx.has('snow')?'snow':'tree';
      if(stairs(i))return 'stairs';
      if(!c)return Math.hypot(p.x,p.z)>N*.75?undefined:null;
      const F=Lay.fall;if(F&&F.c&&T.cv.has('fall')&&[F.c,F.n].some(q=>Math.abs(q.i-ii)<=1&&Math.abs(q.j-jj)<=1)&&(c.pond||p.y>.25))return 'fall';
      /* the mountain's cone stands over the cells at its foot: a point well above its cell's own ground (and above anything built there) is the mountain */
      if(T.ter==='山あい'&&p.y>c.e*.3+.75)return 'mountain';
      if(c.t==='sea'){if(c.o&&c.o.k==='boat'&&p.y>.24)return 'boats';return T.cv.has('calm')?'calm':'sea'}
      if(c.t==='sand')return c.o&&c.o.k==='umb'&&p.y>c.e*.3+.05?'umb':'beach';
      if(c.t==='river'||c.t==='bridge'&&p.y<.26)return 'river';
      if(c.t==='bridge')return 'bridge';
      if(c.pond)return T.cv.has('lake')?'lake':'pond';/* only 湖 makes a lake; 池 and the lotus make a garden pond */
      if(c.t==='field')return 'fields';
      /* a flower plot: the flower it shows (a plot left bare beside the one thick field is lawn) */
      if(c.fld||c.flw){const f=R3.flOf(c);if(f)return 'fl_'+f}
      const ok=c.o&&c.o.k;
      /* a building: an apartment block (2 to 4 floors) has a shop on its ground floor where it fronts a street on its level; the rest is a house */
      if(ok==='b'){const b=c.o;if(!b.apt)return 'b_house';const sh=b.shop&&[[1,0],[-1,0],[0,1],[0,-1]].some(([a,d])=>{const q=C[ii+a]?.[jj+d];return q&&q.t==='road'&&q.e===c.e});return sh&&p.y<c.e*.3+.45?'b_shop':'b_apt'}
      if(ok==='orc')return c.o.fc==='#e03131'?'apple':'orchard';
      if(ok==='bam')return 'bamboo';
      if(ok==='boat')return 'boats';
      if(tunnel(T,c,p,ii,jj))return 'tunnel';
      if(T.ter==='山あい'&&c.t==='grass'&&(c.e>=3||p.y>1.2))return 'mountain';
      if(ok==='t'&&T.fx.has('forest'))return 'forest';
      /* a zebra crossing: its band of five stripes on a road just outside a crossroads (as the app lays them: .64 from the crossroads' middle, .15 apart, each .17 by .075) */
      if(c.t==='road'&&p.y<c.e*.3+.02&&[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const x=C[ii-a]?.[jj-b];if(!x||x.t!=='road'||x.dir!=='x')return false;
        const u=a?(p.x-(ii-a-N/2+.5))*a:(p.z-(jj-b-N/2+.5))*b,v=a?p.z-(jj-N/2+.5):p.x-(ii-N/2+.5);return Math.abs(u-.64)<.09&&Math.abs(v)<.34}))return 'zebra';
      if(c.rail)return c.t==='road'?'xing':'track';
      /* a street lamp's head (lit at dusk and at night), over the corner of its street */
      if(ok==='lamp'&&p.y>c.e*.3+.4&&Math.hypot(p.x-(ii-N/2+.1),p.z-(jj-N/2+.1))<.35)return 'lamp';
      if(c.t==='road')return T.fx.has('traffic')?'traffic':'road';
      if(T.season==='冬'&&T.fx.has('snow')&&(ok==='t'||c.t==='grass'))return 'snow';
      if(ok==='t')return 'tree';
      if(T.ter==='丘の上'&&c.t==='grass'&&c.e>=1)return 'hill';
      /* an open lot's use (when the density proposal is applied) */
      if(c.use&&!c.useOff&&CARD['lot_'+c.use.k])return 'lot_'+c.use.k;
      if(c.t==='grass')return 'lawn';
      return null}
    /* the characters a card names: its own, or those of what it is part of (the zoo or the farm of an animal, the building site of the crane, the town of cars of a car,
       the town's colours of a building, the name's flowers of a flower plot, the fireworks of the boats, the Dipper of Polaris) */
    const srcOf=k=>HL.get(k)||HL.get(/^an_/.test(k)?(TT.fx.has('small')?'farm':'zoo'):k==='crane'?'newtown':k==='car_ambulance'?'hospital':/^car_/.test(k)?'traffic':/^b_/.test(k)?'house':/^fl_/.test(k)?'flowers':k==='polaris'?'dipper':k==='yakata'||k==='barge'?'fireworks':'')||[];
    /* 斗: the star of the Dipper nearest a tap, within 22 px (its 8 points on the sky dome as the app draws them, Polaris last; none below the horizon). Polaris has its
       own card, pointing at it (as the sun's and the moon's do); one of the seven stars gives the Dipper's card, a card of the whole sky. The dome stands round the eye,
       so a star's place in the world is the eye's plus its direction */
    function dipStar(cx,cy){const d=skyDome;if(!d||!d.visible||!TT.cv.has('dipper'))return null;const pm=d.children.find(o=>o.isPoints&&o.material.size===7),a=pm&&pm.geometry.attributes.position;if(!a||a.count!==8)return null;
      const at=i=>W.fromBufferAttribute(a,i).applyQuaternion(d.quaternion).multiplyScalar(d.scale.x).add(camera.position);let bi=-1,dm=22;
      for(let i=0;i<8;i++){const p=at(i);if(p.y-camera.position.y<.02*d.scale.x)continue;const q=proj(p,0);if(q){const e=Math.hypot(q.x-cx,q.y-cy);if(e<dm){dm=e;bi=i}}}
      return bi<0?null:{d:at(bi).distanceTo(camera.position),k:bi===7?'polaris':'dipper',pt:bi===7?()=>at(7):null}}
'''
_CK=(P['tap8.js'].index("    /* a point on the island: the kind its cell stands for"),P['tap8.js'].index("    /* the card: title, the characters it came from"))
# a house and the flower of the name's own field keep the character's label as their title (as house and flowers do in 8)
_T8="const title=k==='flowers'||k==='orchard'||k==='season'||k==='size'||k==='house'&&src.length?(src[0]&&src[0].lab)||D.t:D.t;"
_T9=("const title=k==='flowers'||k==='orchard'||k==='season'||k==='size'||(k==='house'||k==='b_house'||k==='fl_suisen'||T.flk&&!wfRest(T)&&k==='fl_'+T.flk)&&src.length?(src[0]&&src[0].lab)||D.t:D.t;")
P['tap9.js']=P['tap8.js'][:_CK[0]]+_C9+P['tap8.js'][_CK[1]:]
for a,b in ((_K8,_K9),("const src=(HL.get(k)||[]),","const src=srcOf(k),"),(_T8,_T9),
            (" Houses get a short card; roads, lawns and plazas get none */"," In 9 almost every thing has a card: the town's ordinary things (trees, lawns, streets, people, cars...) too */"),
            # a card line's condition: 'a&b' is a and b (each part as before, '!' for not); gull / swallow / sparrow / muku: the town's birds are of that kind; small / big: the town's size; edgefall: the town's fall is its river pouring over the island's edge (no terrace to fall from)
            ("const tcond=(T,w)=>{if(w[0]==='!')","const tcond=(T,w)=>{if(w.includes('&'))return w.split('&').every(x=>tcond(T,x));if(w[0]==='!')"),
            ("w==='water'?cs.some(c=>c.t==='sea'||c.t==='river'):T.season===w};\n",
             "w==='water'?cs.some(c=>c.t==='sea'||c.t==='river'):w==='small'||w==='big'?T.fx.has(w):w==='edgefall'?T.cv.has('fall')&&!T.lay.fall:BIRD.has(w)?birdOf(T)===w:T.season===w};\n"
             "    /* the kind of the town's birds, as the app picks it: gulls where the island has sea; inland, swallows from April to September (with no month: in a spring or a summer),\n"
             "       a flock of ムクドリ in an autumn without them, else sparrows */\n"
             "    const BIRD=new Set(['gull','swallow','sparrow','muku']),birdOf=T=>{if(!T.fx.has('birds'))return null;if(T.lay.all.some(c=>c.t==='sea'))return 'gull';\n"
             "      const sw=T.mon?T.mon>=4&&T.mon<=9:T.season==='春'||T.season==='夏';return sw?'swallow':T.season==='秋'?'muku':'sparrow'};\n"),
            # 斗: a tap on a star of the Dipper (Polaris: its own card)
            ("if(q&&Math.hypot(q.x-cx,q.y-cy)<44){best={d:camera.position.distanceTo(s.position),k,pt:()=>W.copy(s.position)};break}}\n",
             "if(q&&Math.hypot(q.x-cx,q.y-cy)<44){best={d:camera.position.distanceTo(s.position),k,pt:()=>W.copy(s.position)};break}}if(!best)best=dipStar(cx,cy);\n")):
    assert P['tap9.js'].count(a)==1,a[:60]
    P['tap9.js']=P['tap9.js'].replace(a,b)
# the flower a plot shows, for the cards (the builder's own choice, read where it is made): the one thick field's (ネモフィラ's hill in spring when the name names no flower,
# スイセン in a winter that rests it), a clump beside it, or the plot's own; null for a plot drawn bare
_FL8="function fieldKind(){return mkFLS().fk}"
_FL9=(_FL8+"\n    /* [callout 9] the flower a plot shows (its card's kind; null: drawn bare) */"
      "R3.flOf=c=>c.fld?(nemoB()?'nemo':wfOn()?'suisen':fieldKind()):null;")
# (main now draws a flower plot outside the one field as plain lawn, and has no clump / flKind any more: such a plot is a lawn)


# 10: 9 with the parts of a landmark told apart by where a tap lands (in the landmark's own frame, as the app builds it), and the tap reactions of src/rx10.js
P['rx10.js']=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','rx10.js'),encoding='utf-8').read()
P['tap10.css']=P['tap8.css']
P['tap10.js']=P['tap9.js']
for a,b in (("const h=hitAt(T,i,cx,cy);if(h===undefined)continue;if(!h)return null;land=1;return h}","const h=hitAt(T,i,cx,cy);if(h===undefined)continue;if(!h)return null;land=1;h.i=i;return h}"),
            ("const f=kindAt(x,y);if(!f){closeCard();return}","const f=kindAt(x,y);if(!f){closeCard();return}poke(TT,f);"),
            # 新しいビルの工事: the crane (as in 9), the podium of shops in front with its rooftop garden (z > .04), the two finished towers (behind, x < .2); the tower going up keeps the card of the site.
            # 市役所: its forecourt fountain (a basin .34 across at x -.6, z .3)
            ("if(k==='newtown'&&(!A||!A.isGroup)){const l=top.worldToLocal(i.point.clone());return Math.abs(l.x-.54)<.1&&Math.abs(l.z+.74)<.1&&l.y>.2?['crane',null]:null}",
             "if(k==='newtown'&&(!A||!A.isGroup||A.userData.tree)){const l=top.worldToLocal(i.point.clone());return Math.abs(l.x-.54)<.1&&Math.abs(l.z+.74)<.1&&l.y>.2?['crane',null]:l.y<.035?null:l.z>.04?['nt_shops',null]:l.z<-.26&&l.x<.2?['nt_tower',null]:null}\n"
             "      if(k==='hall'){const l=top.worldToLocal(i.point.clone());if(Math.abs(l.x+.6)<.17&&Math.abs(l.z-.3)<.17&&l.y<.3)return ['hall_fountain',null]}"),
            ("k==='crane'?'newtown':","k==='crane'||/^nt_/.test(k)?'newtown':k==='hall_fountain'?'hall':"),
            # a sailboat lies at its berth, often in another cell than the one the layout gave it: a tap on the boat itself is the boats' card
            ("if(c.t==='sea'){if(c.o&&c.o.k==='boat'&&p.y>.24)return 'boats';","if(c.t==='sea'){if(up.some(q=>q.userData.boat)||c.o&&c.o.k==='boat'&&p.y>.24)return 'boats';"),
            # no leader lines (the user: 「線で伸ばすのをやめよう」): neither from a chip on the name card to its thing, nor from a card set low in the view to its thing; the dot stays
            ("if(q&&card.chip){const cr=card.chip.getBoundingClientRect();svg.insertAdjacentHTML('afterbegin',`<line class=\"ld\" x1=\"${(cr.left-r0.left+cr.width/2).toFixed(1)}\" y1=\"${(cr.bottom-r0.top+2).toFixed(1)}\" x2=\"${q.x.toFixed(1)}\" y2=\"${q.y.toFixed(1)}\"/>`)}",""),
            ("+(card.low?`<line class=\"ld\" x1=\"${q.x.toFixed(1)}\" y1=\"${q.y.toFixed(1)}\" x2=\"${(x+tx).toFixed(1)}\" y2=\"${(y-7).toFixed(1)}\"/>`:'')","")):
    assert P['tap10.js'].count(a)==1,a[:60]
    P['tap10.js']=P['tap10.js'].replace(a,b)
# 10 (the user: 「噴水の上を指して」): a card points at the top of the thing it names, and is set clear of it (above it, or under its foot when there is no room above)
P['aim10.js']=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','aim10.js'),encoding='utf-8').read()
for a,b in (("      if(fo){const off=at||fo.worldToLocal(i.point.clone());return {k,pt:()=>fo.localToWorld(W.copy(off))}}\n      return {k,pt:()=>world.localToWorld(W.copy(lp))}}\n","      return aimHit(T,i,k,fo,lp)}\n"+P['aim10.js']),
            ("card={k,el,pt,chip,sky:!pt||sky,show:1};","card={k,el,pt,chip,sky:!pt||sky,show:1,bb:pt&&pt.bb||null};"),
            ("const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,up=q.y-G-6,dw=h-q.y-G-6;ib.style.maxHeight='';const bh0=d.offsetHeight,dn=card.low||bh0>up&&dw>up;",
             "const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,BB=card.bb&&card.bb(),R=BB?scrRect(BB):null,up=(R?Math.min(q.y,R.t):q.y)-G-6,dw=h-(R?Math.max(q.y,R.b):q.y)-G-6;ib.style.maxHeight='';const bh0=d.offsetHeight,dn=card.low||bh0>up&&dw>up;const yb=dn&&R?Math.max(q.y,Math.min(h-8,R.b)):q.y;"),
            (":dn?q.y+G:q.y-G-bh;",":dn?yb+G:(R?Math.min(q.y,R.t):q.y)-G-bh;")):
    assert P['tap10.js'].count(a)==1,a[:60]
    P['tap10.js']=P['tap10.js'].replace(a,b)
# 11: the small name tag on a thing that reacts (the user: 「カードで隠れることが多いので…さりげなく表示する」); 12 = 11 with the book's 案B
P['tag11.js']=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','tag11.js'),encoding='utf-8').read()
P['tap11.css']=P['tap10.css']+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','tag11.css'),encoding='utf-8').read()
P['tap11.js']=P['tap10.js']
for a,b in (("const f=kindAt(x,y);if(!f){closeCard();return}poke(TT,f);",
             "const f=kindAt(x,y);if(!f){closeCard();tagOff();return}const r=poke(TT,f);if(r){const again=tag&&tag.k===f.k&&tag.n===r.n;tagOff();if(!again){closeCard();tagOn(f,r);return}openCard(f.k,f.pt,null,!f.pt);return}tagOff();"),
            ("function tplace(){if(!card)return;","function tplace(){tagPlace();if(!card)return;"),
            ("function tstop(){clearTimeout(ct);closeCard();","function tstop(){clearTimeout(ct);closeCard();tagOff();"),
            ("    /* a car's model (car_sedan",P['tag11.js']+"    /* a car's model (car_sedan")):
    assert P['tap11.js'].count(a)==1,a[:60]
    P['tap11.js']=P['tap11.js'].replace(a,b)
P['tap12.css']=P['tap11.css'];P['tap12.js']=P['tap11.js']
P['rx12.js']=P['rx10.js'].replace("RXBOOK='A'","RXBOOK='B'",1)
# 10, in the app: the things that react, marked where they are made (the swing seats, the zoo's heads and the elephant's trunk, the boats, the hall's jet, the library's book);
# a 児童公園's two swing seats become small groups of their own hung from the bar (the same chains and seat, as meshes), so they can swing
E10=[("const sw=new THREE.Group();sw.position.set(wx+a2,H,wz);g.add(sw);","const sw=new THREE.Group();sw.position.set(wx+a2,H,wz);g.add(sw);sw.userData.swing=1;"),
     ("[-1,1].forEach(e=>{const s=S+e*.055;[-1,1].forEach(b=>rod([s+b*.018,.206,T],[s+b*.018,.06,T],.0015,'#8a8f96',4));Bx(.05,.006,.026,s,.055,T,'#f2c230',false)})}",
      "[-1,1].forEach(e=>{const s=S+e*.055,[x,z]=W(s,T),o=new THREE.Group(),sw=new THREE.Group();o.position.set(x,ty+.206,z);o.rotation.y=ry;o.add(sw);sw.userData.swing=2;world.add(o);\n"
      "        [-1,1].forEach(b=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0015,.0015,.146,4),mat('#8a8f96'));m.position.set(b*.018,-.073,0);m.receiveShadow=true;sw.add(m)});\n"
      "        const st=new THREE.Mesh(new THREE.BoxGeometry(.05,.006,.026),mat('#f2c230'));st.position.y=-.148;st.receiveShadow=true;sw.add(st)})}"),
     ("anim.push(t=>{const a=t*.0012+ph;tr.rotation.z=","e.userData.hd=hd;e.userData.tr=tr;e.userData.ears=ears;e.userData.tl=tl;e.userData.sp='el';anim.push(t=>{const a=t*.0012+ph;tr.rotation.z="),
     ("anim.push(t=>{nk.rotation.z=Math.sin(t*.0006+ph)*.07;","e.userData.hd=hd;e.userData.nk=nk;e.userData.tl=tl;e.userData.sp='gi';anim.push(t=>{nk.rotation.z=Math.sin(t*.0006+ph)*.07;"),
     ("anim.push(t=>{tl.rotation.y=Math.sin(t*.0018+ph)*.3;hd.rotation.y=","e.userData.hd=hd;e.userData.tl=tl;e.userData.ers=ers;e.userData.sp='li';anim.push(t=>{tl.rotation.y=Math.sin(t*.0018+ph)*.3;hd.rotation.y="),
     ("[-1,1].forEach(s=>{eye(hd,.08,.017,s*.024,.0085);P(hd,SPH(.018,10,8).scale(.6,1,1),Y,.02,.05,s*.04)});","const ers=[-1,1].map(s=>{eye(hd,.08,.017,s*.024,.0085);return P(hd,SPH(.018,10,8).scale(.6,1,1),Y,.02,.05,s*.04)});"),
     ("pose(0);anim.push(pose);e.scale.setScalar(sc);return e}","e.userData.hds=[A,C1,C2].map(o=>o.userData.hd);e.userData.pgs=[A,C1,C2];e.userData.sp='pe';pose(0);anim.push(pose);e.scale.setScalar(sc);return e}"),
     ("g.position.set(x0,WY-.02,z0);g.rotation.y=Math.atan2(T.wind[1],-T.wind[0]);","g.position.set(x0,WY-.02,z0);g.rotation.y=Math.atan2(T.wind[1],-T.wind[0]);g.userData.boat=1;"),
     ("const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.userData.nosnow=1;","const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.userData.nosnow=1;g.userData.boat=1;"),
     ("jt.position.set(fx,.145,fz);g.add(jt);","jt.position.set(fx,.145,fz);g.add(jt);jt.userData.jet=1;"),
     ("bk.scale.setScalar(1.35);g.add(bk);","bk.scale.setScalar(1.35);g.add(bk);bk.userData.book=1;"),
     # the landmarks that react (later_list 343): the lighthouse's beams, the mill's sails, the wheel's cabins, the clock's faces, the castle's pennants, the stage's crowd, the inn's steam
     ("anim.push(t=>{pv.rotation.y=t*.0009;","pv.userData.lbeam=bms;anim.push(t=>{pv.rotation.y=t*.0009;"),
     ("anim.push(t=>{rot.rotation.z=-t*.0008})","rot.userData.mill=1;anim.push(t=>{rot.rotation.z=-t*.0008})"),
     ("anim.push(t=>{const a=t*.00022;wh.rotation.z=a;","wh.userData.gond=gond;anim.push(t=>{const a=t*.00022;wh.rotation.z=a;"),
     ("const m=new THREE.Mesh(new THREE.CircleGeometry(.21,40),fm);","const m=new THREE.Mesh(new THREE.CircleGeometry(.21,40),fm);m.userData.clockFace=T.time;"),
     ("const fl=new THREE.Mesh(geo,mat(Pv.flag,{side:THREE.DoubleSide,roughness:.6}));","const fl=new THREE.Mesh(geo,mat(Pv.flag,{side:THREE.DoubleSide,roughness:.6}));fl.userData.flag=1;"),
     ("anim.push(t=>crowd.forEach(([p,ph])=>{p.position.y=","g.userData.crowd=crowd.map(c=>c[0]);anim.push(t=>crowd.forEach(([p,ph])=>{p.position.y="),
     ("anim.push(t=>puffs.forEach(([sp,o,dx,dz])=>{","g.userData.steam=[puffs[0][0],bx,bz];anim.push(t=>puffs.forEach(([sp,o,dx,dz])=>{"),
     # お寺の鐘: a 撞木 (a log hung by two ropes from the cross-beam beside the bell, its pull rope down to the visitor) and a visitor who rings it, standing by the pavilion
     ("bt.position.y=-.04;bg.add(bt)}",
      "bt.position.y=-.04;bg.add(bt);bg.userData.bell=1;\n"
      "          {const sk=new THREE.Group();sk.position.set(bx+.12,T6+.34,bz);g.add(sk);const wm=mat('#8a6a4a'),rm=mat('#d8c9a8'),rope=(a,b)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),d=Bv.clone().sub(A),m=new THREE.Mesh(new THREE.CylinderGeometry(.0022,.0022,d.length(),5),rm);m.position.copy(A).add(Bv).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());sk.add(m);return m};\n"
      "            const lg=new THREE.Mesh(new THREE.CylinderGeometry(.013,.013,.11,10).rotateZ(Math.PI/2),wm);lg.position.set(.003,-.12,0);lg.castShadow=true;sk.add(lg);rope([0,0,0],[-.045,-.12,0]);rope([0,0,0],[.05,-.12,0]);rope([.058,-.12,0],[.115,-.2,0]);\n"
      "            const rg=person(bx+.25,bz,'#8a6f5a',.8);rg.rotation.y=Math.PI;sk.userData.shumoku=1;sk.userData.ringer=rg;bg.userData.sk=sk}}")]


def edits(v):
    css = P['common.css'] + (P['v2.css'] if v == 2 else '') + (P['v4.css'] if v >= 4 else '') + (P['tap.css'] if v >= 5 else '') + (P['tap%d.css' % v] if v >= 7 else '')
    # 5 and 6: the cards' texts (one table, CARD in cards.js) and the tap handling, then the variant's own start; 7 = 6 with the game-style texts (cards7.js)
    # 8 = the tour of 3 with the cards (cards8.js, tap8.js)
    if v == 7:
        js = P['common.js'] + P['cards7.js'] + P['tap7.js'] + P['v6.js']
    elif v == 8:
        js = P['common.js'] + P['cards8.js'] + P['tap8.js'] + P['v8.js']
    elif v == 9:  # 9 = 8 with almost everything tappable (cards9.js after cards8.js, tap9.js)
        js = P['common.js'] + P['cards8.js'] + P['cards9.js'] + P['tap9.js'] + P['v8.js']
    elif v == 10:  # 10 = 9 with the landmarks' parts and the tap reactions (tap10.js, rx10.js)
        js = P['common.js'] + P['cards8.js'] + P['cards9.js'] + P['tap10.js'] + P['rx10.js'] + P['v8.js']
    elif v in (11, 12):  # 11 = 10 with the name tag on a thing that reacts (tap11.js); 12 = 11 with the book's 案B (rx12.js)
        js = P['common.js'] + P['cards8.js'] + P['cards9.js'] + P['tap11.js'] + P['rx%d.js' % (10 if v == 11 else 12)] + P['v8.js']
    else:
        js = P['common.js'] + (P['cards.js'] + P['tap.js'] if v >= 5 else '') + P['v%d.js' % v]
    if v >= 10:  # a landmark's point (the tour's stops, the chips) is its main thing's top too (aim10.js), once its group is drawn
        for a, b in (("const lmTop=c=>{", "const lmTop0=c=>{"),
                     ("return fixed([x0+S/2,Math.max(y,c.e*.3)+.03,z0+S/2])};",
                      "return fixed([x0+S/2,Math.max(y,c.e*.3)+.03,z0+S/2])};\n    const lmTop=c=>{const f0=lmTop0(c);let A=null;const f=()=>{if(!A){const g=lmGroup(c);if(g)A=aimMain(g)}return A?A():f0()};f.bb=()=>A?A.bb():null;return f};")):
            assert js.count(a) == 1, a[:60]
            js = js.replace(a, b)
    E = [
        # the bubbles' look, after the app's last rule
        (".octa svg{width:1.05em;height:1.05em;flex:none;margin-left:-.15em}\n</style>",
         ".octa svg{width:1.05em;height:1.05em;flex:none;margin-left:-.15em}\n" + css + "</style>"),
        # the layer and its behaviour, next to the app's other view handles
        ("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n",
         "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n" + js),
        # each frame, once the town is drawn: the bubbles follow their things
        ("im.style.visibility='hidden'}camera.position.copy(keep);syncUI()}",
         "im.style.visibility='hidden'}R3.co&&R3.co.place();camera.position.copy(keep);syncUI()}"),
        # a new town (or the opening screen again) clears them
        ("mk.hidden=false;mk.classList.remove('out');$('done').hidden=true;",
         "mk.hidden=false;mk.classList.remove('out');$('done').hidden=true;R3.co&&R3.co.stop();"),
        ("function reIntro(){mkTok++;", "function reIntro(){mkTok++;R3.co&&R3.co.stop();"),
        # the town is all there and 「できました」 lights up: the characters the making-of show named, for this town only
        ("dn.hidden=false;setTimeout(", "dn.hidden=false;R3.co&&R3.co.go(T,hits,lab,()=>tok===mkTok);setTimeout("),
    ]
    if v in (3, 8, 9, 10, 11, 12):  # the tour sets the view right after the controls, each frame
        E.append(("controls.update(dt*spinK*spinK*(3-2*spinK))}panTick();", "controls.update(dt*spinK*spinK*(3-2*spinK))}panTick();R3.co&&R3.co.tick();"))
    if v in (8, 9, 10, 11, 12):  # the height the view looks at, as a function the tour frames its landmark stops with
        E.append(("  function draw(t){\n",
                  "  /* when zoomed in, look at the town rather than the rock below it: the height the view looks at, for the eye's distance d and slant ph */\n"
                  "  const eyeY=(d,ph)=>THREE.MathUtils.lerp(.35,-N*.22*(1-THREE.MathUtils.smoothstep(ph,POLAR,controls.maxPolarAngle))+mtDY,Math.min(1,Math.max(0,(d-edgeD)/(controls.maxDistance-edgeD))));\n"
                  "  function draw(t){\n"))
        E.append(("    /* when zoomed in, look at the town rather than the rock below it */\n    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-edgeD)/(controls.maxDistance-edgeD))),lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),POLAR,controls.maxPolarAngle),ty=THREE.MathUtils.lerp(.35,-N*.22*(1-lo)+mtDY,f),dy=ty-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}",
                  "    {const dy=eyeY(camera.position.distanceTo(controls.target),controls.getPolarAngle())-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}"))
    if v in (9, 10, 11, 12):  # the flower each plot shows, from the builder; the train marked, so a tap on it out on the line finds it
        E.append((_FL8, _FL9))
        E.append(("tr=new THREE.Group();g.add(tr);", "tr=new THREE.Group();tr.userData.train=1;g.add(tr);"))
        # the things a tap finds by a mark: the signals at a crossroads, the yakatabune (built, and merged as a spectator boat), the launch barge, the river's fall over the island's edge (its sheet and lip)
        E.append(("g.rotation.y=Math.atan2(-hx,-hz);world.add(g);g.userData.rvStill=1;", "g.rotation.y=Math.atan2(-hx,-hz);world.add(g);g.userData.rvStill=1;g.userData.signal=1;"))
        E.append(("const mkYB=light=>{const yb=new THREE.Group();", "const mkYB=light=>{const yb=new THREE.Group();yb.userData.yakata=1;"))
        E.append(("const grp=FWmerge(yb);", "const grp=FWmerge(yb);grp.userData.yakata=1;"))
        E.append(("FWbarge=site=>{const P0=FWsel.get(site),grp=new THREE.Group();", "FWbarge=site=>{const P0=FWsel.get(site),grp=new THREE.Group();grp.userData.barge=1;"))
        E.append(("sh.position.set(cx,top-H/2+.01,ez+b*.03);world.add(sh);", "sh.position.set(cx,top-H/2+.01,ez+b*.03);world.add(sh);sh.userData.edgefall=1;"))
        E.append(("lp.position.set(cx,top-.03,ez-b*.01);world.add(lp)}", "lp.position.set(cx,top-.03,ez-b*.01);world.add(lp);lp.userData.edgefall=1}"))
    if v >= 10:
        E += E10
    return E


# the boats as the sea-sloop (sailboat) and rowing-boat (lakeboat) scripts rebuild them: the same mark, where those versions make the boat's group
ALT = {
    "g.position.set(x0,WY-.02,z0);g.rotation.y=Math.atan2(T.wind[1],-T.wind[0]);":
        ("const mkBoat=(hc,sc,set)=>{const g=new THREE.Group(),", "const mkBoat=(hc,sc,set)=>{const g=Object.assign(new THREE.Group(),{userData:{boat:1}}),"),
    "const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.userData.nosnow=1;":
        ("const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.rotation.order='YXZ';g.userData.nosnow=1;", "const g=new THREE.Group();g.position.set(x,wy,z);g.rotation.y=yaw;g.rotation.order='YXZ';g.userData.nosnow=1;g.userData.boat=1;"),
}


def apply(t, v):
    for a, b in edits(v):
        if a in ALT and t.count(a) == 0:
            a, b = ALT[a]
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:80]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--variant', type=int, choices=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    if a.check:
        for v in (a.variant,) if a.variant else (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
            for x, _ in edits(v):
                if x in ALT and t.count(x) == 0:
                    x = ALT[x][0]
                n = t.count(x)
                print('variant %d  %s  %r' % (v, 'ok ' if n == 1 else 'BAD x%d' % n, x[:60]))
                if n != 1:
                    sys.exit(1)
        print('check ok')
        return
    if not a.variant or not a.out:
        ap.error('--variant and -o are needed (or --check)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath(MAIN) or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write into the main app folder: ' + out)
    open(out, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
