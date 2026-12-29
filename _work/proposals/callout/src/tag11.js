    /* 11: a tap on a thing that reacts shows only its name, in a small tag beside it, so its motion is seen whole; a tap on the tag, or a second tap on the thing, opens its card.
       The tag keeps beside the thing (right of it, else left, else under it) and fades after a few seconds */
    let tag=null;
    function tagOff(){if(!tag)return;const e=tag.el;tag=null;e.classList.remove('on');setTimeout(()=>e.remove(),450)}
    function tagOn(f,r){tagOff();const e=document.createElement('div');e.className='cotag';e.textContent=r.n;e.setAttribute('role','button');e.tabIndex=0;L.appendChild(e);
      const t={el:e,k:f.k,n:r.n,bb:r.bb,t0:performance.now()};tag=t;
      const op=ev=>{ev.stopPropagation();ev.preventDefault();if(tag!==t)return;tagOff();openCard(f.k,f.pt,null,!f.pt)};e.addEventListener('click',op);e.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' ')op(ev)});
      requestAnimationFrame(()=>e.classList.add('on'));tagPlace()}
    function tagPlace(){if(!tag)return;if(performance.now()-tag.t0>4500){tagOff();return}const b=tag.bb&&tag.bb(),R=b&&scrRect(b),e=tag.el,w=cvs.clientWidth,h=cvs.clientHeight;
      if(!R||R.r<0||R.l>w||R.b<0||R.t>h){e.style.visibility='hidden';return}const tw=e.offsetWidth,th=e.offsetHeight,G=8;/* clear of the buttons along the top and the bottom of the picture */const Y0=58,Y1=h-64;let x,y=Math.min(Y1-th,Math.max(Y0,R.t+(R.b-R.t)*.4-th/2));
      /* the side is chosen once, when the tag first shows, so it does not hop from side to side while the thing moves */
      const fr=R.r+G+tw<=w-6,fl=R.l-G-tw>=6;if(!tag.sd)tag.sd=fr?'r':fl?'l':'u';const sd=tag.sd==='r'&&(fr||!fl)||tag.sd==='l'&&!fl&&fr?'r':tag.sd==='u'?'u':'l';
      if(sd==='r')x=Math.min(R.r+G,w-6-tw);else if(sd==='l')x=Math.max(6,R.l-G-tw);else{x=Math.min(w-6-tw,Math.max(6,(R.l+R.r)/2-tw/2));y=R.b+G+th<=Y1?R.b+G:Math.max(Y0,R.t-G-th)}
      e.style.visibility='visible';e.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`}
