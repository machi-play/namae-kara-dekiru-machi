// gate's 30 towns (seed 7) + 都子が丘 -> jobs.json
let s=7;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};const K='一壱三朔斗彗月星陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直美奈子太郎滝湖鯨凪珠井雪冬虹七雨山川海花';const TIMES=['夕方','夜','朝','昼'];
const J=[];for(let t=0;t<30;t++){const two=R()<.25,n=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],m=1+Math.floor(R()*12),bd=`2000-${String(m).padStart(2,'0')}-01`,n2=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],time=TIMES[t%4];
 const o=two?{mode:'two',n2,b2:'2000-07-01'}:{};o.time=time;if(time==='夜')o.fx=['nocloud'];J.push({tag:'g'+t,n,b:bd,o})}
J.push({tag:'miyako',n:'都子',b:'2000-05-01',o:{}});require('fs').writeFileSync(process.argv[2],JSON.stringify(J));console.log(J.length)
