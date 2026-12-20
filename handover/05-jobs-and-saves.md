# Endless jobs and saves

Port `reference/missions` to TypeScript without changing its logic. It has no dependencies and no browser calls except in `save.js`.

| File | What |
|---|---|
| `rng.js` | Seeded random numbers. The same file as the sister games |
| `tuning.js` | Every number |
| `world.js` | Places as job sites, and the four areas |
| `orchard.js` | Trees as plain data: planting, the morning, storms, spray, traps, water, bags, picking, ripening |
| `market.js` | Prices, the arot row, the kg desk, push, courier, train, retail, export, pulp |
| `generator.js` | Makes three offers for any place on any day, for ever |
| `run.js` | Takes a job through its stages, sells, spends, settles a season, loses marks, ends. `can(run)` says which buttons to show |
| `save.js` | Autosave, resume, past runs, export. The family's save, key `madhumas` |
| `lens.js` | Game metres to longitude and latitude, for the chart and Open Bengal |
| `text.en.js` | Every line of job text |
| `test.mjs` | The last milestone |

The test made 6,048 offers at all 21 places on all 16 days, and played 5,760 season days by bot, at 0.26 ms a day, with no dead end. How any of it feels to play is untested.

| Home | Careful bot pays the dues | Careless bot | Careful earns a season |
|---|---|---|---|
| Puthia | 98% of seasons | 0% | Tk 1,59,000 |
| Shibganj | 100% | 18% | Tk 1,81,000 |
| Porsha | 100% | 22% | Tk 2,03,000 |

The careful bot sprays, bags before storms, picks on the day and sells on the best call a kilo. The careless one does none of that. Real players will land between: if a first season is lost more than half the time, lower `START.dues` before anything else.

## How a job is made

Seed + season + day + job number + place + slot gives the same offer every time. So a resumed run, or a friend typing the same seed, gets the same jobs.

1. Pick a type that suits the slot and the phase: calm, fair or bold. The last two types are rare.
2. Pick places that can host it. Nearer is likelier, the last five are skipped.
3. Add up to two twists that fit the phase and the heat.
4. Check time (8 min at most), kilos (5 t at most) and reward. Any failure, try again. After 14 tries it loosens; there is always a fallback in every phase.

Your own trees are not a job: they are always the first card on the board.

Heat climbs quickly and flattens: 1.0 at the start, 1.9 by job 5, 2.3 by job 10, 3.1 by job 30, never over 4.6. Every fifth job is easier. The three slots take 0.6, 0.9 and 1.15 of the heat. Time limits get 1.3 to 2 times the expected time.

| Type | Stages | Phases | From job |
|---|---|---|---|
| `pick` | reach, crew, pick, load | Harvest, late | 0 |
| `haul` | reach, load, deliver | Harvest, late | 0 |
| `spray` | reach, spray | Bloom | 0 |
| `bag` | reach, bag | Set | 0 |
| `water` | reach, water | Set | 0 |
| `salvage` | reach, gather, deliver | Set, harvest | 0 |
| `gift` | load, deliver | All | 0 |
| `supply` | load, deliver | Bloom, set | 0 |
| `courier` | pack, pack, deliver | Harvest, late | 1 |
| `night` | reach, guard | Harvest | 1 |
| `train`, big | load, train | Harvest | 1 |
| `truck`, big | transfer, crew, pick, load, pick, load, deliver | Harvest, late | 1 |
| `export`, big | transfer, pick, pack, inspect, deliver | Harvest | 2 |
| `lease`, big | reach, count, bid | Bloom, set | 0 |

The bold offer is a big one whenever one can be made. It may be anywhere in the belt, and never in the last two of the four areas it was in. In the bot test the big jobs fell rajshahi 1,528, barind 1,563, chapai 1,578, naogaon 89 (Naogaon has the fewest orchards), with the same area twice running 2% of the time.

**Twists:** jam, puncture, heat, nor'wester, calendar check, rain, a crew one short.

