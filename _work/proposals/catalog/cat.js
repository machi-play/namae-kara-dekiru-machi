/* ---- catalog: every element, one tap builds a town that has it and cuts to it ---- */
{const SEC=CAT_SECS,IT=CAT_ITEMS,TAU2=Math.PI*2,deg=Math.PI/180;
 const cellXYZ=(c,N)=>({x:c.i-N/2+.5,y:isW(c)?.2:c.e*.3,z:c.j-N/2+.5});
 /* a focus spec to the camera's pose: target point, azimuth (from +z, about y), elevation and distance */
 const focus=f=>!f?null:f.sky?()=>({sky:1,k:f.k??.8,el:(f.el??14)*deg,dy:f.dy??.12}):(T,lms,world,N)=>{let p=null,face=0,S=2;window.__catMiss='MISS';const L=T.lay,C=L.C;
   if(f.lm){const e=lms.find(l=>l[0]===f.lm);if(!e)return null;p={x:e[1],y:e[2],z:e[3]};face=e[4];S=e[5]}
   else if(f.cell){const ok=new Function('c','T','return '+f.cell),fb=f.cell==='c.fld'&&!L.all.some(c=>c.fld),cs=L.all.filter(c=>fb?c.flw:ok(c,T));/* a flower that no longer grows as a field (庭先のひまわり, バラ園, ...): the middle one of the lots that have it */if(!cs.length)return null;
     /* the middle one of the matching cells (closest to their centroid) */const m=cs.reduce((a,c)=>({i:a.i+c.i/cs.length,j:a.j+c.j/cs.length}),{i:0,j:0});const c=cs.reduce((a,c)=>Math.hypot(c.i-m.i,c.j-m.j)<Math.hypot(a.i-m.i,a.j-m.j)?c:a);p=cellXYZ(c,N);
     if(f.group&&!fb){p.x=m.i-N/2+.5;p.z=m.j-N/2+.5}
     /* street: look from the street side (the nearest road next to it) */if(f.street){const r=[[1,0],[-1,0],[0,1],[0,-1]].find(([a,b])=>{const q=C[c.i+a]?.[c.j+b];return q&&(q.t==='road'||q.t==='plaza')});if(r)face=Math.atan2(r[0],r[1])}}
   else if(f.obj){const ok=new Function('o','return '+f.obj);let hit=null;world.traverse(o=>{if(!hit&&ok(o))hit=o});if(!hit)return null;world.updateMatrixWorld(true);const v=new hit.position.constructor();hit.getWorldPosition(v);world.worldToLocal(v);p={x:v.x,y:v.y,z:v.z}}
   else if(f.at)p={x:f.at[0],y:f.at[1],z:f.at[2]};
   if(!p)return null;p.y+=f.dy||0;window.__catMiss='';
   return {...p,az:(f.abs?0:face)+(f.az??35)*deg,el:(f.el??32)*deg,d:f.d??(f.lm?S*2.1:4)}};
 const toc=document.getElementById('toc'),secs=document.getElementById('secs');
 toc.innerHTML=SEC.map(s=>`<li><a href="#s-${s.k}">${esc(s.n)}</a></li>`).join('')+'<li><a href="#s-cvar">カードの文が変わるもの</a></li>';
 secs.innerHTML=SEC.map(s=>{const its=IT.filter(i=>i.g===s.k);return `<div class="sec" id="s-${s.k}"><h2>${esc(s.n)}<small>${its.length}</small></h2>${s.note?`<p class="note">${esc(s.note)}</p>`:''}<div class="cards">${its.map(i=>`<button type="button" data-i="${IT.indexOf(i)}" aria-pressed="false"><b>${esc(i.n)}</b><span>${esc(i.c||'')}</span>${CAT_TAP[i.n]?'<em>タップで動く</em>':''}</button>`).join('')}</div></div>`}).join('');
 let cur=null;const ST={s:'',t:''},bar=document.getElementById('stbar');
 bar.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.id==='cmake')return;const key='s' in b.dataset?'s':'t';ST[key]=b.dataset[key];b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));if(window.__catK!=null)show(window.__catK)});

 /* a card's town, made new with its layout: a layout is used for one build only (building counts off each landmark's lot cells on it, so a second build from it would leave the landmarks out) */
 const mkTown=it=>{const o=it.o||{};
   const bd='2000-'+String(it.m||5).padStart(2,'0')+'-01';town=it.q2?makeTown('two',it.q,bd,it.q2,'2000-07-01'):makeTown('one',it.q,bd);window.__catMiss='';
   if(o.ter)town.ter=o.ter;if(o.season)town.season=o.season;if(o.time)town.time=o.time;if(ST.s)town.season=ST.s;if(ST.t)town.time=ST.t;/* the bar above the list: a season and a time for every card */(o.fx||[]).forEach(f=>town.fx.add(f));(o.nofx||[]).forEach(f=>town.fx.delete(f));(o.cv||[]).forEach(f=>town.cv.add(f));
   if(o.lm){const e=[...LM,...LMX].find(l=>l.k===o.lm);town.A={...town.A,lm:e}}if('lm2' in o)town.lm2=o.lm2?[...LM,...LMX].find(l=>l.k===o.lm2):null;if('flk' in o)town.flk=o.flk;
   town.lay=layout(town);apply(town);return town};
 const show=k=>{const it=IT[k];if(!it||!R3.cat)return;mkTown(it);R3.cat(town,focus(it.f));
   /* the app's own cards and tap reactions for this town (no tour: the view stays where the card set it) */{const lab=labFor(town),sn=new Set(),hits=(town.hitsShow||town.hits||[]).filter(h=>{if(lab(h)===null)return false;const q=h.src+'|'+lab(h);return !sn.has(q)&&sn.add(q)}).slice(0,8);R3.co.stop();R3.co.tgo(town,hits,lab)}
   $('tn').textContent=it.n;$('ts').textContent=it.c||'';$('tk').textContent=(k+1)+' / '+IT.length;{const t=CAT_TAP[it.n],e=$('ta');e.hidden=!t;e.textContent=t?'タップすると：'+t:''}
   /* this element's card, where its text changes with the town: the lines and when each is shown */{const ck=it.n==='ふれあい牧場'?'farm':it.f&&it.f.lm||CAT_CARD[it.n],rs=CAT_CVAR[ck],e=$('tv');e.hidden=!rs;
     e.innerHTML=rs?`<h3>この要素のカードは、まちによって文が変わります<small>${rs.filter(r=>r[0]).length}とおり</small></h3><ul>${rs.map(r=>`<li><b${r[0]?'':' class="cva"'}>${esc(r[0]||'いつも')}</b>${esc(r[1])}</li>`).join('')}</ul>`:''}
   if(cur)cur.setAttribute('aria-pressed','false');cur=secs.querySelector(`button[data-i="${k}"]`);cur.setAttribute('aria-pressed','true');window.__catK=k};
 window.__catShow=show;window.CAT_ITEMS_N=IT.length;window.CAT_ITEMS_ALL=IT;
 /* a card in the list: show it and bring the 3D view back on screen; 前 / 次 under the view step through every card in order */
 const toFig=()=>{const f=$('fig'),r=f.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.4)f.scrollIntoView({behavior:reduce.matches?'auto':'smooth',block:'start'})};
 secs.addEventListener('click',e=>{const b=e.target.closest('button[data-i]');if(b){show(+b.dataset.i);toFig()}});
 const step=d=>{const n=IT.length;show(((window.__catK??0)+d+n)%n);toFig()};$('cprev').addEventListener('click',()=>step(-1));$('cnext').addEventListener('click',()=>step(1));
 /* the making of the card on show: its town is made and built again and let down as in the app, with the view kept on the card's element; at the end the card is shown afresh (its taps and cards back) */
 $('cmake').addEventListener('click',()=>{const k=window.__catK;if(k==null||!R3.make)return;const it=IT[k],T=mkTown(it);R3.co.stop();toFig();R3.make(T,()=>town===T,()=>{R3.catFrame(T,focus(it.f));R3.reveal(()=>{if(town===T)show(k)})})});
 const first=()=>{if(R3.ready&&R3.cat)show(0);else setTimeout(first,50)};first()}
