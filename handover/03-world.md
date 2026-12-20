# World

The Rajshahi mango belt, baked from real maps: Rajshahi, Chapainawabganj, Naogaon's Barind and the edge of Natore. Load it, do not regenerate it. `reference/lookdev/world.js` is a working reader: port it first.

## Scale

- **Countryside: 1 game metre = 10 real metres. At the middle of each of the 21 places: about 3.3 real metres.** The map swells around each place and gives the room back further out, so an orchard or a haat feels its true size and the drive between two towns stays a few minutes.
- x runs east, z runs south. 0, 0 is the north-west corner at 88.030 E, 25.250 N. The world is 10,240 x 13,312 m and reaches to 89.042 E, 24.048 N.
- Show players real-feeling kilometres: game metres / 100.
- `reference/missions/lens.js` turns game metres into longitude and latitude and back, using `places.json`. It matches `handover/tools/map/lens.py` to a centimetre. The game needs it only for the chart's grid and for Open Bengal.

| Place | Width in game |
|---|---|
| The Padma at Rajshahi | 490 m |
| The Padma at Godagari | 365 m |
| The Baral at Charghat | 24 m dry, 32 m in the rains |
| An old orchard block, 6 x 4 trees, 12 m apart | 82 x 58 m |
| A young block, 10 x 8 trees, 4 m apart | 50 x 42 m |

| Drive | In game | By van |
|---|---|---|
| Puthia to Baneshwar haat | 1,335 m | 2 min |
| Shibganj to Kansat haat | 634 m | 1 min |
| Porsha to Sapahar haat | 2,480 m | 4 min |
| Kansat to Rohanpur station | 2,431 m | 4 min |
| Rajshahi to Baneshwar | 1,730 m | 3 min |
| Rajshahi to Chapainawabganj | 5,258 m | A transfer cut |

Jobs never ask for a drive over 3,200 m. Further than that, a truck cab or the bus takes you in a cut. Free driving has no limit.

## Files in `public/world`

2.6 MB in all.

| File | What |
|---|---|
| `manifest.json` | Size, chunk and cell size, plane names, ground ids, height step, lens numbers |
| `chunks/{i}_{j}.gz` | 130 land and water chunks, 10 across and 13 down, 1,024 m each. 2.1 MB |
| `places.json` | The 21 places and everything a job needs there |
| `roads.json` | 1,549 road lines, 276 km. `c` is `main`, `road` or `lane`, `p` is the points |
| `rails.json` | 160 rail lines, 93 km: Rohanpur, Nachole, Amnura, Chapainawabganj, Rajshahi, toward Natore and Santahar |
| `routes.json` | The road line between two places up to 4,200 m apart, key `i-j` with the smaller id first. 57 routes |
| `rivers.json` | 7 rivers in Bangla and Latin with centre lines, for names on the chart: Padma, Punarbhaba, Little Jamuna, Baral, Pagla, Mahananda, Atrai |
| `border.json` | The border with India, one line |

### Chunk format

Gzip. Four planes of 130 x 130 bytes, one after the other: 128 cells plus one cell of overlap on each side. A cell is 8 m.

| Plane | Meaning |
|---|---|
| 0 dry | Metres to the water's edge in the dry season: `v - 128`. Over 128 is water |
| 1 flood | The same in the rains |
| 2 ground | Ground id, plus 128 outside Bangladesh |
| 3 height | Height of the land above the river in steps of 0.4 m |

**The water's edge is `dry + (flood - dry) x level`**, sampled bilinearly, plus the small wobble in `edge()`. `LEVEL` in `world.js`: bloom 0, set 0.1, harvest 0.55, late 1. Never draw it as 8 m steps.

Ground ids: 1 field, 2 village trees, 3 Barind field, 4 orchard, 5 grass, 6 sand, 7 town, 8 beel bed, 9 young orchard. Share of the land: field 35%, village trees 16%, orchard 15%, beel bed 12%, Barind 10%, young orchard 7%, town 3.5%.

