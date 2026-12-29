const {makeTown,layout}=require('/home/user/proposals/trackends/work/lay_load.js')(process.argv[2]);
const K='一壱三朔斗彗月星陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直美奈子太郎滝湖鯨凪珠井雪冬虹七雨山川海花浜港岬丘野原森林谷里香前東西南北中上下大小田町村城宮島橋石岩松竹梅桃杉';
const out=[];let n0=0;
for(const a of ['駅'])for(const k of K)for(const m of ['01','02','03','04','05','06','07','08','09','10','11','12']){const n=a+k,b='2000-'+m+'-01';let T;try{T=makeTown('one',n,b)}catch(e){continue}if(T.A.lm.k!=='station')continue;n0++;const L=layout(T);
  L.all.forEach(c=>{const RL=c.o?.k==='lm'&&c.o.ref.rail;if(!RL||RL.seen2)return;RL.seen2=1;
   const s=[RL.neg,RL.pos].map(R=>R.end+':'+R.cells.map(q=>(q.t==='river'?'R':q.t==='sea'?'S':q.t[0])+(q.railW?'W':'')).join('')).join(' | ');
   if(/R(?!W)/.test(s))out.push(n+' '+b+' '+T.season+' '+s)})}
console.log(n0,out.length);console.log(out.slice(0,15).join('\n'))
