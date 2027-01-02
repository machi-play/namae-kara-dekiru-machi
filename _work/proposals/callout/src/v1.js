    /* 1 吹き出しが順番に (picture-book annotations, museum diorama labels): a little after 「できました」, one bubble a character pops in beside its thing, one after
       another; they stay a few seconds and fade together. Any touch, wheel or key fades them at once; afterwards nothing is left on the stage */
    let run=false;
    const wipe=()=>{L.querySelectorAll('.cob').forEach(e=>e.remove());svg.innerHTML='';items=[];L.classList.remove('out')};
    const end=quick=>{if(!run)return;run=false;clear();L.classList.add('out');const t=setTimeout(wipe,reduce.matches?0:quick?260:650);tm.push(t)};
    function stop(){clear();run=false;wipe()}
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;const rm=reduce.matches,n=hits.length,gap=rm?0:Math.min(850,3400/n);
      later(()=>{items=list(T,hits,lab);run=true;items.forEach((it,i)=>later(()=>{it.el=bubble(it);it.show=1;if(!rm)it.el.classList.add('pop')},gap*i));later(()=>end(false),gap*(n-1)+(rm?6500:4600))},2400)}
    const quit=()=>end(true);fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    return {go,stop,place:()=>{if(items.length)lay(items)},list}})();
