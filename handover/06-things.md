# Vehicles, people and hazards

Starting numbers, not playtested. Jobs, the orchard and the market use the copy in `reference/missions/tuning.js`. The rest belong in `src/tuning.ts`.

## What you can drive or be

| Name | Model | Speed m/s | Turn deg/s | To 90% s | Carries | From | One thing about it |
|---|---|---|---|---|---|---|---|
| On foot | `farmer_man`, `farmer_woman` | 3.2 walk, 4.8 run | at once | 0.2 | One jhuri, 25 kg on the head | Start | Goes everywhere dry, under every tree. Running doubles strength use |
| Cycle van | `cycle_van` | 11 | 90 | 3 | 450 kg, 2 people | Start | No diesel. Slows to 60% with a full load uphill on the Barind |
| Motor van | `motor_van` | 16 | 80 | 2.6 | 900 kg, 3 people | Tk 95,000 | The workhorse. Diesel 8 L |
| Pickup | `pickup` | 18 | 70 | 3 | 1,500 kg, 3 people | Tk 4,20,000 | Takes the truck jobs without hiring. Too wide for orchard lanes: stops at the block's van spot |

A big job lends you what it needs: a truck cab ride, a hired pickup, a seat on the coach. Your van waits where you left it.

Shown km/h is game m/s x 3.6. The road HUD's 38 km/h is a motor van at 10.6 m/s.

## How it moves

- **On foot:** turn at once, slide along edges. Under a tree you walk at 80% and the kota is out. Mud after rain takes 30% off. Carrying a full jhuri takes 25% off and you cannot run.
- **Vans:** thrust toward the chosen speed. Turning is full from 3 m/s and eases to half at top speed. Brakes 8 m/s each second, half that in rain. Off the road, on dry fields and orchard floor, 40% of top speed: it slows, it never sticks. Reverse always works.
- **Load:** a full van takes 20% off acceleration and 10% off top speed. Every hard knock bruises 2% of the fruit aboard in jhuris, 0.5% in crates.
- **Knocks:** a scrape under 4 m/s costs nothing. Over 4 m/s is a knock: van wear, a jolt, the streak's close-pass count resets. Eight knocks and the van stops.
- **Edges stop you softly.** Water, the border and buildings push back along their edge. Nobody falls in the Padma.
- **The kota** is not movement: stand within 4.8 m of the branch and aim. Moving more than 1 m cancels a pull.

Copy the drive feel from `../ambulance/src/sim/van.ts` (`drive()`), with these numbers, and walking from `../sonargaon/src/sim/walk.ts`.

## What to dodge

| Hazard | Where, when | What it does | How you see it coming |
|---|---|---|---|
| Trucks backed up | Haat gates in harvest, the `jam` twist | Stops the road for 30 to 60 s | An edge tag 250 m ahead, trucks with mango crates in a line |
| Buses and trucks | Main roads | Knocks | Headlights at night, a horn 3 s before a bus overtakes |
| Rickshaws, cycle vans, goats | Lanes and haat roads | Knocks, close passes | Slow, seen from the edge of the view |
| A train | Level crossings | The barrier drops 12 s before it passes | The bell, the barrier, a red light on the chart |
| A nor'wester | Afternoons in set and harvest | Wind pushes the van 1.5 m/s sideways for 50 s; branches on lanes | Announced 90 s ahead, the north-west sky goes brown |
| Rain | Harvest and late | Brakes half as good, mud on lanes | Rain on the screen, the job twist |
| Night pickers | Harvest nights, ripe blocks | Take 40 kg a sack | A rustle at the hedge and the dog, 3 s ahead, 8 s with a dog |

## Night pickers

An invented gang: no name, no badge, no faith, no politics. Nobody is armed, nobody is hurt, nobody is caught. They come one at a time, at most four in a night.

| State | Speed | Ends when |
|---|---|---|
| Coming to the hedge | 2 m/s | Lamp on him within 9 m: he turns back |
| At a tree | Fills a sack in 20 s | Whistle within 20 m or lamp: drops the sack, runs |
| Leaving with a sack | 1.6 m/s | You stand in the gap within 2.5 m: drops it, goes round |
| Gone | Past the hedge | 40 kg lost |

With night pickers off, a night in the machan is storm drop and a stray goat.

## Traffic

- Follows `roads.json` and keeps left, as in Bangladesh. Copy the lane packing and `clearance()` from `../ambulance/src/sim/traffic.ts`.
- Mix by road: main roads trucks, buses, pickups, CNGs; roads cycle vans, motor vans, rickshaws; lanes cycle vans, people, goats.
- Density: 6 vehicles per km of main road, 3 per km of road, 1 per km of lane. Twice that within 400 m of a haat on its haat day, in the morning.
- Spawn 300 to 600 m from the player, outside the view. Remove past 800 m. Never spawn inside the view.
- At a haat, trucks park along `haatRoad`. Aratdars sit at their sheds and call from 05:00 to 19:00.
- On rails, the mango train runs on its day at the hours in `TRAIN.leave`, and one passenger train an hour both ways.
