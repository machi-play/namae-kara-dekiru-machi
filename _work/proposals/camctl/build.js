const fs=require('fs');const D='/home/user/proposals/camctl/';
let h=fs.readFileSync(D+'orig.html','utf8');const cc=fs.readFileSync(D+'cc_module.js','utf8'),panel=fs.readFileSync(D+'panel.html','utf8');
const rep=(a,b)=>{const n=h.split(a).length-1;if(n!==1)throw new Error('hook x'+n+': '+a.slice(0,60));h=h.replace(a,()=>b)};
rep("const R3={ready:false,pending:null,build:null};","const R3={ready:false,pending:null,build:null};window.__R3=R3;");
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__cam=camera;window.__ctl=controls;");
rep("controls.addEventListener('start',()=>{zoomTo=null;cvs.style.cursor='grabbing'});controls.addEventListener('end',()=>{cvs.style.cursor=''});",
    "controls.addEventListener('start',()=>{zoomTo=null;cvs.style.cursor='grabbing'});controls.addEventListener('end',()=>{cvs.style.cursor=''});\n"+cc);
rep("controls.autoRotate=controls.autoRotate&&!reduce.matches;controls.update();","controls.autoRotate=controls.autoRotate&&!reduce.matches;controls.update();CC.tick();");
rep("<title>","<title>");
h=h.replace(/<title>[^<]*<\/title>/,'<title>まちの操作方法 比較</title><meta name="claude:search" content="名前からできるまちの3Dビューで、カメラ操作の案（指した所に寄る、タップで移動、2本指で移動、回すと端へ寄る）を切り替えて試せる比較ページ。上のボタンで案と大きなまちを選び、まちの端まで拡大して見られるかを確かめる。">');
rep("<body>\n","<body>\n"+panel+"\n");
fs.writeFileSync(D+'index.html',h);
rep("(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}","if(!window.__noRender)(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}");fs.writeFileSync(D+'test.html',h);console.log('ok',h.length);
