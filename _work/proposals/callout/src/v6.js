    /* 6 = 1 + 5: the bubbles of 1 pop in one after another once, a little after 「できました」, and fade; the chips are on the name card from the start, and taps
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
