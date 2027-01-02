    /* 4 名前の札からたどる (a picture encyclopedia's index and leader lines): the characters come onto the town's name card as small chips; tapping one draws a leader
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
