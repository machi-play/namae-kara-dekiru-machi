# Person cards: where people are made, and a proposed split

Source: `/home/user/name-town/index.html` (8850 lines). Investigation only; nothing in the app was changed.

## 1. How a tap on a person resolves today

- `userData.person=1` is set by four figure builders only:
  - L2865 `seat()` builds the rower in a lake boat.
  - L4107 `sitter()` builds a seated figure in landmark2 and also sets `userData.sit=1`.
  - L4110 `person()` builds a standing figure in landmark2. `staff()` at L4118 wraps it and adds `userData.staff=1`.
  - L6507 is a local `person()` used only by the hall (市役所).
- L8151 `cellKind()`: if any ancestor of the hit mesh has `userData.person`, it returns `'person'`. This runs **before** the landmark check at L8156, so **a tap on any person inside a landmark (temple, zoo, onsen, station, …) opens 「まちの人」, not the landmark card.** The landmark card opens only when the tap misses the person.
- L8060–8061 `hitAt()`: when a tap lands on road, traffic or lawn, the code looks for a person or car within 12 px and turns the hit into `'person'`.
- Other places that read the key or the flag:
  - L8095 aim regex `/^(tree|snow|forest|bench|lamp|person|flowers)$/`
  - L8073 and L8127, which use `userData.person` to decide what moves
  - L8410 `rxLm`: a tap on a stage crowd member makes the whole crowd jump (labelled 野外ステージ), but the card is still 「まちの人」
  - L8398 temple: the ringer is stored as `sk.userData.ringer` for the bell reaction
- **No person walks along the streets or sidewalks.** I found no walkers, pedestrians or crosswalk crowds; the traffic code at L7270–7420 has pedestrian signals only, with no people. Every person is inside a landmark lot, apart from the lake rowers. That means "ordinary adult walking on the street" has no exact site today. The nearest matches are people strolling on plazas, listed below.
- None of the figures look like children. They have no school bags, hats or uniforms. The only extra props are construction helmets and the clothing that `staff()` adds. "Child" can only be read from a figure being smaller than the others in the **same** landmark. The base scale differs from landmark to landmark (at the station `.75` is 1.7 m, per L5644), so a single global `sc` threshold would not work.

## 2. Inventory of creation sites

Abbreviations: A = adult, K? = possibly a child (smaller than its neighbours), mv = moves.

| Line | Landmark (branch) | Who / what | sc | Adult/child | Moves | Count |
|---|---|---|---|---|---|---|
| 2883 (`seat` L2865) | Lake 湖 (big pond, `T.cv.has('lake')`, not winter), `rowBoat` L2878/2914 | Rower on the middle thwart, arms on the oars | .8 | A | yes, rows round the lake | 2 (moored boats have no rower) |
| 4223 | stage 野外ステージ | Band of 3 standing on the stage deck (instruments next to them) | 1 | A | no | 3 |
| 4240 | stage | Audience standing in front of the stage, bobbing to the beat (`g.userData.crowd`) | .85 | A | yes (bob; jump on tap) | ~46 (largest group) |
| 4258 | stage | Food-stall vendor, `staff()` with apron and cap/knit hat, cooking arm | .95 | A | arm anim | 1 |
| 4387 | tower 展望タワー | Two visitors on the plaza by the benches | .8 | A | no | 2 |
| 4467 | lookout 展望台 | One visitor on the paving | .8 | A | no | 1 |
| 4520 | fountain 噴水広場 | "a few strollers" on the stone rings | 1, 1, .8 | A, A, K? (.8) | no | 3 |
| 4655 | heart ハートの庭 | People sitting on the two benches (`sitter`; a red/blue pair on one bench, one person on the other) | sc of garden | A | no | 3 |
| 4657 | heart | "people strolling on the walk" | .68–.74 | A (the .68 pink one is only slightly smaller) | no | 6 |
| 4762 | castle お城 | Two visitors on the footpath, facing the castle | .85 | A | no | 2 |
| 5036 | zoo + `small` = ふれあい牧場 (farm, card `farm`) | Visitors among the paddocks | 1, .8, 1 | A, K?, A | no | 3 |
| 5204 | zoo 動物園 | Visitors along the paths | .9 ×4, .7 ×2 | A ×4, K? ×2 | no | 6 |
| 5306 | temple お寺 | Bell ringer (鐘つき) beside the bell pavilion; swings with the bell when tapped | .8 | A | on tap | 1 |
| 5317 | temple | Visitors (参拝客) on the precinct, in muted colours | .8, .75, .75 | A | no | 3 |
| 5550 (`wait` L5546) | station 駅 | Person waiting at the bus stop on the forecourt (only when the forecourt has a road row; the L5560 copy is in a disabled `if(sq&&false)` branch) | .75 | A | no | 0–1 |
| 5736 (first part) | station | Travellers waiting on the platform deck | .75 | A | no | 2 |
| 5736 (end) | station | Two people on the forecourt in front of the station | .8, .75 | A | no | 2 |
| 6060 | arcade 商店街 | Shopkeepers `staff()`: 八百屋 green apron, 魚屋 rubber apron/boots/headband, 花屋 canvas apron, dressed by the season | .75 | A | slow sway | one per open shop (~2–4) |
| 6075 | arcade | Shoppers down the middle of the lane | .72 | A | no | 7 |
| 6101 | onsen 温泉街 | Bathers sitting in the open-air rock bath (body is skin colour, legs hidden = in the water) | .8 | A | no | 2 |
| 6110 | onsen | People sitting on the rim of the footbath (足湯), feet in the water | .8 | A | no | 2 |
| 6112 | onsen | Two people strolling on the setts (the onsen street) | 1, .9 | A | no | 2 |
| 6162 | library 図書館 | A reader sitting on the round bench under the shade tree | .8 | A | no | 1 |
| 6175 | library | Two visitors in the forecourt | .8 | A | no | 2 |
| 6320 | newtown 新しいビルの工事 | Construction workers in orange with yellow helmets (`CV.men`, one on the slab) | .75 | A | no | 2 |
| 6360 | newtown | Two more workers (orange, yellow helmets) by the hoarding | .75 | A | no | 2 |
| 6620 (local `person` L6507) | hall 市役所 | Four people on the forecourt plaza and the entrance walk | .78–.8 | A | no | 4 |

