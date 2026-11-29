# Huzhou Giraffe Manor (湖州长颈鹿庄园): episode 1 of the China spot series (Nov 2026)

Final: **E2** (40.5 s), voice John, clips-first, comment-keyword CTA. Rebuild: put the sources below in `work/giraffe/broll/`, copy `plan_E2.py` to `<workdir>/plan.py`, `script_E2.txt` to `script.txt`, then
`vo_take.py <workdir> PXo7njgt8slUVdtKa3La` (or reuse `words_E2.json` + the original vo) → `graphics.py` → `render_cut.py` → `finish.py <workdir> giraffe_E2`.
Earlier versions A–D/D2/E (Real or Hype-era scripts and voice) live in `../../real-or-hype-video/episodes/giraffe-manor/`.

## Fact sheet (confidence: ✔✔ = 2+ sources, ✔ = single source, ✱ = guest videos)
| fact | figure | source(s) | conf |
|---|---|---|---|
| Location | 吴兴区妙西镇妙山村丁家村888号, Huzhou; ~2 h from Shanghai; 17 km from Huzhou station | Trip.com, uk.trip.com attraction page | ✔✔ |
| Opened | 20 Jan 2020 | cn.chinadaily.com.cn/a/202010/29/WS5f9a6f7da3101e7ce972c1a2.html, Trip.com | ✔✔ |
| Breakfast with giraffes | buffet 07:00–10:00; window giraffes reported 08:30–09:30 (older) to ~10:30; people queue from 6:30 | Trip.com reviews, Sohu 2021, Ctrip | ✔✔ |
| **Animal wake-up call** (小动物叫早服务) | bookable; usually a squirrel/long-tailed monkey, sometimes a raccoon; "book the 9 am slot" | Douyin guest videos 7702806207996158385, 7687950126506569713, 7687988193149901042 (promo), 7685311414965524923. The web researcher found no written source | ✱ |
| **Giraffe calves born here** | 2: "小湖鹿" b. 1 Apr 2024 (1.85 m at birth per 潮新闻 clip 7360871784494730559; ~4 m at 2 yrs), second b. 11 Jun 2026 | news.cn/ci/20260408/…, news.cn/ci/20260611/…, 163.com/dy/article/K7FVRUP40514BTAB.html | ✔✔ |
| Giraffes' journey | first 4 came 2,200 km by road from Yunnan Wildlife Park (Kunming), 13 Jun 2019; southern African subspecies | huzhou.gov.cn 2019 (snippets) | ✔ (Kenya-origin claims elsewhere are wrong) |
| Giraffe count | 6–8; names 小九 (likes head pats), 小口水 (spits if you tease it with a carrot) | Ctrip & Sina travel notes 2022 | ✔ |
| Size / cost / developer | 1,200 mu (~80 ha) bamboo forest; ¥500–650 m; Mekong Group (湄公河集团), founder 俞锦方 after visiting Kenya | mekong.cn, CRI, China Daily | ✔✔ (cost varies) |
| Rooms / demand | 141 themed rooms; May Day 2025: 99.86% full at avg ¥2,300; normal occupancy 63%; 2.1 m visitors total | China Tourism Association case study (163.com) | ✔ |
| Prices used in video | deals ¥800–1,099 for 1 night + breakfast (Douyin posts 2026); "about $140" | Douyin 7640479702965053818, 7675005795369891566 | ✔ (deal price) |
| Kenya comparison | Giraffe Manor Nairobi from ~US$1,410 per person per night (2026) | safari.com, theresortscollection.com, chaloafrica.com | ✔✔ |
| Other animals | capybaras, raccoons, ring-tailed lemurs, red-crowned cranes (national first-class protected), squirrel monkeys | case study, vlogs | ✔✔ |
| Watch-outs | giraffes stay indoors below ~10 °C (winter/rain), indoor house smells; cleanliness/AC complaints; not China's only giraffe hotel (Oleborg, Quanzhou) | Sina 2026 guide, Trip.com reviews | ✔ |

## Footage (Douyin aweme ids; credit these creators in the caption)
B2 7653507861812628772 (4K60 vlog) · G 7651132730540887336 (4K60) · R 7653362319732886150 (4K30) · V1 6819931162912509199 · WAKE 7702806207996158385 (raccoon wake-up, vertical 1080p) · CALF 7665754019054754033 · BABY 7673338456038363624 (keeper with calf).
Rejected: 7627668117356308721 (camera-app UI, location unclear), 7360871784494730559 (news text burned mid-frame; used only for the 1.85 m fact), 7582116698300386610 (labelled 虚拟演绎 staged), 7691196846156325243 (looks AI).

