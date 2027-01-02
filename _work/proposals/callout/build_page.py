# builds the private test page (page/): index.html (cards #v0..#v12, default #v11, towns, desktop/phone frame, the frame strips) + one full copy of the app per card,
# made by fix_callout.py from the frozen copy index_orig.html (v0 = unchanged), with the same page-only hook in each. The app itself is never touched.
import hashlib, json, os, sys
D = '/home/user/proposals/callout/'
sys.path.insert(0, D)
import fix_callout as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()
def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};", "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};R3.dbg=()=>({camera,controls,world,THREE,N});")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("if(RV.first)RV.first=false;else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd}", "if(RV.first)RV.first=false;else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd*(window.__rvSpd||1)}")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t
os.makedirs(D + 'page', exist_ok=True)
for v in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
    t = ORIG if v == 0 else F.apply(ORIG, v)
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))
if os.path.exists(D + 'src/page.html'):
    CFG = json.load(open(D + 'src/page.json', encoding='utf-8'))
    open(D + 'page/index.html', 'w', encoding='utf-8').write(open(D + 'src/page.html', encoding='utf-8').read().replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
print('ok')
