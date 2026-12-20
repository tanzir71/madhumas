# The game

You own a mango orchard in the Rajshahi belt and sell what it grows. A season runs from the first bud in Magh to the last Ashwina in Bhadra: sixteen played days on the district's real mango calendar. Care for the trees, pick on the legal day, and sell well, because the biggest number called at the haat is often not the best price for a kilo. At the end of every season the dues fall due; fall short three times and the run is over.

Score is points from jobs and kilos sold, times your streak. Money is what keeps you in the game.

## The loop

1. **Choose.** Each morning the calendar strip shows today, what opens, and any storm. The board has three offers: calm, fair, bold. Your own orchard is always a fourth choice. New offers after every job.
2. **Work the trees.** What a tree needs depends on the day: spray in bloom, bag and water in the set, pick in harvest. Picking with the kota is the skill the game is about.
3. **Get the fruit to money** before it goes soft: ten aratdars at the haat, the kg desk, a courier box, the mango train to Dhaka, a buyer's truck, a stall in town, the pulp maker.
4. **Settle up.** The season ledger, the dues, the off-season shop. Then the next bloom, with its own weather.

Nobody has to take a job. The whole belt is open: 21 places, 276 km of road in game, the Padma and the Barind.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
|---|---|---|---|
| Walk, steer | W A S D or arrows | Left stick | Left stick |
| Run | Shift | Push the stick to its edge | B |
| Gas and brake | W S | Right button, hold; drag down to brake | Triggers |
| Cruise | Shift, in the van | Second button | B |
| Aim the kota | Mouse | Drag on the tree | Right stick |
| Pull with the kota | F, when the branch rests | Right button | Right bumper |
| Empty the net, tip into the jhuri, load, to the tarp, climb the machan | E | Button appears | A |
| Spray, bag, gather, carry a crate | Hold F | Hold the right button | Hold right bumper |
| Next tree, call the crew, porter at the station | Q | Button appears | Left bumper |
| Catch, horn, whistle | Space | Second button | X |
| Sell, push the price | F, P | Buttons appear | A, Y |
| Hang a trap, water the basin | T, W | Buttons appear | D-pad left, right |
| Lamp | L | Tap the lamp on the HUD | D-pad up |
| Calendar, chart | C, M | Tap the strip, tap the chart window | Menu |
| Where the crew is, rows done | Tab | Hold the chart window | View |
| Pause | Esc | Top corner | Start |

**K is never used.** Open Bengal opens its map with it: see `07-open-bengal.md`.

## The calendar

`DAYS` in `tuning.js`. Each played day is a real date. Between two of them, fruit ripens by the real number of days between.

| Phase | Played days | The trees | Your work |
|---|---|---|---|
| Bloom | 10 Feb, 24 Feb | Bud, then full bloom | Spray against hoppers, hang traps. Spraying in full bloom kills the bees and costs a tenth of the set |
| Set | 12 Mar to 8 May | Pea, marble, egg, full size | Bag, water in the heat, gather storm drop |
| Harvest | 15 May to 5 Jul | Each variety opens on its day | Pick, grade, sell. Storms, nights, the train |
| Late | 15 Jul, 10 Sep | Ashwina, Gourmoti, Katimon | Late fruit is dear. Rain on the roads |

A variety may be picked from its first legal day, never before. The calendar check at a haat gate turns back fruit picked early. When a nor'wester is forecast, the upazila office gives an early-pick note: one variety, one played day ahead of its date.

## Picking with the kota

The rules are in `reference/missions/orchard.js` and `KOTA` in `tuning.js`. Port them as they are.

A mango tree is too tall to climb for every fruit. You stand under it with a 4.8 m bamboo pole: a hook and a small net at the tip.

- **The sway.** The branch you aim at swings and rests for a moment every 1.4 to 2.4 s. Pull while it rests and the fruit drops into the net. Pull while it swings and it falls past the net. The resting moment is 0.55 s and never shrinks below 0.4 s. It is drawn on the branch, so it can be played with the sound off.
- **The net** holds four fruit. Empty it into the jhuri (E) in 1.8 s. A jhuri holds 100 kg.
- **Dropped fruit** bruises 85% of the time and goes to grade C. A crew member holding a sheet under the tree catches 90% of drops.
- **The sap.** Fresh fruit lies stem-down on the tarp for 20 game minutes (10 s). Packed sooner, the skin stains: grade B at best.
- **Grades.** A: clean and over 220 g. B: clean. C: bruised or stained. A pays 1.2 of the call, B 1, C 0.3. Soft fruit pays 0.7 of its grade. Bagged fruit pays 1.7.

**With a crew** (a `crew` stage puts them on the job), two new things: ropes and the catch sheet. Up to three ropes lower baskets from the high branches. Each fills in 9 s and needs you at the bottom within 4 s, or a fruit falls. The crew picks three times as fast as you alone and costs a day's wage.

## Selling: the biggest number is often not the best

The rules are in `reference/missions/market.js`. Port them as they are.

- **Ten aratdars** sit in a row at every haat. Each calls a price for his maund and says how many kilos he counts as one, from 42 to 56 depending on the haat and the hour. The screen shows what each call is worth for a true kilo. In the bot test, the biggest call was not the best per kilo in 62% of cases.
- **The kg desk** counts an honest 40 kg, takes Tk 1.5 a kilo, pays 0.9 of the market and has a queue of 25 s.
- **Push** (P) asks for 2 kg less or Tk 50 more. It works 40% of the time, more where you have a name, less in a glut. Fail and that aratdar waves you off for 20 game minutes.
- **The hour.** Dhaka trucks buy early and pay up to 1.06. By evening unsold fruit piles up and prices fall to 0.8. In Eid week buyers are away: 0.75.
- **Dhalta** is the kilos you gave away above 40 a maund. The season ledger shows it in red.

