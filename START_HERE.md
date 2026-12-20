# Madhumas

Own a mango orchard in Rajshahi: care for the trees from bud to harvest, pick each variety on its legal day with a bamboo kota, and sell at the haat, where the biggest price called is often not the best for a kilo. Jobs never run out, the seasons never end, and the dues come every Bhadra.

The name is the Bangla name for Jaishtha, the honey month, when the mangoes come: মধুমাস. It sits in one place in the code (`reference/ui/game.js`), so it is easy to change. Other names that fit: Kota (কোটা), the picking pole; Aam Panjika (আম পঞ্জিকা), the mango calendar.

## Start Codex

1. Open this folder in Codex: `C:\Users\tanzir\Desktop\game-stack\rajshahi`. It reads `AGENTS.md` by itself.
2. Make an empty GitHub repo called `madhumas` and tell Codex its address if it asks.
3. Paste:

```
Read AGENTS.md, then handover/07-open-bengal.md, then handover/02-milestones.md. Reuse the sister games' code that 07-open-bengal.md lists before you write anything new. Build milestone 1 now and push it to main so I can play it on GitHub Pages. Then carry on through milestones 2 to 7 without stopping, pushing each one. Do not write tests or polish checks until milestone 8. After each push, tell me the link, what I can play now, which files you reused, and anything you changed from the handover.
```

For a long unattended run, put the same text after `/goal`.

4. After milestone 1 you can open the page, walk your Khirsapat trees at Puthia on 30 May and pick them with the kota when the branch rests.

## See the target before any code

From this folder run `npx serve .` and open:

- `reference/ui/index.html`: 26 game screens, 5 phone layouts and the pixel kit, as live HTML and CSS
- `reference/lookdev/index.html?shot=harvest`: the 3D look, drawn by the real engine. Other shots: title, kota, bloom, storm, bags, haat, weigh, train, night, road, courier, padma, temple, barind

Figma: https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi

## Joining Open Bengal later

This game is built on its own and joins Open Bengal afterwards, as the mango grower's trade at Rajshahi. It already keeps Open Bengal's contract, `handover/for-cousins/OPEN_BENGAL.md`. When it is done, in the Open Bengal folder, tell any coding agent: `Read ADDING_A_GAME.md and add rajshahi to Open Bengal.` `handover/07-open-bengal.md` has its `cousin.json` and adapter drafted.

## What is here

| Folder | What |
|---|---|
| `AGENTS.md` | Rules Codex follows |
| `handover/` | Game, milestones, world, look and UI, jobs and saves, things in the world, Open Bengal, credits, open gaps, research |
| `handover/screens/` | Every screen as a PNG |
| `public/world/` | The baked Rajshahi mango belt: land and water chunks, 21 places, roads, rails, rivers, border |
| `public/models/` | 95 GLB models and their manifest |
| `reference/ui/` | The UI to port |
| `reference/missions/` | The orchard, the market, the endless job generator, scoring and save code to port |
| `reference/lookdev/` | Terrain, orchards, light, fog and props to port |
| `handover/tools/` | Scripts that made the world, models and pixel art |

Music and sound effects are not included. Milestone 7 covers them.
