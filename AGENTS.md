# Madhumas: rules for Codex

Build a browser game from the files in this folder. Read `handover/02-milestones.md` first, then the other handover files as each milestone needs them.

## Must hold at all times

- **Runs fully in the browser.** Static files only. No server, login, install, database or paid service. It must work from GitHub Pages in a subfolder.
- **Build first, test last.** Every milestone but the last is for building. Do not write unit tests, end-to-end tests, screenshot checks or benchmarks before then. Before each push, only confirm that the build finishes and the page opens and plays without console errors.
- **Always playable.** Every push to `main` is a game the owner can open and play. Never leave a half-built screen reachable: hide it until it works.
- **Keep going.** Do not stop to ask. Take the simplest reading, write it in `handover/STATUS.md`, and carry on.
- Show a small `tanziro.com` link in the bottom right corner on every screen, always, including menus, pause and the share card. Style: `.mark` in `reference/ui/pixel.css`.

## Stack

- Vite, TypeScript (strict), Three.js 0.187.0 pinned, `WebGLRenderer` with GLSL. No WebGPU, no physics library, no UI framework.
- DOM and CSS for all UI. Port `reference/ui`. Do not draw UI in WebGL.
- Custom motion at a fixed 60 Hz step, with drawing interpolated between steps.
- `src/sim` and `src/jobs` never import Three.js, so they can be saved, resumed and tested.
- Every number a designer may change goes in `src/tuning.ts`, with the unit in the name. `reference/missions/tuning.js` is the start of it.

```
src/main.ts        boot, loop, screens
src/tuning.ts      all numbers
src/sim/           movement, collisions, traffic, needs, weather
src/jobs/          generator, run, rng, save (port of reference/missions)
src/world/         loading and lookup
src/render/        terrain, props, characters, light, fog, camera
src/ui/            pixel kit, HUD, screens, text.en.ts
src/audio/
public/            world data and models, loaded at run time
```

## Publishing

- Build into `/docs` on `main` with `base: './'` and an empty `docs/.nojekyll`. GitHub Pages serves `main` + `/docs`.
- Push straight to `main` after every milestone, and more often if the page still plays. Never use GitHub Actions.
- Keep the handover files out of `/docs`.

## Look

- World: flat-shaded low poly, vertex colours, one shared material, calm natural colours, no texture images. Port the colours and shaders from `reference/lookdev/look.js` as they are.
- UI: pixel art. One UI pixel is 2 CSS px. Only the type sizes in `pixel.css`. Stepped corners, no rounded corners, no blur, no gradients, no italics. Panels stay small and hug their content. Text is centred on the visible face of its panel: see `handover/04-look-and-ui.md`.
- Mustard marks the one main action on a screen. Red means danger only.
- Do not add decoration, extra colours or glow.

## The world must feel big

- At least 70% of the frame must be ground the player can enter, in normal play. Lean the camera toward open ground.
- Do not scale the map or narrow the ways through it.
- Never show an empty frame: in any view at least six things are visible besides open ground.

## People

- Nobody is hurt and nobody is armed. You stop a night picker with a lamp, a whistle or by standing in the gap.
- The night pickers are an invented gang with no name, party, faith or badge. They can be switched off (`run.pickers`); off means never drawn and never named.
- No real police, official, agency, firm or politician does harm or appears. The calendar check at the haat gate is a neutral clerk and can be switched off in pause.
- Aratdars, beparis, crews and growers are skilled people at work. No jokes about poverty or cheating traders; the game shows dhalta as a rule of the market, not a villain.

## Performance targets (checked in the last milestone, but build with them in mind)

- Phone: 60 fps, at most 120 draw calls and 200k triangles. Laptop: 250 calls, 600k triangles.
- Instance everything that repeats. Three detail levels for anything common. Pool anything short-lived. Nothing allocates per frame.
- First playable view within 5 MB.

## Known traps

- Use `THREE.Timer`, not `Clock`; `PCFShadowMap`, not the soft variant.
- Models have the front at +Z and the origin where they touch the ground or water.
- Some model parts are spare and must start hidden: `lower_sit`, `hat_mathal`, `hat_gamcha`. Tree overlays (`_bloom`, `_fruit`, `_ripe`, `_bags`) are separate models at the tree's own place and turn.
- The chunk planes hold distance to the water's edge, not height. Above 128 is water. Use `edge()` in `world.js` for drawing and for movement, so what looks like water is water. Never cache walkable ground across a phase change.
- Trees come from `baganTrees()`, never from the chunks. Their ids `place:block:n` are what the save stores.
- Orchard canopies are cut with `cutMat`, never faded with alpha, and never hidden by `hides()`.
- Shown kilometres are game metres / 100. Shown km/h is game m/s x 3.6. One game hour is 30 s by day, 20 s by night.
- A maund is not always 40 kg: every price shown must say kilos and a price a true kilo.

## Open Bengal

This game will become a trade in Open Bengal (`../open-bengal`). Keep every rule in `handover/for-cousins/OPEN_BENGAL.md` from the first milestone: relative paths, `data-act` names, the family save under `madhumas`, save on `pagehide`, one pocket in `run.money`, **never use the K key**, the player loaded as `farmer_man` or `farmer_woman`, stay in the page, one way back on the pause card with the lower left free, class `mark`, `public/` under 10 MB. `handover/07-open-bengal.md` says how. Reuse the sister games' code it lists before writing new.

## Keep this file current

Write `handover/STATUS.md` after every milestone: done, changed from the plan, next. If you resume after a break, read it first.
