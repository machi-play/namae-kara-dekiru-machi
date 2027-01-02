# Waterfall (上に池) → main: merge spec

Source page: `/home/user/proposals/waterfall2/index.html` (published artifact version noted in the hand-off).
Target: `/home/user/name-town/index.html` (main). Main line numbers drift, so every main location below is given as a search anchor (a literal string to grep), followed by the line it was on when this was written (2026-12-09).

The page is a fork of an older main with one large new block (the `L.wf` renderer) spliced in, plus a layout planner. The generated page is the reference. Its sources are in the scratchpad (`render.js` = the `L.wf` block, built by `p1.py` glare, `p2.py` + `sheet.js` + `tongue.js` fall, `p3.py` wet banks and slope fix). **Merge the page code, not the scratchpad scripts.**

Apply the steps in order. Each step is self-contained, with what to check after it.

---

## 1. Layout: the pond-and-fall plan (fixed parts)

| What | Page | Main |
|---|---|---|
| Variant switch | line 653 `const wfV=()=>window.__WV\|0;` | none. Add it next to the layout helpers |
| Planner | line 655 `function wfPlan(C,N,fall,V){` … (the whole function) | none. Add it after `wfV` |
| Hook in the layout | line 823 `const wf=fall&&wfV()?wfPlan(C,N,fall,wfV()):null;` and `wf` added to the layout's `return {N,C,all,…,fall,lms,wf}` | after the block starting `/* 滝: water falls from a high terrace onto the lawn below */` (main ~834); add `wf` to that function's return object |

Fixed parts: replace the page's panel globals with constants in main, or keep the same globals set once. Page line 4525:

```js
window.__WV=2;window.__FALL=1;window.__WATER=1;window.__BK=2;window.__ST=2;window.__GR=1;
```

| Global | Value | Meaning |
|---|---|---|
| `__WV` | 2 | 上に池 |
| `__FALL` | 1 | 滝1, the glassy sheet |
| `__WATER` | 1 | 池の水1 |
| `__BK` | 2 | 境界2, lawn to pale sand under the water |
| `__ST` | 2 | 石2 |
| `__GR` | 1 | 草1 |

Nothing else in main should read these. If main has no panel, hard-code them where the `L.wf` block reads them (`FL`, `WT`, `BK`, `ST`, `GR` at the top of the block, page ~1605).

## 2. Renderer: replace main's fall with the `L.wf` block

| What | Page | Main |
|---|---|---|
| Old fall, now only when there is no plan | line 1541 `if(L.fall&&!L.wf){` | anchor `    if(L.fall){const wf0=world.children.length;` (main ~1937). Change the condition to `if(L.fall&&!L.wf){` |
| New block | line 1554 `if(L.wf){const W=L.wf,{c,n,a,b}=L.fall,ICE=winter,…` through the end of the block, just before line 1861 `if(T.cv.has('fall')&&` | insert immediately after main's `if(L.fall&&!L.wf){…}` block |
| Edge fall over the island rim | line 1861 | anchor `if(T.cv.has('fall')&&!L.fall){` (main ~1949). Unchanged |

The block uses these helpers from the page's base. Check that each exists in main under the same name and signature, or bring it along:

- `WX`, `topY`, `capTone`, `capC`, `mat`, `MC`, `SPH`, `rng`, `box`, `world`, `anim`, `winter`, `night`, `T.seed`, `BGU` (BufferGeometryUtils)
- `TINT`, `mistT`, `ripT`, `ftex`, `sky`

`mistT`, `ripT`, `ftex` and `sky` are defined inside the block in the page. Verify before relying on that.

The block has these parts, in source order. Each part is marked in the page by the comment quoted below:

1. **Levels, notch, depth field**
   - `notchAt`, `wOf`, `dep`, `reach`, `const BNK=.05,WD=.035`
   - Page ~1576–1600.
2. **照り返し (glare)**, page ~1615.
   - Anchor `/* 照り返し (the panel's gl)`.
   - **Default 1 (弱い照り返し)**: `const GLV=window.__GLARE|0` with `__GLARE=1`. Hard-code `GLV=1` in main.
   - Level 1 is a `MeshPhysicalMaterial` with `roughness .35`, `specularIntensity .5` (×1.5 on ice) and `ior 1.33`, plus the sky fresnel.