## Trip-guide outline (for the "Comment GIRAFFE" DM)
湖州长颈鹿庄园 + address for taxis · Shanghai → Huzhou train, then ~20 min taxi/DiDi · book a breakfast package on Trip.com (weekends/holidays sell out; May Day 2025 was 99.86% full) · deals ~¥800–1,100, list ~¥2,000+ · breakfast 7:00, queue by 6:30 for a window table · ask for carrots at check-in · book the animal wake-up call at check-in (9 am slot) · cold or rainy days: giraffes may stay indoors · apps: Alipay, DiDi, Trip.com · "Want a full China itinerary? Reply PLAN". Date-stamp it.

## E2me: creator inserted with Seedance 2.0 (creator's request)
- One clip: `doubao-seedance-2-0-260128`, 720p, 9:16, 4 s, no audio, no watermark. References: the creator's verified portrait **asset** `asset://asset-20261114110202-8gttx` (a group id like `group-…` is rejected as "asset not found": reference an asset inside the group) and a frame of B2 @22.0 (breakfast table with a giraffe at the window, cropped to 9:16) as a data URL. Prompt (Chinese): 图片1中的男人坐在图片2的早餐桌旁… 把一根胡萝卜递给长颈鹿… 竖屏，手机实拍质感，自然柔和的日光，真实感，镜头轻微手持晃动。
- Result: 87,300 tokens ≈ ¥4.0 (480p 4 s ≈ 40,600 tokens ≈ ¥1.9). Realistic first try. Saved as `broll/ai_me_breakfast.mp4` (24 fps).
- Clip 2 (capybara): same recipe with a frame of B2 @34.6 (villa pool, thatched roof, bamboo), calm prompt (表情自然平静，带一点淡淡的微笑，动作缓慢自然，不夸张，不大笑): he sits on the rocks and gently pats a capybara. 87,300 tokens ≈ ¥4.0. **Total for both clips ≈ ¥8.**
- Final placement (the creator dropped any length limit: cut them like every other shot, ~1.0–1.7 s): looking up 1.43 s on "one stops at your window"; carrot held out until the giraffe takes it 1.66 s on "hold out a carrot, and it takes it"; capybara close-up, then him patting it 1.40 s on "capybaras soak in the pond"; smile 1.0 s on "here's the part nobody expects". `plan_E2me.py`.

## F and G: same place, new angles, new edits (creator's request: "different narration direction, different videos, different order")
- **F "Kenya vs China"** (36.6 s): opens on a generic giraffe-vs-sky shot with the Kenya $1,400+ card; bamboo bridge on "two hours from Shanghai", bamboo slide on "And there's more", raccoon at a villa's glass door, the creator with the capybara, "1/10 the price" card. `plan_F.py`, `script_F.txt`.
- **G "4 things nobody tells you"** (33.1 s): an insider-tips list with handwritten #1–#4 labels; new clips: giraffes arriving outside the restaurant (7685311414965524923), giraffe nose on the glass (6976808703164992805), **newborn calf with its mother** (7650310001970073807, 4K, cut 0.14, crop x≈0.42–0.45), winter vlog (7604799138752724410: snow cabin, **indoor giraffe house** 47.65–49.7, arch, drone; burned subs need cut 0.19), keeper with a calf (7653265250729437775). Tip 4 ("on cold, rainy days the giraffes may stay inside") is hedged, medium confidence. `plan_G.py`.
- Each version re-uses the creator's two Seedance clips on different words. Before reusing a source window, check its own cut points (`cuts.sh`): an R in-point at 38.2 landed past the restaurant shot (36.70–38.13).
- Unused but good: bonfire night show 7654958528349001123 (vertical, 42 fps), bamboo slide/bridge (7696448570602560619; 140 s+ is letterboxed). Skip 7693134999780714667 (heavy frame effects).

## H, I, J: three more angles (26–29 Nov 2026), same direction as E2me/F/G
**Status: finished, QA'd, not posted** (creator reviews first). Voice: **the creator's own Doubao voice clone `S_hgDXnnfk2`** (`vo_take.py <workdir> S_hgDXnnfk2 3 200`; H and I took 6 takes to get "Huzhou" heard). ElevenLabs/John was out of characters. Since it is his voice now, every line stays second person ("you"), with "we'll" for the team; no line says he went.
| version | file | length | shots (avg) | take |
|---|---|---|---|---|
| H | `work/giraffe/H/giraffe_H_1080.mp4` (+ `_540`) | 36.3 s | 22 (1.65 s) | take 5 of 6 |
| I | `work/giraffe/I/giraffe_I_1080.mp4` | 34.3 s | 26 (1.32 s) | take 5 of 6 |
| J | `work/giraffe/J/giraffe_J_1080.mp4` | 37.5 s | 38 (0.99 s) | take 3 |
| J_price | `work/giraffe/J_price/giraffe_J_price_1080.mp4` | 38.3 s | 38 (0.98 s) | take 1 (own take, same plan as J) |
Loudness −15.0/−15.1 LUFS, TP −1.8 to −2.2 dBTP. compare_cuts H/I/J (and H/I/J_price): openings all different, order 0.23–0.29, rhythm 1.65 / 1.32 / 0.99 s a shot, ok. Whisper (medium) on the final mixes hears every line, including "Huzhou" and "guest price"; the small model still writes "Hushu"/"Huzhu" in H and I, so his "Huzhou" is a little soft (captions fixed with CAPTION_FIX).