| Other ways to sell | How |
|---|---|
| Courier box | 12 kg boxes to a courier office before 18:00. Tk 12 a kg fee. Orders pay Tk 95 to 140 a kg. Late or soft boxes are refunded in part |
| The mango train | Weigh in at a station before it leaves. Tk 1.43 to 1.47 a kg, a porter Tk 0.5. Paid at Dhaka prices next morning |
| A buyer's truck | Fill 1.2 to 2 t by a time, from several orchards. A big job |
| Retail | A stall in Rajshahi town. 1.55 times the haat price, 30 kg an hour |
| Pulp | Tk 14 a kg for fallen fruit, before it rots in 20 game hours |
| Export | Bagged, over 200 g, no spots, no spray in 45 days. A big job |

## What is in the way

**Fairness rule.** Every hazard can be seen for at least 3 seconds at your closing speed. A storm is announced 3 game hours ahead (90 s), a night picker 3 s before he reaches a tree, 8 s with a dog.

**Close pass.** On the road, clear a moving vehicle by under 1.5 m at speed: 40 to 100 points times your streak, with a small `+40 Clean pass` tag at the spot.

| Hazard | When | What it does | What you can do |
|---|---|---|---|
| Hoppers | Bloom | Unsprayed trees drop 28% of their set, 12% with a trap | Spray, trap |
| Heat drop | Set, a hot day | Unwatered trees drop 16% | Water the basin. It holds two played days |
| Nor'wester | Set and harvest, 13:00 to 18:00 | Old trees drop 14%, young 8%. Hail spots 35% of what is left. Bags keep 70% of what they hold | Bag, pick what is legal, ask for the note, get the van under a roof. Then gather the drop for pulp |
| Soft fruit | Always | Fruit goes soft after its ripening days, 1.5 times faster in a hot van | Sell sooner |
| Traffic | The road | Trucks back up at haat gates in harvest | Take the lane |

**Night watch.** In harvest a ripe block may have visitors. You sit in the machan with a lamp (9 m), a whistle and maybe a dog.

| Stage | What you see | How it ends |
|---|---|---|
| Coming | A shape at the hedge, a rustle. The dog growls | Lamp on him: he turns back |
| At a tree | A sack on the ground, a branch shaking | Whistle or lamp: he drops the sack and runs |
| Leaving with a sack | A figure carrying, slow | Stand in the gap in the hedge, within 2.5 m: he drops it and goes round |
| Gone | Past the hedge | Nothing. 40 kg lost |

**Night pickers** are an invented gang with no name, faith or badge. Nobody is hurt and nobody fights. They can be switched off when a run starts and in pause: off means never drawn and never named, and the watch becomes a night of storm drop to gather.

## What a pickup changes

`can(run)` in `run.js` says which buttons to show. Show a button only while its line is true.

| Who or what | What you can do now | Goes when |
|---|---|---|
| Crew, 2 to 5 | Pick with ropes, hold the catch sheet, pick three times as fast | The job ends |
| Courier boxes | Hand them in at the counter | Handed in |
| Power sprayer | Spray a tree in 6 s, and take spray jobs without hiring one | Never: bought |
| Pump and hose | Water a basin in 3 s, not 9 | Never: bought |
| A phone | Courier orders come to you | Never: bought |
| A dog | Barks 8 s before a night picker reaches you, not 3 | Never: bought |
| Motor van, pickup | Carry 900 kg or 1.5 t, not the cycle van's 450 | Sold |

## Staying on your feet

| Need | Full to empty | When it is empty | Fill it at |
|---|---|---|---|
| Strength | 16 min of hard work, about two played days | You cannot run and your hands are 25% slower | Tea, Tk 15, a fifth. A meal, Tk 120, all of it |
| Diesel | 8 L, 12,800 m, shown as 128 km | The motor van stops. Push it, or wave down a van for a litre | Pumps in towns, Tk 115 a litre |
| The van | 8 hard knocks | It stops. A roadside fix takes 15 s and gives back a quarter | Mechanics at haats |

Under 20% the bar turns red and blinks. The cycle van has no diesel bar. Prices are in `CARE` in `tuning.js`.

## Losing

- You start with Tk 9,000, an orchard and a cycle van.
- **Dues** of Tk 1,00,000 fall due on the last played day of each season: loan, family, lease. They grow by 12% a season.
- Short at the settlement is a mark and your streak goes back to x1.0. Three marks and the run is over. A failed job costs streak only.
- Nothing else ends a run. Money below zero means you cannot buy until you sell.

## Settings picked at the start

| Setting | What it changes |
|---|---|
| Home: Puthia | Gopalbhog 8, Khirsapat 10, Lakshmanbhog 6. Baneshwar haat. Early and busy: prices fall fast |
| Home: Shibganj | Khirsapat 8, Langra 8, Fazli 8. Kansat haat. A long season at the biggest haat |
| Home: Porsha | Young Amrapali 60 and BARI-4 20, old Guti 18, Fazli 3, Ashwina 3. Sapahar haat. Bags, heat and the 52 kg maund |
| First year: gentle | The first season is always an ordinary year |
| Night pickers: off | See above |
| Seed | The same seed gives the same years, storms and boards |

After that, each season draws its year from the seed: ordinary, bumper (heavy trees, cheap fruit), hot (fruit drops, prices climb) or stormy. **Off season**, October to January, is one screen: buy gear, plant young rows (they fruit in their third season), lease a block.

## Language

Place names in Bangla with the Latin name beside them. English for the rest. All text sits in `text.en.ts`, so `text.bn.ts` can follow once a reader from Rajshahi has checked it. Varieties keep their names in both scripts on the calendar and the slip.