3. **Ground meshes and water surface** (the terrain loop), page ~1640–1670. Contains steps 4 and 5.
4. **滝の質感 (fall texture)**: the shader and material, page 1749–1785.
   - Anchors `/* 滝の質感 (the panel's tx`, `const sheetMat=`, `const foamT=`.
   - **Default a**: `const TX=GL?window.__FTX|0:0` with `__FTX=1`. Hard-code `TX=1` in main.
   - Only the `uV<1.5` (a) branch of the shader is then live. The b and c branches can be dropped.
5. **Fall geometry**: `prof` (1786), `curtain` (1787), and the a/b/c branch `else if(GL){const rows=prof` (1794).

Panel defaults are page line 4538 `DEF={tx:1,gl:1}`. Main has no panel, so this line is not merged.

## 3. Crest tongue and lip stone (fixes the dark line at the pond mouth)

Page anchor `/* the crest, as over a garden weir` (~1802), inside `curtain`, for the main crest only (`CR=!fade&&Math.hypot(x-lip[0],z-lip[1])<.01`).

1. **One continuous upper surface**, laid out in rows:
   - **Pond rows:** 10 rows over 12 cm.
     - Height: 1.5 mm above the dipped pond, following the same curve.
     - Width narrows 1.3× → 1×.
     - Shader input `wf=(s, -(1-q), -(1-q)*.35)`. The negative values drive the fade-in, deep colour and converging streaks.
   - **Crest and fall rows:** the out-distance is `oU(d)` (horizontal at the crest, then the square root of the drop).
   - **Last row:** 1.2 cm below the lower water.
2. **Underside:** starts at the lip stone's front edge (out `LS=.016`, `TH=.024` under the pond) and falls on `Lo(t)`. Thickness `Tk` runs from 2.2 cm down to 0.9 cm.
3. **Two side faces** at ±0.76 of the width, joining the two surfaces.
4. **Lip stone** `/* the lip stone` (~1824):
   - Shape: box `ext=LS+.07` along the flow × `wd+.01` wide × .04 high, top at `top-TH`.
   - Material: colour `#7d5f48`, **roughness .7**.
   - Tagged `userData.ground=1`.
5. **Wet rock under the stone** `/* the wet face starts under the lip stone` (~1847): `wetRock(…, hy-WD-(TXE?.024:0), …)`.
   - This is the actual dark-line fix. Before it, the wet-rock plane's dry brown top edge stood at the water surface across the lip.
   - The wet face is `W2=wd/2+.03` wide for a/b/c, and its roughness is **.7** (it was .2).
6. **Drawdown** `/* a, b, c: the share of the drawdown` (~1641): `DRW()`. The pond vertices drop `.006*dq` (anchor `wp.push(x,ty-WD-.006*dq,z)`, ~1663) and the colour lightens toward `#9fd9dc`.
7. **Shader pond handling** in `sheet.js` (inside the step 4 shader): `pz=clamp(-vWf.y,0,1)`, the `if(pz>0.0){…}` colour and alpha block, `gz*=gz*(1.0-pz)`, and `*eA*(1.0-smoothstep(.4,1.0,pz))` on the final alpha.

## 4. Wet banks and meniscus (all water edges)

Page anchors (~1600, ~1640–1650):

1. **Ground material** `/* the ground's material: a per-vertex wetness`:
   - `gMat` is a `.clone()` of the cached `mat(...)`, so the cache is not shared.
   - Vertex attribute `wet` → `vWet = wet * smoothstep(.8,.96, objectNormal.y)` (**level ground only**).
   - Fragment: `roughnessFactor = mix(roughnessFactor, .72 /*.85 on ice*/, vWet)`.
2. **Bank colour** `else if(D<WD){const bw2`:
   - The thin dark painted line (`lineC … .72`) is replaced by a damp band `bw2=.03+.025*nz` wide in depth, fading up the bank.
   - `dampC #3f4a2e`, `frostC #f4f9fb` in winter.
   - Sand under the edge is darkened (`×.72`, fading over 3 cm of depth).
   - Underwater wetness is 0.
