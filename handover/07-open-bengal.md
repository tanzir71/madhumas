# Joining Open Bengal later

Build Madhumas as a game of its own. Later it becomes a trade in Open Bengal, the owner's one country made of his games: you ride a bus to Rajshahi, get down, and become a mango grower with the same face and the same purse. Open Bengal is at `C:\Users\tanzir\Desktop\game-stack\open-bengal`. It already lists this game in its `ADDING_A_GAME.md` as waiting to join, nearest stop `rajshahi`, to be brought in by its parts B and C.

**Nothing in this game imports from Open Bengal, links to it or knows about it.** Keep the contract below and the joining takes two small files and a few minutes. Break it and someone rewrites this game later.

The contract itself is `handover/for-cousins/OPEN_BENGAL.md`, copied from Open Bengal unchanged. This file says how this handover already keeps each rule, and what Codex must keep.

## The twelve rules, and where each is kept

| Rule | How Madhumas keeps it | Codex must |
|---|---|---|
| 1. The family build | `AGENTS.md`: Vite, strict TypeScript, Three.js 0.187.0, `/src/main.ts` from `index.html` | Add no run-time package. Use `<script type="module" src="/src/main.ts">` |
| 2. Relative paths | `world.js` and `scene.js` load by relative paths: `../../public/world/` in the reference, `./world/` in the game | Never start a fetch path with `/` |
| 3. `data-act` names | `screens.js` has them: `new`, `resume` on the title, `start` on the new run screen, `play` on pause. Full list in `04-look-and-ui.md` | Keep every name. No screen in play shows `new` without `play` |
| 4. The whole run is plain JSON, two slots | `save.js` is the family's save: `madhumas.run.a`, `.run.b`, `{ v, n, sum, body }` | Port it as it is. Keep everything that matters in the run. Resume somewhere safe (`safePose`) |
| 5. Save on `pagehide` | `save.js` listens for it | Keep it |
| 6. One pocket | `run.money`, in taka. A new run starts with Tk 9,000 | Keep all money in that one number. Gear is bought from it |
| 7. K is never used | No key in `01-game.md` is K | Do not bind K, not even in settings |
| 8. The player by name, man and woman | `farmer_man` and `farmer_woman` in `public/models/manifest.json`, both with `head`, `arm_l`, `arm_r`. `newRun({ who })` keeps the choice in `run.who` | Load the player by these names. Keep the nodes |
| 9. Stays in its page | Nothing in the handover navigates away | No `location.href =`, no `window.open`, no `parent` |
| 10. Pause: one way back, lower left free | Screen 26: one mustard `Keep playing` (`data-act="play"`), and the side panel stops at 616 px so the lower left shows the world | Keep that space empty |
| 11. `tanziro.com` has class `mark` | `.mark` in `pixel.css`, on every screen | Keep the class |
| 12. Light | `public/` is 6.9 MB: world 2.6, models 4.3 | Load only the nine chunks around the player and the models in view first, then the rest. Music and the far map after the first playable view. Stay under 10 MB |

## Also kept

- **The same family.** Pixel kit, fonts, colours, icons and the people's model kit are the sister games'. Reuse their code (list below) instead of writing new.
- **A real place, with its spot.** 0, 0 is 88.030 E, 25.250 N. 1 game metre is 10 real metres in the countryside and about 3.3 at a place's centre. `reference/missions/lens.js` turns any game position into longitude and latitude exactly: `lens.toLonLat(x, z)`.
- **Names that do not change:** storage key `madhumas`, the `data-act` names above, `farmer_man` and `farmer_woman`, the place keys in `places.json`.
- **One line for what to do** and three keys, ready for `cousin.json` below.
- **Progress in plain fields:** `run.jobIndex`, `run.stage`, `run.stageProgress`, `run.day`, `run.season`, `run.stats.kgSold`, `run.money`.

## Keep these fields in the run

Open Bengal's adapter reads them. Rename none.

| Field | What |
|---|---|
| `money` | The one pocket, taka |
| `pose` | `{ x, z, ry, on }`: where the player stands, in game metres, and `foot` or a vehicle |
| `safePose` | The last quiet spot, same shape |
| `who` | `man` or `woman` |
| `season`, `day`, `hour` | The calendar. `DAYS[day].date` is the date |
| `job`, `stage`, `stageProgress`, `jobIndex` | The job in hand |
| `stats` | `jobs`, `kgSold`, `kgPicked`, `dhaltaKg` |