| Twist | What it does |
|---|---|
| Jam | Harvest. Trucks back up at a haat gate: take the lane or wait |
| Puncture | The van stops once on the way. A fix takes 15 s |
| Heat | Set and harvest. Fruit in the van softens 1.5 times faster |
| Nor'wester | Set and harvest. A storm arrives during the job, announced 3 game hours ahead |
| Check | Harvest, hauls and big jobs. The calendar check at the haat gate. Legal fruit passes; early fruit is turned back |
| Rain | Harvest and late. Brakes are half as good; wet fruit on the tarp drains twice as long |
| Short | Pick, train and truck. The crew is one short |

Nor'wester and rain never come together, nor heat and rain.

## Stages

| `kind` | Done when |
|---|---|
| `reach` | You stop within the radius of the spot |
| `transfer` | The cut ends. `p.by` is the coach or a truck cab |
| `crew` | The `p.n` crew are with you. `run.aboard.crew` goes up: crew picking and the sheet unlock |
| `pick` | `p.trees` trees of `p.variety` in block `p.bagan` are picked. `p.bagged` for export |
| `load` | `p.kg` (or `p.boxes`) are on the van. `p.what` names a supply load |
| `deliver` | You stop at `p.to` (or arot number `p.arot`) and hand over `p.kg` or `p.boxes` |
| `spray`, `bag`, `water` | `p.trees` trees are done |
| `gather` | `p.kg` of fallen fruit are in jhuris |
| `guard` | `p.hours` game hours pass at block `p.bagan`, until dawn |
| `pack` | `p.boxes` boxes are packed, of `p.grade` if it is set |
| `inspect` | The inspector's checklist is read for `p.kg`: bags, weight, spots, spray date |
| `train` | You weigh in `p.kg` at the station before its hour in `p.leaveH`. Paid next morning |
| `count` | You walk block `p.bagan` and count the bloom on `p.trees` trees |
| `bid` | You make a bid, or walk away |

`act.complete()` pays and scores. `act.sold()` records any sale of your own fruit with its dhalta.

## Score

| For | Points |
|---|---|
| A job | 60 a minute of expected time, more with heat (+22% per heat) |
| A kilo sold | 1 |
| A late job | Half |

Streak runs from x1.0 to x3.0: +0.1 per job done in time, -0.3 for a failed job, back to x1.0 when a mark is lost. Points are multiplied by it.

Money is separate: Tk 55 a minute of expected time (+25% per heat), Tk 2.5 a kilo moved on picking and hauling jobs, rounded to 10. Your own fruit pays what the market pays. Gear is in `GEAR`: power sprayer 6,500, pump and hose 14,000, 20 crates 4,000, a phone 5,500, motor van 95,000, pickup 4,20,000.

## Saves

In this browser's local storage only. Nothing leaves the device. `save.js` is the family's save, the same as Open Bengal's `src/life/save.ts`.

- **Keys:** `madhumas.run.a` and `madhumas.run.b`, each `{ v, n, sum, body }`. Past runs in `madhumas.runs`, settings in `madhumas.settings`. Never rename them: Open Bengal files this game's saves under them.
- **Autosave** every 20 s, at every stage change, at the start of each played day, and on `visibilitychange` and `pagehide`.
- **Two slots in turn**, each with a checksum. If the newest is damaged, the other is used.
- **The whole run is plain JSON**: trees, lots in the jhuris, the job, the stage, money, marks, needs, where you stand. Nothing that matters lives anywhere else.
- **Resume** puts you back at the same spot, job, stage, jhuri and score. If you were on the road in a storm or at a hedge at night, you start from `safePose`, the last quiet spot, updated every few seconds.
- **Past runs:** the best 50. "Replay this seed" starts the same run again.
- **Export and import** as one line of text, or a file. Import only ever adds past runs.
- If storage is blocked or full the game still plays, and the title screen says it cannot save.
- Safari clears a site's storage after seven days of browser use without a visit. Say so next to Export, and offer Export after a new best.
