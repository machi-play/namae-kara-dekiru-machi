#!/usr/bin/env python3
"""[safari] 「名前からできるまち」を Safari / iOS Safari で安全にする。Chromium での見た目は1ピクセルも変えない（REPORT.md に証明）。
usage:
  fix_safari.py --check [--src FILE]                       anchors only (every old string must occur exactly once); writes nothing
  fix_safari.py [--part P[,P...]|--variant N] [--src FILE] -o OUT
parts (each can be merged alone; 'old' brings 'im' with it):
  im    3D が読めない端末（import map の無い iOS 16.3 以前 / WebGL が無い端末）: 終わらない「つくっています」の代わりに、#load に短いお知らせを出す
  old   スクリプト自体が動かない古い端末（iOS 13 以前）: 画面を覆ったままになるオープニングを外して、同じお知らせを出す
  dark  light-dark() の無い Safari 17.4 以前（iOS 16.4〜17.4）: 同じ色を @supports の代替で出す（押したボタン・カードの地・線・題字の色が消えるのを防ぐ）
  zoom  iPhone/iPad だけ: 14px の「誕生月」選択欄をタップしたときの自動ズームを止める（ピンチで拡大はそのまま）
  vram  GPU メモリ: 合成用バッファの無駄な2枚目をやめる／雪の高さマップを1チャンネルに／使わない町で雪・夜の光用バッファを返す／作り直しのたびに残るインスタンス行列と海岸マップを返す
  ctx   WebGL が奪われて戻ったとき（iOS のタブ切り替え・メモリ不足）: 雪の高さマップを描き直す。戻らなければ「ページを開き直して」と出す
--variant 0 = unchanged (現在), --variant 1 = all parts."""
import argparse, sys

MSG_OLD = 'お使いのブラウザでは3Dのまちを表示できません。iOSやブラウザを最新にしてください。'

