// node analyze.js m.json [verbose-name] : 空き地 (open lots joined edge to edge at one level, levels 1-2: lawn '.', lone trees 't', lot uses) per town
const fs=require('fs');const [F,V]=process.argv.slice(2);const T=JSON.parse(fs.readFileSync(F,'utf8'));const U='PKbshdGv';
let nBare=0,nTown=0,nPair=0,tot={};
for(const t of T){if(t.err){console.log('ERR',t.name,t.err);continue}const N=t.N,g=t.g,e=t.e,at=(i,j)=>i>=0&&j>=0&&i<N&&j<N?g[j][i]:null,E=(i,j)=>+e[j][i];
 const open=ch=>ch==='.'||U.includes(ch),seen=new Set(),P=[];
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){if(seen.has(i+','+j)||!open(at(i,j))||E(i,j)>2)continue;const S=[[i,j]];seen.add(i+','+j);for(let k=0;k<S.length;k++){const [a,b]=S[k];[[1,0],[-1,0],[0,1],[0,-1]].forEach(([x,y])=>{const u=a+x,v=b+y;if(!seen.has(u+','+v)&&open(at(u,v))&&E(u,v)===E(a,b)){seen.add(u+','+v);S.push([u,v])}})}
  const it=S.filter(([a,b])=>'Khv'.includes(at(a,b))).length+Math.round(S.filter(([a,b])=>at(a,b)==='G').length/4),lm=S.some(([a,b])=>{for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)if(at(a+x,b+y)==='M')return true;return false}),fr=S.filter(([a,b])=>[[1,0],[-1,0],[0,1],[0,-1]].some(([x,y])=>'#l'.includes(at(a+x,b+y)))).length;
  P.push({n:S.length,it,lm,fr,i:Math.min(...S.map(s=>s[0])),j:Math.min(...S.map(s=>s[1]))})}
 const bare=P.filter(p=>p.n>=10&&p.it===0),busy=P.filter(p=>p.it+(p.lm?1:0)>=2);
 S0=t.g.join('').split('');for(const c of U)tot[c]=(tot[c]||0)+S0.filter(x=>x===c).length;tot.l=(tot.l||0)+S0.filter(x=>x==='l').length;tot.H=(tot.H||0)+S0.filter(x=>x==='H'||x==='A').length;
 nTown++;if(bare.length)nBare++;if(bare.length&&busy.length)nPair++;
 console.log(t.name,t.b.slice(5,7),t.ter,t.lm,'N'+N,'bare:',bare.map(p=>p.n+'@'+p.i+','+p.j).join(' ')||'-','busy:',busy.map(p=>p.n+'('+p.it+(p.lm?'+lm':'')+')').join(' ')||'-');
 if(V&&t.name===V){g.forEach((r,j)=>console.log(r+'  '+e[j]))}}
console.log(JSON.stringify({towns:nTown,withBigBare:nBare,bareAndBusy:nPair,cells:tot}))
