// Builds index.html = app_src.html (read-only snapshot of name-town/index.html) + the badge test layer in src/.
// usage: node build.js
const fs=require('fs'),path=require('path');const D=__dirname;
let h=fs.readFileSync(path.join(D,'app_src.html'),'utf8');
const css=fs.readFileSync(path.join(D,'src/test.css'),'utf8'),panel=fs.readFileSync(path.join(D,'src/panel.html'),'utf8'),js=fs.readFileSync(path.join(D,'src/test.js'),'utf8');
let n=0;const rep=(a,b)=>{const i=h.indexOf(a);if(i<0)throw new Error('MISSING: '+a.slice(0,80));if(h.indexOf(a,i+1)>=0)throw new Error('NOT UNIQUE: '+a.slice(0,80));h=h.slice(0,i)+b+h.slice(i+a.length);n++};
// page
rep('<title>','<title>【演出テスト】できましたバッジ（本番の流れ）｜');
rep('</head>','<style>\n'+css+'</style>\n</head>');
rep('<body>','<body>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="dbrough"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.4"/></filter></svg>');
rep('</header>\n','</header>\n'+panel);
rep('<i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>\n','<i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>\n  <div id="dbl" class="dbl" hidden aria-hidden="true"></div>\n');
rep('<script type="importmap">','<script>\n'+js+'</script>\n<script type="importmap">');
// DB hooks in the app (one line each)
rep("const reduce=matchMedia('(prefers-reduced-motion: reduce)');","const reduce=window.__rmq||matchMedia('(prefers-reduced-motion: reduce)');/* DB hook */");
rep("const nw=collect(T),nn=nw.lm.length+nw.fx.length,dn=$('done');","const nw=collect(T),nn=window.DB?DB.k(nw.lm.length+nw.fx.length):nw.lm.length+nw.fx.length,dn=$('done');/* DB hook */");
rep("const badge=()=>{if(tok!==mkTok)return;","const badge=()=>{if(tok!==mkTok)return;if(window.DB&&DB.show(T.name,nn,()=>tok===mkTok))return;/* DB hook */");
rep("mk.hidden=false;mk.classList.remove('out');$('done').hidden=true;","mk.hidden=false;mk.classList.remove('out');$('done').hidden=true;window.DB&&DB.clear();/* DB hook */");
rep("function reIntro(){mkTok++;","function reIntro(){mkTok++;window.DB&&DB.clear();/* DB hook */");
rep("const KEY='name-town-saved';","const KEY='name-town-saved-badgetest';/* DB hook: test storage */");
rep("const FKEY='name-town-found';","const FKEY='name-town-found-badgetest';/* DB hook: test storage */");
rep("renderSaved();setMode('one');","window.__app={go:()=>go(),R3};/* DB hook */renderSaved();setMode('one');");
fs.writeFileSync(path.join(D,'index.html'),h);console.log('index.html written,',n,'patches,',h.length,'bytes');
