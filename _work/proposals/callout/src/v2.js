    /* 2 小さなピン (map pins, a sightseeing map's numbered pins): a small round pin with the character stays on each thing; pointing at it (hover) or tapping it opens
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
