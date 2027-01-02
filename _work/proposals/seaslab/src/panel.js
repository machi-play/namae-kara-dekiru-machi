/* ---- [sea] test page panel: the card (the proposal applied), a seaside town, a season and a time of day ---- */
{const CF=window.__SEACFG,cur=(location.hash||'#v0').slice(1),K='seaPg';let st={};try{st=JSON.parse(sessionStorage.getItem(K)||'{}')}catch(e){}
 const card=CF.cards.find(c=>c[0]===cur)||CF.cards[0],dflt={v1:['海','冬','昼'],v2:['海','冬','昼'],v3:['海','夏','昼'],v4:['海','夏','夕方'],v5:['凪','夏','夕方'],v6:['凪','夏','夕方']}[cur]||['海','夏','昼'];
 const S={n:st.n||dflt[0],s:st.s||dflt[1],t:st.t||dflt[2]},save=()=>{try{sessionStorage.setItem(K,JSON.stringify(S))}catch(e){}};
 const P=document.createElement('div');P.id='seaP';const b=(k,v,l,on)=>`<button type="button" data-${k}="${esc(v)}" aria-pressed="${on}">${l}</button>`;
 P.innerHTML=`<div class="cards">${CF.cards.map(c=>`<button type="button" class="card" data-c="${c[0]}" aria-pressed="${c[0]===cur}">${c[1]?`<small>${esc(c[1])}</small>`:''}<b>${esc(c[2])}</b><span>${esc(c[3])}</span>${c[4]?`<i>${esc(c[4])}</i>`:''}</button>`).join('')}</div>`
  +`<div class="row">${CF.towns.map(([q,l])=>b('n',q,esc(l),q===S.n)).join('')}<span class="sep"></span>${CF.seas.map(([q])=>b('s',q,q,q===S.s)).join('')}<span class="sep"></span>${CF.times.map(q=>b('t',q,q,q===S.t)).join('')}</div>`;
 $('fig').before(P);
 const go=()=>{const sd=CF.seas.find(x=>x[0]===S.s);$('n1').value=S.n;$('b1').value=sd?sd[1]:'2000-07-10';window.__pgS=S.s;window.__pgT=S.t;build();setTimeout(()=>P.scrollIntoView({block:'start'}),400)};
 P.addEventListener('click',e=>{const x=e.target.closest('button');if(!x)return;
   if(x.dataset.c){save();if(x.dataset.c!==cur){location.hash=x.dataset.c;location.reload()}return}
   for(const k of ['n','s','t'])if(k in x.dataset){S[k]=x.dataset[k];P.querySelectorAll(`button[data-${k}]`).forEach(y=>y.setAttribute('aria-pressed',y===x?'true':'false'))}save();go()});
 const wait=()=>{if(R3.ready)go();else setTimeout(wait,100)};wait()}