PARTS = {
 'im': [
  # CSS: while 3D can't run, the stage shows only its message (no demo, no curtain, no buttons over an empty stage)
  ('.fig.pre .rot,.fig.pre .sign{display:none}',
   '.fig.pre .rot,.fig.pre .sign{display:none}\n'
   '/* [safari] no 3D on this browser (no import maps before iOS 16.4, or no WebGL): the stage shows only its message, in place of the demo and the endless 「つくっています」 */.fig.no3d>:not(.load){display:none!important}'),
  ("  catch(e){$('load').textContent='3D表示の読み込みに失敗しました。通信状況を確かめて、ページを開き直してください。';return}",
   "  catch(e){/* [safari] without import maps (iOS 16.3 and older) 'three' can never load: say so plainly, not 'check your connection' */"
   "$('load').textContent=HTMLScriptElement.supports?.('importmap')?'3D表示の読み込みに失敗しました。通信状況を確かめて、ページを開き直してください。':'" + MSG_OLD + "';$('fig').classList.add('no3d');return}"),
  ("  catch(e){$('load').textContent='この端末では3D表示（WebGL）が使えないため、まちを描けません。';return}",
   "  catch(e){$('load').textContent='この端末では3D表示（WebGL）が使えないため、まちを描けません。';$('fig').classList.add('no3d');return}"),
 ],
 'old': [
  ('<script type="module">\n{\n', '<script type="module">\n{window.ntJS=1;/* [safari] the script ran (checked at the end of the page) */\n'),
  ('</body>',
   "<script>/* [safari] a browser too old for the page's script (iOS 13 and older) never takes the opening away: take it away, and say why there is no town */"
   "addEventListener('load',function(){if(window.ntJS)return;var o=document.getElementById('opw');if(o)o.parentNode.removeChild(o);"
   "document.getElementById('fig').className+=' no3d';document.getElementById('load').textContent='" + MSG_OLD + "'})</script>\n</body>"),
 ],
 'dark': [
  ('#gonote.warn{color:light-dark(#b23a1c,#ff8a6e);font-weight:600}',
   '#gonote.warn{color:light-dark(#b23a1c,#ff8a6e);font-weight:600}\n'
   '/* [safari] light-dark() needs Safari 17.5: before that every colour above that uses it is dropped (the pressed 「ひとりのまち」 button, the cards, the lines, the title\'s accent). The same colours, by the system\'s light or dark setting */\n'
   '@supports not (color:light-dark(#000,#fff)){:root{--bg:#ffffff;--ink:#26231e;--mute:#6b6459;--line:#e8e3da;--panel:#faf7f2}h1 .tac{color:#c8452b}#gonote.warn{color:#b23a1c}\n'
   '  @media (prefers-color-scheme:dark){:root{--bg:#161511;--ink:#f1ede6;--mute:#b3ab9e;--line:#34302a;--panel:#1e1c18}h1 .tac{color:#ff7a5c}#gonote.warn{color:#ff8a6e}}}'),
 ],
 'zoom': [
  ('<meta name="viewport" content="width=device-width,initial-scale=1">',
   '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
   "<script>/* [safari] iPhone/iPad zoom the page into a form field under 16px when it is tapped (the 14px month menus) and stay zoomed; maximum-scale stops that there, and iOS still lets the user pinch-zoom */"
   "if(/iP(hone|ad|od)/.test(navigator.platform)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)document.querySelector('meta[name=viewport]').content+=',maximum-scale=1'</script>"),
 ],
 'vram': [
  # the snow height map keeps one number per texel (vY+50 in red): one half-float channel holds exactly the same value as four
  ('snowRT=new THREE.WebGLRenderTarget(2048,2048,{type:THREE.HalfFloatType,',
   'snowRT=new THREE.WebGLRenderTarget(2048,2048,{type:THREE.HalfFloatType,format:THREE.RedFormat,'),
  # a town without snow gives the height map's memory back (it is made again, lazily, by the next snowy town)
  ('function applySnow(on,top){SNOWU.uSnA.value=on?1:0;if(!on)return;',
   'function applySnow(on,top){SNOWU.uSnA.value=on?1:0;if(!on){/* [safari] no snow: its height map\'s memory goes back */if(snowRT){snowRT.dispose();SNOWU.uSnT.value=null}return}'),
  # the output pass draws to the screen: swapping after it only made the next frame render into the second buffer, so both were kept
  ('composer.addPass(new PP[3].OutputPass());}',
   '/* [safari] the last pass draws to the screen; with no swap after it the scene is always drawn into the same buffer and the second one is never made */const op=new PP[3].OutputPass();op.needsSwap=false;composer.addPass(op);}'),
  # a town without the glow (day) gives the composer's and the glow's buffers back; they are made again by the next evening or night town
  ('bloom.enabled=lit;',
   'bloom.enabled=lit;if(!lit)/* [safari] no glow in this town: its buffers\' memory goes back */[composer.renderTarget1,composer.renderTarget2,bloom.renderTargetBright,...bloom.renderTargetsHorizontal,...bloom.renderTargetsVertical].forEach(t=>t.dispose());'),
  # rebuilding: an instanced mesh's own matrices and the shore map were never given back
  ('if(world){scene.remove(world);world.traverse(o=>{if(o.userData.keep)return;',
   'if(world){scene.remove(world);world.traverse(o=>{/* [safari] an instanced mesh\'s own matrices go back (its shared model geometry stays) */if(o.isInstancedMesh)o.dispose();if(o.userData.keep)return;'),
  ('const tx=new THREE.DataTexture(hf,S,S,THREE.RGBAFormat,THREE.HalfFloatType);',
   '/* [safari] the previous town\'s shore map goes back */R3.sdf?.dispose();const tx=R3.sdf=new THREE.DataTexture(hf,S,S,THREE.RGBAFormat,THREE.HalfFloatType);'),
 ],
 'ctx': [
  ('    snowCam.left=-H;snowCam.right=H;',
   '    /* [safari] kept, so the height map can be drawn again after the 3D drawing was taken away and given back */R3.snowDraw=()=>{snowCam.left=-H;snowCam.right=H;'),
  ('SNOWU.uSnT.value=snowRT.texture;SNOWU.uSnB.value=new THREE.Vector4(-H,H,2*H,2*H)}',
   'SNOWU.uSnT.value=snowRT.texture;SNOWU.uSnB.value=new THREE.Vector4(-H,H,2*H,2*H)};R3.snowDraw()}'),
  ('  function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;',
   '  function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;if(snowAgain&&!RV&&!PRE){snowAgain=false;if(SNOWU.uSnA.value)R3.snowDraw()}'),
  ('  R3.spin=v=>{controls.autoRotate=v};',
   '  /* [safari] iOS takes the 3D drawing away (WebGL context lost) when the tab goes to the background or memory runs short. three.js asks for it back and uploads everything again,\n'
   '     but the snow\'s height map was drawn only once, at the build: it is drawn again at the next frame (not while the town is dropping in). If the drawing never comes back, say so */\n'
   "  let snowAgain=false;{let lostT=0;cvs.addEventListener('webglcontextlost',()=>{clearTimeout(lostT);lostT=setTimeout(()=>{if(renderer.getContext().isContextLost()){$('load').textContent='3D表示が止まりました。ページを開き直してください。';$('load').hidden=false}},5000)});\n"
   "    cvs.addEventListener('webglcontextrestored',()=>{clearTimeout(lostT);$('load').hidden=true;snowAgain=true})}\n"
   '  R3.spin=v=>{controls.autoRotate=v};'),
 ],
}
ORDER = ['im', 'old', 'dark', 'zoom', 'vram', 'ctx']

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('--part', default=None)
    ap.add_argument('--variant', type=int, default=None)
    ap.add_argument('-o')
    a = ap.parse_args()
    s = open(a.src, encoding='utf8').read()
    if a.check:
        bad = 0
        for p in ORDER:
            for o, _ in PARTS[p]:
                c = s.count(o); print(f'{p:5} {c}x {o[:70]!r}'); bad |= c != 1
        t = s
        for p in ORDER:
            for o, n in PARTS[p]:
                if t.count(o) != 1: bad = 1; print(f'{p}: anchor not exactly once after the earlier parts: {o[:60]!r}')
                t = t.replace(o, n)
        print('all parts together:', 'ok' if not bad else 'FAIL')
        sys.exit('anchor mismatch' if bad else 0)
    if a.variant is not None and a.part is not None: sys.exit('give --part or --variant, not both')
    parts = [] if a.variant == 0 else ORDER[:] if (a.variant == 1 or a.part in (None, 'all')) else a.part.split(',')
    if 'old' in parts and 'im' not in parts: parts.insert(0, 'im')
    for p in parts:
        if p not in PARTS: sys.exit('unknown part ' + p)
    for p in [q for q in ORDER if q in parts]:
        for o, n in PARTS[p]:
            c = s.count(o)
            if c != 1: sys.exit(f'[{p}] anchor found {c}x: {o[:70]!r}')
            s = s.replace(o, n)
    if not a.o: sys.exit('give -o OUT (main is written only by the merge step)')
    if a.o == '/home/user/name-town/index.html': sys.exit('refusing to write main')
    open(a.o, 'w', encoding='utf8').write(s); print('wrote', a.o, 'parts:', ','.join(q for q in ORDER if q in parts) or '(none)')

if __name__ == '__main__':
    main()