## What Open Bengal will write

Drafts, so whoever joins it only checks them. They live in Open Bengal, not here.

`src/cousins/rajshahi/cousin.json`:

```json
{
  "id": "rajshahi",
  "order": 9,
  "job": "Mango grower",
  "place": "Rajshahi",
  "bn": "রাজশাহী",
  "goal": "Pick mangoes on their day and sell by the true kilo",
  "keys": [["F", "Pull when it rests"], ["E", "Empty the net, load, sell"], ["M", "Chart and calendar"]],
  "icon": "mango",
  "pin": [88.6, 24.37],
  "stops": ["rajshahi", "chapai", "natore"],
  "first": ["new", "start"],
  "pause": "play",
  "source": { "folder": "../rajshahi", "onOwnersPc": "C:\\Users\\tanzir\\Desktop\\game-stack\\rajshahi", "repo": "", "commit": "", "live": "" },
  "saveKey": "madhumas",
  "person": { "m": "farmer_man", "f": "farmer_woman" }
}
```

`order` is the next free number at the time. Open Bengal's `icons.js` has no `mango` yet: copy it from this game's `reference/ui/icons.js`, 12 x 12, as its rules say.

`src/cousins/rajshahi/adapter.ts`:

```ts
// Madhumas. Its map swells around its places; lens.js undoes that exactly.
import { adapter, country, pocket } from '../../life/roles'
import { lens } from '../../../places/rajshahi/src/jobs/lens'
export default adapter({
  money: pocket('Tk', (r) => r, 'money'),
  at: (r) => country(...lens.toLonLat(r.pose.x, r.pose.z)),
  when: (r) => `Season ${r.season}, ${['10 Feb', '24 Feb', '12 Mar', '5 Apr', '22 Apr', '8 May', '15 May', '22 May', '25 May', '30 May', '10 Jun', '15 Jun', '24 Jun', '5 Jul', '15 Jul', '10 Sep'][r.day]}`,
  lead: (r, who) => void (r.who = who === 'm' ? 'man' : 'woman'),
  now: (r) => (r.job ? { text: 'Follow the gold line to the next stop', key: 'M' } : { text: 'Your trees are the first card on the board', key: 'E' }),
  progress: (r) => [r.jobIndex, r.stage, r.stageProgress, r.day, r.stats.kgSold],
})
```

The path to `lens` is wherever `npm run places` copies this game's `src/jobs/lens.ts`. Port `lens.js` to that name.

## Code to take from the sister games

Look here before writing a file. Copy it, write where it came from on its first line, change what this game needs. The folders are beside this one; the repos are on GitHub under `tanzir71`.

| Need | Take |
|---|---|
| Pixel kit, typed | `../sylhet/src/ui/pixel.js`, `parts.js`, `pixel.css`, `icons.js`, `hud.ts` |
| Keyboard, touch stick, pad | `../sylhet/src/ui/input.ts` |
| Settings, remapping | `../ambulance/src/ui/settings.ts` |
| Share card | `../ambulance/src/ui/share.ts` |
| Export and import saves | `../kolkata/src/ui/export.ts` |
| Save, random numbers, generator shape | `../sylhet/src/jobs/save.ts`, `rng.ts`, `run.ts` |
| Driving a van | `../ambulance/src/sim/van.ts`, `drive()` |
| Traffic that keeps left | `../ambulance/src/sim/traffic.ts` |
| Walking | `../sonargaon/src/sim/walk.ts` |
| Keeping open ground in the frame | `../sylhet/src/render/framing.ts` |
| Far versions of models, people at a distance | `../sylhet/src/render/lod.ts` |
| Rain, storm, day to night | `../sylhet/src/sim/weather.ts` |
| Music and sound made in the browser | `../sylhet/src/audio/music.ts`, `../ambulance/src/audio/sound.ts` |
| Playing offline | `offline.mjs` in `../ambulance` |

## Checking it

In the last milestone, from the Open Bengal folder: `node handover/tools/check-cousin.mjs ../rajshahi`. Every line marked FIX is a broken rule here. Fix it in this game, then run it again until it says "fits".
