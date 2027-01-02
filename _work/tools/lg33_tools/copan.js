// node copan.js dir lines(comma) out.json : coplanar same-facing pairs touching hot lines, for every dumped job in dir; deletes .bin after
const run=require('/tmp/claude-0/s/053378638906/scratchpad/pen_all/tools/coplanar.js');const fs=require('fs');
const [dir,lines,out]=process.argv.slice(2);const L=lines.split(',').map(Number);const res=fs.existsSync(out)?JSON.parse(fs.readFileSync(out)):{};
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.bin'))){const tag=f.slice(0,-4);if(res[tag]||!fs.existsSync(dir+'/'+tag+'.json'))continue;try{res[tag]=run(dir+'/'+tag,L)}catch(e){res[tag]={err:e.message}}fs.unlinkSync(dir+'/'+f);fs.writeFileSync(out,JSON.stringify(res))}
console.log(Object.keys(res).length);