Landmarks with **no** people: park (despite the 子どもが遊ぶ公園 meaning at L464), school, stadium, hospital, clock, mill, wheel, light, torii, and all other `landmark()` (non-landmark2) branches. Note: `seat()` at L1268 is an unrelated flower helper.

How often each group appears: a town has only one or two landmarks, chosen from the name. Any one group shows up only when its landmark is present. The stage crowd is by far the most numerous.

## 3. Proposed card kinds (12 plus the default)

The mechanism: tag each figure at creation, e.g. `p.userData.pk='kid'`. A small helper `pk=(p,k)=>(p.userData.pk=k,p)` keeps the call sites short.

| Key | Title | Sites |
|---|---|---|
| `person` (kept) | まちの人 (an ordinary adult out and about) | 4520 (sc 1 ×2), 4655, 4657, 6620. This is also the fallback for any untagged figure, including future street walkers |
| `person_kid` | 子ども | 5204 (.7 ×2), 5036 (.8), 4520 (.8). **Ambiguous**: they are only smaller, with no other marking. The user may want to give them a cap or a school bag, or add kids to the park or school |
| `person_tourist` | 観光の人 / 見物の人 | 4762 castle, 4387 tower, 4467 lookout |
| `person_zoo` | 動物を見に来た人 | 5204 (.9 ×4) zoo, 5036 (sc 1 ×2) farm (could share one card with conditional lines for zoo/farm) |
| `person_temple` | お参りの人 | 5317 |
| `person_bell` | 鐘をつく人 | 5306 (could merge into `person_temple`) |
| `person_bath` | 温泉に入る人 / 足湯の人 | 6101 (rock bath), 6110 (footbath); 6112 strollers either here as 温泉街を歩く人 or in `person` |
| `person_rider` | 電車を待つ人 / 旅の人 | 5736 platform ×2, 5550 bus stop; the 5736 forecourt pair could also go here or to `person` |
| `person_shop` | お店の人 | 6060 arcade shopkeepers, 4258 stage food stall. These already carry `userData.staff=1`, so no tag is needed: `staff ? 'person_shop'`. Lines can vary by type (八百屋/魚屋/花屋) if `pk` also stores the type |
| `person_shopper` | 買い物の人 | 6075 |
| `person_fan` | ライブのお客さん | 4240 (stage crowd) |
| `person_band` | バンドの人 | 4223 |
| `person_worker` | 工事の人 | 6320, 6360 |
| `person_reader` | 本を読む人 / 図書館に来た人 | 6162 reader; 6175 visitors (or those two to `person`) |
| `person_rower` | ボートをこぐ人 | 2883 (set it inside `seat()` at L2865, since `seat` is used only for rowers) |

If fewer cards are wanted, these merges are natural:
- `person_bell` into `person_temple`
- `person_band` into `person_fan`, as a single 野外ステージの人 card
- `person_shopper` into `person`
- `person_reader` into `person`

That leaves about 9.

### How the tap code would pick the card

- L8151:
  `{const pp=up.find(q=>q.userData.person);if(pp){fol(pp);return pkey(pp)}}`
  with
  `const pkey=o=>o.userData.pk?'person_'+o.userData.pk:o.userData.staff?'person_shop':'person';`
- L8061: `k=fo.userData.person?pkey(fo):carKey(fo)`
- L8095: change `person` in the regex to `person(_\w+)?`, or test with `/^person/`, so that new keys get the same aim behaviour.
- CARD (~L7946): add one entry per new key next to `person`, keeping the same `{t,l:[…]}` format. Season and time conditions can be used, e.g. `['冬',…]` for bathers or `['lit',…]` for the stage.
- Optional: inside a landmark, the person card could add a line that names the landmark, or tapping a person could keep the landmark card. Today the person card always wins (see §1).

## 4. Ambiguities

- Children: there is no explicit child model. Kid status is inferred only from a smaller `sc` within the same lot (zoo .7, farm .8, fountain .8). The heart garden's .68 is probably not a child.
- Street pedestrians: none exist. If the user remembers people at crossings, those are not in this build. 「まちの人」 would have no "street" figures left unless the plaza strollers (fountain, heart garden, hall) count as such.
- Station forecourt pair (5736 end) and onsen strollers (6112): these could be counted as ordinary people or as station or onsen people.
- Stage band vs crowd: one card or two.
- The lake rowers are in the town's lake, not a landmark. Today their tap gives 「まちの人」, while the boat itself reacts (rxBoat).
