<script>
{
const MK='<svg class="tmk" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#fbf3e6"/><path d="M2.25 22Q16 17 29.75 22A15 15 0 0 1 2.25 22Z" fill="#a8cb86"/><path d="M11 15.5h10V22H11z" fill="#fffaf2" stroke="#7a5a40" stroke-width="1.2" stroke-linejoin="round"/><path d="M9.3 16.2 16 9.6l6.7 6.6z" fill="#d8432b" stroke="#d8432b" stroke-width="1.2" stroke-linejoin="round"/><path d="M14.9 18.2h2.2V22h-2.2z" fill="#7a5a40"/></svg>';
const H=['名前からできる、世界に一つのまち',
 '名前からできる、世界に一つのまち',
 '<span class="tl1"><span class="tac">名前</span>からできる<span class="tcm">、</span></span><br class="tbr"><span class="tl2">世界に<span class="tac">一つのまち</span></span>',
 MK+'<span>名前からできる、世界に一つのまち</span>',
 '名前からできる、<span class="tul">世界に一つのまち</span>',
 '<span class="teb">名前からできる</span><span class="tbg">世界に一つのまち</span>'];
const h1=document.querySelector('header h1'),R=document.documentElement;
function apply(){const m=/^#v([0-5])(?:-([a-e]))?(?:-(p[0-3]))?$/.exec(location.hash)||[,'0','a'];const tv=m[1],sv=m[2]||'a',tp=m[3]||'p0';
 R.dataset.tv=tv;R.dataset.sv=sv;R.dataset.tp=tp;h1.innerHTML=H[tv];
 document.querySelectorAll('#cmp [data-tp]').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.tp===tp);b.disabled=tv!=='2'});
 document.querySelectorAll('#cmp [data-fit]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.fit===(R.dataset.fit||'new')));
 document.querySelectorAll('#cmp [data-tv]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tv===tv));
 document.querySelectorAll('#cmp [data-sv]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sv===sv))}
function go(tv,sv,tp){tp=tp||R.dataset.tp||'p0';const h='#v'+tv+(sv!=='a'||tp!=='p0'?'-'+sv:'')+(tp!=='p0'?'-'+tp:'');history.replaceState(null,'',h);apply()}
document.getElementById('cmp').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.tv)go(b.dataset.tv,R.dataset.sv);else if(b.dataset.sv)go(R.dataset.tv,b.dataset.sv);
 else if(b.dataset.tp)go(R.dataset.tv,R.dataset.sv,b.dataset.tp);
 else if(b.dataset.fit){R.dataset.fit=b.dataset.fit;window.__refit&&window.__refit();apply()}
 else if(b.id==='cmphide'){document.getElementById('cmp').hidden=true;document.getElementById('cmpshow').hidden=false}});
document.getElementById('cmpshow').addEventListener('click',()=>{document.getElementById('cmp').hidden=false;document.getElementById('cmpshow').hidden=true});
addEventListener('hashchange',apply);apply();
}
</script>
