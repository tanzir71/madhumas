# Open gaps

| Gap | What to do |
|---|---|
| No number has been playtested. The kota's sway, the dues, the prices, the storm drop and every time limit are guesses that only a bot has played | Balance in the last milestone. Change `tuning.js`, never the logic |
| The dues were tuned by bot: a careful bot pays 98 to 100%, a careless one 0 to 22%. People will sit between, and nobody knows where | If a first season is lost more than half the time, lower `START.dues` first |
| Prices sit between the 2024 and 2026 reports. 2025 and 2026 were slump years, with Khirsapat at Tk 1,200 to 1,600 a maund, below the game's ordinary year | The bumper year is close to 2026. Keep it if the game feels too rich |
| The price curve through a variety's season, the hour curve at the haat and the push odds are invented | Playtest |
| Dhalta ranges per haat are from Kansat reports (55 to 56 kg) and guesses for the others | Ask a grower at each haat if the game is shown locally |
| The kg desk does not exist. It stands for the division's ruling that a maund is 40 kg, which growers say is not kept | Say so on the credits screen. Already written |
| The mango train's order and times between Rohanpur (16:00) and Rajshahi are invented. The game skips Nachole's real line layout and puts it on the same run | Fine for a game. Do not quote them as a timetable |
| The train ran each year from 2020 to at least 2024. Whether it ran in 2025 and 2026 was not confirmed | Keep it. It is the big job players will remember |
| The export rules (bags, 200 g, no spots, 45 days without spray) are the game's, modelled on what buyers ask | Do not present them as law |
| Courier names, aratdar trading names and every job giver's name are invented. Check no real firm shares a name before release | Search each name in `market.js` and `generator.js` once |
| The lease job's bloom count and bid are simplified. Real leases often run several years and are paid in parts | Playtest. The off-season screen offers three seasons |
| Night pickers are an invented gang. Orchard theft at harvest is real, guarding from a machan is real, nobody in the game is hurt or caught | Keep it that way. Keep the off switch |
| The calendar check at the haat gate is a game version of the district's warning of legal action. No real officer or agency appears | Keep it neutral and switchable in pause |
| Bangla text has not been checked by a reader: place names, variety names, the Bangla dates on the calendar strip | A reader from Rajshahi before release. All Bangla is in `text.en.js`, `tuning.js` and `places.json` |
| Ground height comes from SRTM via terrain tiles, which counts tree canopy as ground in dense orchards | Height is stored in 0.4 m steps. If a block looks lumpy, flatten the ground under it in the reader |
| Orchard land comes from tree cover near orchard villages, not from orchard maps. Old orchards are 15% of the land, young ones 7%. Some may be village groves | Good enough to play. Real orchard polygons would be better |
| Borders are approximate: the line from Overture's division data | Not for navigation. Already on the credits screen |
| The Padma is drawn 490 m wide at Rajshahi; the real river with its chars is several kilometres wide in the rains | That is the lens at 1 : 3.3 plus a dry-season channel. Fine |
| The Puthia temple postcard frame is 53% playable ground, under the 70% rule, because the Rajbari ponds surround it | Treat it as a postcard, not play. Every play frame is 81% or more |
| Fruit overlays on trees are a fixed cloud of clusters. On the same tree, fruit does not disappear one by one as it is picked | Hide clusters in order by a per-tree count. The look reference does not |
| Sprites `v_mango_fall` and `i_mango_old_fruit` read as dots at their own size | Redraw on the 12 x 12 grid if they are used on screens |
| Varieties grown, yields per tree (old 60 to 170 kg, young 10 to 12 kg) and ripening days are rough, from general knowledge | Fine for a game |
| Music and sound are not made | Milestone 7 |
| Open Bengal's `icons.js` has no mango icon | Copy it from this game when it joins. See `07-open-bengal.md` |
