# Look and UI

Two layers that stay separate: a calm low-poly world, and a crisp pixel-art interface on top. The kit, the fonts, the colours and the people are the same as in the sister games, on purpose: this game will become a trade in Open Bengal, and the player must not see a seam.

Figma: https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi

| Page | What | Link |
|---|---|---|
| Screens | 26 desktop screens, 1440 x 810 | [Screens](https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi?node-id=0-1) |
| Phone | 5 layouts, 844 x 390 | [Phone](https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi?node-id=4-25) |
| Pixel kit | Colours, type, panels, 7 controls, 8 HUD parts and 68 icons as components, sprites | [Pixel kit](https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi?node-id=4-26) |
| Asset kit | All 95 models, rendered by the engine | [Asset kit](https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi?node-id=4-27) |
| Renders | 15 engine frames with their playable share | [Renders](https://www.figma.com/design/OkLDcSr9nl6iXHMJWcW2IZ/Rajshahi?node-id=4-28) |

The same screens are live HTML in `reference/ui`. **Where Figma and the HTML differ, follow the HTML.** PNGs are in `handover/screens`. Words and numbers on them come from the real generator and market (`handover/tools/ui/uidata.mjs` writes `reference/ui/data.json`).

## The pixel UI

Port `pixel.css`, `pixel.js`, `parts.js` and `icons.js`. Take markup from `screens.js`. Sylhet's typed port is at `../sylhet/src/ui`: copy it rather than port from nothing.

- **Grid.** One UI pixel is 2 CSS px. On screens under 900 px wide, keep 2 px and use the phone layouts. Over 2,200 px wide, scale the whole UI by 1.5 or 2, nothing between.
- **Size.** Panels hug their content. Make room by cutting words, not by growing the panel. In play the HUD is four small corner pieces and one strip, nothing else.
- **Type.** Jersey 10 at 18.667 for detail, 37.333 for scores and card titles, 56 for page titles, 74.667 for the final score. Jersey 15 at 27 px for names, labels and buttons. These sizes land on whole pixels. Use no others.
- **Other scripts.** `bangla()` draws a bold font at 14, 16, 18 or 20 px, keeps only solid pixels and scales them up. Cache the result per string. Always set `aria-label`.
- **Panels.** `panelCss()` gives nine 9-slice borders: ink, paper, line, pick, slot, mustard, red, teal, mint. Generate once at start. The frame is drawn 12 px deep and takes 8 px of layout.
- **Vertical centring.** Centre text on the face you can see. Flat panels (ink, line, pick, slot) get equal padding above and below. Bevelled ones (paper, mustard, red, teal, mint) get 4 px more below, because the lip eats 4 px. `pd()` in `parts.js` does this. Put text in a flex row, never as bare inline text. `check-centring.mjs` passed on all 91 one-line panels.
- **Buttons, chips and one-line tags** are 38 to 42 px high. A score pop is a small ink tag for about a second, not a banner.
- **Icons** are 24 px, drawn on a 12 by 12 grid. 68 in `icons.js`, 13 of them new for this game: mango, scale, train, box, bag, spray, dog, calendar, tree, bug, kota, van, sack.
- **Sprites** are made from the 3D models and always shown at their own size, so one sprite pixel is 2 px. Never scale them.
- **Motion.** Steps, not easing: 2 to 4 frames for a press, a blink or a panel opening. Numbers count up in steps.
- **`data-act`.** Every button and menu line that starts, resumes or leaves play has a `data-act` name in `screens.js`: `new`, `resume`, `calendar`, `runs`, `settings`, `man`, `woman`, `home-puthia`, `home-shibganj`, `home-porsha`, `start`, `back`, `go`, `play`, `quit`. Keep them exactly: Open Bengal presses them by name.
- **Clear type.** A setting that swaps the pixel fonts for a plain one at 16 px and up.

| Colour | Hex | Use |
|---|---|---|
| ink | #0E2A2E | Panels, outlines |
| raise | #1B464A | Insets |
| paper | #F1EDDD | Cards, main text |
| shade | #CFC7A6 | Lower edge of paper |
| muted | #A3BDB5 | Second text on ink |
| muted on paper | #4F6966 | Second text on paper |
| mustard | #F0B32E | The one main action, rewards, today on the calendar |
| red | #E2502F | Danger only: storms, a maund of 48 kg or more, a mark lost |
| teal | #1E7A78 | Water on the chart, the best price a kilo |
| mint | #86C5AE | Safe, filled, a variety that is open |
| sky | #58B0D0 | The set phase on the calendar |

**Watermark.** `tanziro.com` in the bottom right of every screen, 24 px from the side and 12 px from the bottom, 80% opacity with a faint dark edge so it reads on any ground. Class `mark`. It links to https://tanziro.com. The chart window sits above it.

### Parts of the playing screen

| Part | Where | Holds |
|---|---|---|
| Place sign | Top left | The place in Bangla and Latin, one line: what it is, the date, the hour |
| Calendar strip | Top left, mornings only | The 16 played days. Today mustard, storms red, Eid week |
| Job strip | Top middle | Job number, what to do, one line with the clock, one amount with a bar |
| Score | Top right | Score and streak |
| Who is with you | Under the score | Faces of the crew or the buyer, only while someone is with you |
| State | Bottom left | Strength, diesel, the van. One big number (kg in the jhuri, km/h), one bar, one line that says what to do next |
| Chart window | Bottom right | 496 m across. Mustard is where to go, red a storm or a picker |
| Keys | Bottom middle | Up to four, only the ones that work now. Fades after 20 s without change |
| Sway | Over the branch | The kota's target and the resting moment, drawn so it can be played by eye |
| Ropes | Over the tree | One mark per rope basket with its fill, when the crew is aboard |
| Edge tag | Screen edge, at the height of the thing | A truck jam ahead, the pulp buyer, a picker off screen |

## The 3D world

Port from `reference/lookdev`: `look.js` holds the palettes, the moods, the fog, the lamp and the water shader. `scene.js` draws terrain, roads, rails, orchard blocks, overlays and props. `shots.js` has 15 game moments.

- **Camera:** orthographic, offset (1, 1, 1), looking toward -x, -z. Screen right is +x -z. The player sits away from the nearer edge so the frame fills with ground they can enter.

| Doing | View height |
|---|---|
| Picking with the kota | 17 m |
| On the scale | 16 m |
| Bagging, the tarp | 22 to 28 m |
| The orchard, a crew | 28 to 34 m |
| A storm | 36 m |
| The haat, a night watch | 40 m |
| The road | 44 m |
| The Barind, the Padma | 52 to 56 m |

- **The cut canopy.** An old mango tree is wider than the view at 17 m. Any tree canopy between the camera and the player is drawn with `cutMat`: a 4 x 4 screen-door pattern that shows half of it. The trunk stays whole. Never fade it with alpha.
- **Tree overlays.** Bloom, fruit, ripe fruit and bags are separate models at the tree's own place and turn (`STAGE` and `OVER` in `scene.js`). The day's phase and the tree's state choose them.
- **Moods:** day, dawn, morning fog, dusk, night, storm, in `MOOD`. Dawn and dusk are calm, not orange. Blend between them over 20 s. A nor'wester turns the north-west sky brown 90 s before it arrives.
- **Colours** are muted on purpose: no warm, saturated grass or red Barind earth. `BIOME`, `FLOOR` and `WATER` in `look.js`. The orchard floor changes with the phase.
- **The lamp** at night is a circle of light, 9 m. Outside it people are dark shapes, still readable.
- One sun, one shadow map that follows the camera and snaps to its texels. Fog is a ring on the ground around the player, not depth fog.

| Shot | Playable share |
|---|---|
| title, harvest, kota, bloom, storm, bags, haat, weigh, train, night, barind | 93% to 100% |
| road, courier | 91%, 99% |
| padma | 81% |
| temple | 53%. The Puthia ponds surround the temple: a postcard, not play |

### Models

95 models, 54,303 triangles, 4.25 MB. `public/models/manifest.json` lists each one's size, parts and sockets.

- **People** come as a man and a woman of the same family as the sister games: `farmer_man`, `farmer_woman`, `picker`, `picker_woman`, `aratdar`, `bepari`, `clerk`, `night_picker`. Jointed at hips, shoulders, waist and neck. Nodes `head`, `arm_l`, `arm_r` are there for Open Bengal's dressing. Seated people swap `lower_stand`, `leg_l` and `leg_r` for `lower_sit`. `hand_r` holds the kota, a jhuri or the lamp.
- **Trees** have parts `trunk` and `canopy`: `mango_old`, `mango_old_b`, `mango_young`. Overlays: `_bloom`, `_fruit`, `_ripe`, `_bags`.
- **Vehicles** have `cargo` sockets for jhuris and crates: `cycle_van`, `motor_van`, `pickup`, `truck_mango`, `loco`, `luggage_van`.
- **The orchard and the haat:** `kota`, `jhuri`, `jhuri_empty`, `crate_stack`, `sort_tarp`, `machan`, `pump`, `pump_house`, `arot`, `platform_scale`, `mango_heap`, `box_mango`, `courier`, `haat_sign`, and the places: `temple_puthia`, `mosque_bagha`, `mosque_sona`.
- One double-sided vertex-colour material with shading baked in. Keep it to one material.
- New models: add to `handover/tools/models/rajshahi.py` in the same style and run `build_assets.py`.

The look reference is not optimised. Treat it as the picture to match, not the way to draw it.
