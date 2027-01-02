    /* 5 タップで説明 (a game's 名所紹介 / a museum's touch-screen map): a short tap or click on a thing of the town opens its card beside it — the title, the name's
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
      for(const k of ['birds','boats','flowers','fields','orchard','bamboo','forest','lake','traffic','banners','rainbow','stars','fireworks'])if(f.includes(k))return k==='orchard'&&T.lay.all.some(c=>c.o&&c.o.k==='orc'&&c.o.fc==='#e03131')?'apple':k;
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
      if(c.pond)return T.cv.has('lake')||T.fx.has('lake')?'lake':'pond';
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