### `places.json`

| Field | What |
|---|---|
| `key`, `id`, `en`, `bn`, `spot`, `kind` | Names. `kind` is town, haat, orchard, barind, station or heritage. Keys never change: saves and Open Bengal use them |
| `x`, `z`, `r`, `lon`, `lat` | The centre, how far the place reaches, and where it is on the globe |
| `board`, `road` | Where the job board stands, and the end of the road |
| `baguns` | Orchard blocks: centre, turn in degrees, `young` or old |
| `arots`, `haatRoad` | Ten arot sheds with the way each faces, and the haat road |
| `station` | Platform position, direction and offset from the line |
| `courier`, `retail` | A courier office and a town stall |
| `sight`, `ghat` | The view and the river landing |
| `links` | `[place id, road metres]` to every other place, nearest first |

**Orchard blocks.** `baganTrees(place, i)` in `world.js` gives every tree of block `i`: old trees 12 m apart in 6 x 4, young ones 4 m apart in 10 x 8, with stable ids `place:block:n`. `plant()` in `orchard.js`, the job code and the look reference use the same list, so a tree you see is a tree you can pick. `baganSpots()` gives the machan corner, the van spot and the tarp.

## The places

| Place | Kind | What it hosts |
|---|---|---|
| Rajshahi | town | Arots, station, courier, retail stall, the Padma at the T-badh |
| Baneshwar | haat | Rajshahi's big haat: 10 arots, courier, 3 old blocks |
| Puthia | orchard | Home. 8 old blocks. Rajbari and temples |
| Charghat | orchard | 8 old blocks down to the Padma |
| Bagha | heritage | The mosque, 4 old blocks of Fazli |
| Natore | town | Courier, the Rajbari |
| Mohanpur | orchard | 8 old blocks, betel vines |
| Godagari | orchard | Where the Barind meets the Padma |
| Tanore | barind | 4 old, 2 young blocks |
| Amnura | station | The junction |
| Chapainawabganj | town | Arots, station, courier |
| Shibganj | orchard | Home. 8 old blocks, close as a forest |
| Kansat | haat | The biggest haat: 10 arots, courier |
| Sona Masjid | heritage | Choto Sona Mosjid, 4 old blocks |
| Bholahat | orchard | 8 old blocks on the Mahananda |
| Rohanpur | station | Where the mango train starts. Arots |
| Nachole | barind | Station, 4 old and 4 young blocks |
| Niamatpur | barind | 4 old, 4 young blocks |
| Porsha | barind | Home. 4 old, 4 young blocks on the highest ground |
| Sapahar | haat | The Amrapali haat: 10 arots, courier |
| Naogaon | town | Station, courier |

`AREA` in `reference/missions/world.js` groups them in four areas for the big jobs: rajshahi, chapai, barind, naogaon. The props that make each place are in `furnish()` in `reference/lookdev/scene.js`.

## Rules

- **Who can go where.** On foot: dry ground and up to 1.5 m into shallow water. Vans: roads at full speed, dry fields and the orchard floor at 40%. `CAN` in `scene.js` has the tests.
- **Rivers rise** through the year by `LEVEL`. Beels fill in the rains. Roads over water become bridges: the ribbon code in `scene.js` lifts them.
- **The border** comes from ground ids over 127. Land beyond it is drawn, but nobody can enter it. A whistle blows at 20 m and the van slows and turns round. No guards, no chase.
- **Rails** are drawn from `rails.json`. Vans cross them at level crossings only, where a road meets the line.
- Places, roads, rails and rivers are real. Arots, sheds, stalls, orchard blocks and the machans are placed for the game.

## Filling the land

Nothing on land is stored but orchard blocks. Place props by a hash of cell position and ground type, as `scene.js` does, so every player sees the same trees. Keep `hides()`: a prop may not stand where it would cover playable ground from the camera. Orchard trees are the exception, because they are the ground you play on: their canopy is cut instead, with `cutMat` in `look.js`.