3. **Meniscus** `/* the meniscus`:
   - Water vertices carry `wD` (depth). The water shader draws a thin bright line where `vWD` reaches `WD`.
   - The water and ground grids are identical, so the line sits exactly on the intersection.
   - Brightness .95 by day, .45 at night, 1.0 on ice.

**For main's own rivers** (no sculpted banks):
- Anchor `/* river banks: dressed stone revetment` (main ~2220). The revetment is vertical stone at the cell edge, with a cap box `#8e877c`.
- The equivalent change: a damp strip on the revetment face just above the water line (darker, roughness ≥ .7) and a meniscus line on the river top along bank edges.
- River tops are per-cell planes merged into one mesh at the same height (anchor `[['sea',SEA,false,.86],['river',RIV,true,.74]]`, ~2146). There are **no internal tile seams**, so add nothing at tile joins.

## 5. Slope gloss fix (must go with step 4)

The defect: after the round-3 wet band, the sloped banks of the deepened pond and pool showed bright sun glare. The cause was the band's per-vertex roughness of .32 applied on steep faces, plus underwater wetness and the lip stone at roughness .14.

The fix, all included in steps 3 and 4 above:
- Wet sheen is only on near-level ground: `smoothstep(.8,.96,normal.y)`.
- Wet roughness is ≥ .72; underwater wetness is 0.
- Lip stone and wet rock roughness is .7.
- No other ground material changed. `gMat` is a clone, and the base roughness .85 is untouched.

Verification (page, 24 azimuths × 2 heights around the fall, "ground" = non-water opaque terrain, wet rock and lip stone):

| Build | Day: near-white px, max p99.9 | Dusk: clipped px, max p99.9 | Night: max p99.9 |
|---|---|---|---|
| v3 (before round 3) | 0, 223 | 0, 187 | – |
| round 3 (defect) | 1418 near-white (4 views), 245 | **8177 clipped**, 251 | – |
| fixed | 0, 223 | 0, 195 | 138 |

**Winter:** 0 clipped px and the same max p99.9 as v3 (239). There are about 20% more near-white px than v3 (2.44M vs 2.00M), but none are clipped. They are most likely the frost band's white colour rather than glare.

## 6. Main's own crest gap (if main keeps its simple fall anywhere, e.g. when there is no plan)

Main anchor `put(TR(new THREE.BoxGeometry(a?.5:.44,.012,a?.44:.5),x0+a*.25,hy+.006,z0+b*.25)` (~1939):
- The brook box ends exactly at the lip, with its top at `hy+.012`.
- The sheet plane `PlaneGeometry(.44,H+.02)` sits `.012` out (`fx+a*.012`), with its top at `hy+.01`.

The box's vertical end face and the terrace's top edge show in the 1.2 cm gap, which is the same dark line. Fix the geometry, not the colour:
1. Extend the brook box `.02` past the lip (centre `x0+a*.26`, length `.52` along the flow).
2. Add a rounded lip that joins the box top to the sheet top. Either use a quarter-cylinder of radius `.014` from `(lip, hy+.012)` curving down to the sheet plane, in the sheet's material, or move the sheet plane's top edge back to `fx+a*.004` and bend its top row over the box edge.
3. Start main's wet rock (if any) below the box, never at the water surface.

For the edge fall over the island rim (anchor `/* the lip where the water curls over the edge */`, ~1955):
- The half-cylinder `CylinderGeometry(.04,.04,w,…,0,Math.PI)` at `top-.03` must overlap the river top plane at `WY` and the sheet's top edge (`top-H/2+.01+H/2`).
- Check from the side and from above for a gap or the island's rim face showing between them. **Not rendered yet.**

## 7. Checks to re-run in main after merging

- Page errors 0.
- Two frames 250 ms apart at a frozen clock: diff 0 (no z-fighting).
- Streaks flow downward (optical flow positive).
- The sheet's top is above the upper water and its bottom ≥ 1.2 cm below the lower water.
- From 正面, 斜め45°, 真横, 上から and 低い目線: no dark line at the crest.
- The ground-glare sweep in step 5 shows 0 clipped px on non-water ground by day, at dusk and at night.