Three angles (none repeats E2me "full tour", F "Kenya vs China" or G "4 things"):
- **H "A day at China's giraffe hotel"**: the day in order, second person (wake-up call → breakfast window → bamboo walk past the giraffes → capybaras and red-crowned cranes → bonfire show → villa). Why: the walkthrough that did 110k (E2me) told as a timeline, with the creator's new clips as "you". HERO hook: giraffe at the breakfast table beside a child (W2 21.1). Relaxed pace. Handwritten time-of-day labels.
- **I "The baby giraffes"**: two calves born at the hotel (Apr 2024, 1.85 m; 11 Jun 2026), keepers bottle-feeding and the morning head rub, then "the grown-ups come to breakfast". Why: the cutest, most shareable fact, never the lead before. Hook: 2×2 collage of calf shots (calf face TL, newborn by its mother TR, bottle BL, calf walking up BR). Medium pace. One card ("the first one / 6 ft 1 in").
- **J "Is it worth it?"**: the wow, the Kenya gap ("a fraction of the price", no nightly price), then the honest watch-outs (weekends/holidays book up, queue by 6:30 for a window table, giraffes may stay inside on cold, rainy days). Why: answers the objection the other versions skip. HERO hook on the creator's breakfast clip (startled as the giraffe's head comes in), title moved down to y 1290 (`../tiger-rooms-qinyang/title_at.py <work>/J 1290`). Fast pace. Kenya card (generic giraffe shots only under it) + "a fraction of the price" card.
- No nightly price in any version (the team now quotes ~US$260 for two with breakfast; the old ¥1,000 was a deal).
- CTA: H, I, J say "Comment the word giraffe, and we'll send you the full guide." (skill: same CTA on all three). **J_price** ends "…and we'll send you the guide and our guest price." (the DM now offers the guest price): the creator picks J or J_price.

Creator's Seedance clips (720p 24 fps, 4 s), different moments per version (source in/out → words under it):
| version | clip | moment | on the words |
|---|---|---|---|
| H | ai25_me_raccoon | 0.0–2.0 waking up, raccoon trots in | "9 AM. Your wake-up call is an animal" |
| H | ai25_me_breakfast | 2.6–4.04 laughs, pats the giraffe | "…you can give it a pat." |
| H | ai25_me_walkway | 1.0–3.3 looks up, amazed | "and giraffes stroll right past the fence." |
| H | ai25_me_bonfire | 0.6–1.3 (0.7 s) | "…and dancing." |
| I | ai25_me_breakfast | 0.65–1.25 the head comes in | "They come to breakfast." |
| I | ai25_me_walkway | 1.25–3.14 looks up | "Outside, they walk right past you" |
| J | ai25_me_breakfast | 0.95–2.7 startled (HERO, under the title) | "Is China's giraffe hotel actually…" |
| J | ai25_me_raccoon | 2.25–4.04 crouches, raccoon at his hand | "A raccoon can be your wake-up call" |
| J | ai25_me_walkway | 3.15–3.92 grins at camera | "…worth it." |

New footage moments (all ids already in `work/giraffe/broll/`, Huzhou POI checked): 7651279604527986664 (keeper bottle-feeds a calf, 14 Jun 2026), 7654958528349001123 (bonfire show at night; ✱ single guest video for the bonfire fact), **R 28.9–30.9 red-crowned cranes** (7653362319732886150), R 24.4 woman in the bamboo, WAKE 5.0–8.3 raccoon in a room, WINTER 44.45 giraffe at golden hour (generic, under the Kenya card), BIRTH 25.5–28.4 wide, BABY bottle 6–7 and calf 20–25.5, CALF2 head rub 4.6–8 and face 22–23.7, B2 cranes 28.45–29.72. Footage of the 2024 calf exists only in a news clip with burned text (7360871784494730559), so the "first one" line in I shows the 2026 calf.

Plans: `plan_H/I/J.py` find their cue words by PHRASE (`at('then breakfast')`) in words.json, so a new take needs no renumbering. Avoid numbers in cue phrases (Whisper writes "2 hours", "9am"). Rebuild, per version V (J_price uses plan_J.py):
`cp plan_V.py <work>/V/plan.py; cp script_V.txt <work>/V/script.txt; vo_take.py <work>/V S_hgDXnnfk2 3 200` → `graphics.py` (J only: `title_at.py <work>/J 1290`) → `render_cut.py` (fix SLOW flags) → `finish.py <work>/V giraffe_V` → `compare_cuts.py H I J`, `sheet.py giraffe_V_1080.mp4 0.5`, `wtx.py giraffe_V_1080.mp4`. Or reuse `words_V.json` with the takes kept in the work dirs.
