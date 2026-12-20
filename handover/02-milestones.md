# Milestones

Each milestone ends with a push to `main` and a page that plays. The owner starts playing after milestone 1. Nothing is tested properly until the last milestone; until then, only check that the build finishes and the page plays without console errors.

Do them in order. If something in a milestone fights back for long, ship the simple version, note it in `STATUS.md` and move on.

Before writing a file, look in the sister games for one that already does it: `07-open-bengal.md` has the list. Copy it, put where it came from on its first line, and change what this game needs.

---

## 1. Pick a tree

**You can now:** open the link on a laptop or a phone, walk your Khirsapat block at Puthia on 30 May, pull fruit into the net when the branch rests, tip it on the tarp, and watch the jhuri fill.

- Vite project, publishing to `/docs`, GitHub Pages on
- World loading around the player, terrain, orchard blocks, light and fog from `reference/lookdev`. Port `world.js` first: trees come from `baganTrees()`
- Walking, running, ground you cannot enter, the camera with the cut canopy (`cutMat` in `look.js`)
- Port `orchard.js` and `KOTA`. The sway on the branch, the net, drops, the sap timer on the tarp, grades
- HUD: place sign, job strip, state with the jhuri, chart window, score, `tanziro.com`
- Keyboard, mouse aim, a touch stick with two buttons
- Title screen with `data-act="new"` that starts this day straight away

## 2. The road and the haat

**You can now:** load the jhuri on your cycle van, drive to Baneshwar, hear ten aratdars call, pick the best price for a true kilo, push for 2 kg, take the money home, and close the tab and carry on later.

- Van driving on `roads.json`, stepping on and off anywhere, cycle van and motor van
- Traffic, knocks, clean passes, streak. Trucks backed up at the haat gate
- Port `market.js`: the arot row, the kg desk, push, the weigh slip, dhalta
- Strength, diesel and van wear, with tea stalls, pumps and mechanics
- Port `save.js` and `run.js`: autosave, resume from the last point, past runs, export and import. Save on `pagehide`
- Title, new run (person, home, seed), pause, run ended, past runs, the share card

## 3. The season

**You can now:** play a whole season from bud to Bhadra: spray in bloom, bag and water in the set, pick each variety on its day, settle the dues, and start the next year.

- The calendar strip, the morning card, the calendar screen, `nextDay()` and the settlement
- Spray, traps, bags, watering, with their tools. Overlays on the trees change with the stage: bloom, fruit, ripe, bags
- Years from the seed, the Eid week, the off-season shop
- Losing marks, the season ledger, run ended

## 4. Jobs that never end

**You can now:** read a board in any of the 21 places, take picking, hauling, spray, bag, water, salvage, gift and supply work, get paid, and see Puthia's temples and the Padma from the road.

- Port `rng.js`, `generator.js` and `text.en.js` as they are. Do not rewrite the logic
- Board, job strip, stages, timers, the transfer cut for long legs
- Job types in this milestone: `pick`, `haul`, `spray`, `bag`, `water`, `salvage`, `gift`, `supply`. Filter the rest out of the offers until theirs
- Twists: `jam`, `puncture`, `heat`, `rain`, `short`
- The chart screen, with routes from `routes.json`

## 5. Storms and nights

**You can now:** see a nor'wester coming, choose what to save in three game hours, gather the drop for pulp, and sit a night in the machan with a lamp, a whistle and a dog.

- Nor'westers: the warning, the sky going brown in the north-west, wind, rain, hail, `storm()` in `orchard.js`, the early-pick note
- `salvage` and the pulp buyer. The `norwester` and `check` twists
- `night`: the machan, the lamp, the whistle, the gap in the hedge, the dog, with its off switch
- Crew: `crew` stages, ropes, the catch sheet, call the crew. `can(run)` decides every button

## 6. The big jobs

**You can now:** fill 800 kg for the mango train and weigh in before it leaves, fill a Chattogram trader's truck from three orchards, pass an export inspection, and bid for a block's crop by counting its bloom.

- `train`: the five stations, the weigh-in, the porter, the horn, the Dhaka slip next morning
- `truck`: picking with a hired crew in someone else's orchard, loading, the clock
- `export`: bags checked, weight, spots, spray dates, the packhouse
- `lease`: counting bloom, guessing a crop, bidding
- `courier`: packing boxes, orders, the 18:00 cut-off
- The bold offer is a big one whenever one can be made, never in the last two areas it was in

## 7. Sound, phone and finish

**You can now:** hear it, play it comfortably on a phone, and leave it to a friend.

- Music: generate with Suno through the built-in browser. One for the orchard by day, one for the haat, one for the night watch, one for a storm. Crossfade, never loop under 2 minutes. Or copy the browser-made music of `../sylhet/src/audio/music.ts`
- Sounds made in the browser or from open sources, with each licence in `handover/credits.md`. The haat's calls, the van bell, the train horn, rain on leaves and the pull of the kota first
- Phone layouts, safe areas, landscape prompt
- Settings: easy hands (the kota's resting moment never under 0.7 s), colour-safe grades and warnings, reduced motion, clear type, remapping
- Works offline after the first visit
- Share card saved as a PNG
- Detail levels and instancing up to the targets in `AGENTS.md`
- Credits screen from `handover/credits.md`

## 8. Test everything

Now, and only now.

- Port `reference/missions/test.mjs` and run it on the TypeScript version
- Unit tests for the kota, grading, market, movement, collisions, needs, saves
- Playwright: open, play 60 s, reload, resume, on desktop and phone sizes
- Run Open Bengal's `check-cousin.mjs` against this folder: see `07-open-bengal.md`
- Check each line in the list below by playing
- Fix, balance, push

### Checklist

| Check | Pass |
|---|---|
| Ground you can enter | At least 70% of the frame, averaged over 5 min in each of 10 places. The Puthia temple postcard is the one exception |
| Fairness | No hazard appears with under 3 s to react. Every storm is announced 90 s ahead |
| The kota | Playable with the sound off, by the branch alone. A first-time player fills a jhuri on the first tree with under 30% C |
| The calendar | No fruit can be sold before its legal day without the note. The check never turns back legal fruit |
| Selling | The best call per true kilo is shown on every arot row. The biggest call is not the best in at least half of rows |
| Seasons | A careful bot pays the dues in at least 90% of seasons from every home, a careless one in under 30% |
| Night pickers off | None drawn, none named, in 20 harvest nights |
| Endless | 200 jobs in a row by bot without a dead end, in every phase |
| Big jobs | Spread over the four areas, never the same area twice running |
| Saves | Kill the tab mid-pick, mid-drive and mid-watch: resume at the same place, same job, same jhuri, same score |
| Storage blocked | The game still plays and says it cannot save |
| Open Bengal | `check-cousin.mjs` says "fits". K does nothing anywhere |
| Speed | 60 fps on a mid-range phone, targets in `AGENTS.md` |
| Watermark | On every screen, never covered |
| Browsers | Chrome, Safari, Firefox, Edge; Android Chrome, iPhone Safari |
