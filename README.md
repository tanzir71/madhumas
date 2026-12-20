# Madhumas · A mango farming game in Rajshahi, Bangladesh

[Play Madhumas](https://tanzir71.github.io/madhumas/) on a phone or computer. The game runs in your browser.

In Madhumas (মধুমাস), your orchard has to earn its keep by Bhadra. Choose a home in Puthia, Shibganj or Porsha. Start at the first buds in February or jump to the 30 May harvest. On the road, find work in 21 places across the Rajshahi mango belt.

## A first harvest

Choose **New run**, **Puthia**, then **30 May harvest**. The Khirsapat mangoes are ready. Walk under a tree and watch the branch. When it rests, pull with your bamboo picking pole, the kota. A clean catch goes in the net. A fall can bruise the fruit.

Move with **WASD** or the arrows, hold **Shift** to run and press **F** when the marker rests in the middle. Press **E** to empty the net. Let the sap drain for ten seconds to keep the best grade. Each pull represents a cluster of mangoes. Four full nets fill a 100 kg jhuri. Use **Q** to find another ripe tree. On a phone, use the stick and action buttons.

Walk to the van marked on the chart. Press **E** to load and again to ride. Steer with **A** and **D**, accelerate with **W** and brake or reverse with **S**. At Baneshwar haat, press **E** to hear the offers. Compare the price for a true kilo. A higher quote can buy a heavier maund. Press **P** to ask for 2 kg less or **F** to sell.

## A season in the mango belt

| Task | Controls |
| --- | --- |
| Spray or bag a tree | Hold F |
| Hang a trap or water a basin | T or W |
| Read the local job board | J |
| See the road chart or harvest calendar | M or C |
| Call the crew or catch a basket | Q or Space |
| Light the lamp or whistle during a night watch | L or Space |
| Gather fallen fruit for the pulp buyer | Hold G |
| Buy food, diesel or repairs by a board | R |
| Pause, change settings or end the day | Esc |

Work through the season at your own pace. The board includes mango train shipments, courier orders, truck loading and crop leases. Pay the dues each September to keep your marks. A third missed payment ends the run.

Progress stays in the browser. You can return to a saved run, export past results and save a score card as a PNG. After the first visit finishes caching, you can open the same link offline.

## About me

I’m [Tanzir Rahman](https://tanziro.com). I make browser games about places and livelihoods in Bangladesh. In [Two Leaves](https://github.com/tanzir71/two-leaves) you pick tea in Sylhet. In [Rangamati](https://github.com/tanzir71/rangamati) you ferry people across Kaptai Lake. For Madhumas, I wanted to put the player on both sides of a harvest decision. When should you take a mango off the tree, and what is a fair price for a kilo?

## Development

Use Node.js 24 and run `npm ci`, then `npm run dev`. The production build uses `npm run build`. GitHub Pages serves `docs/` on the main branch. The game uses Vite, TypeScript and Three.js.

### Checking a build

Run `npm test` for the missions, balance and game rules. Use `npm run framing` to sample the camera in ten places. To check the production build, start `npm run preview -- --port 4196` after building. In another terminal, run `npm run play` for the 60-second phone and desktop sessions, `npm run situations` for saved games and `npm run engines` for the browser checks. These scripts use Playwright's Chromium, WebKit and Firefox builds. The browser checks also use local Chrome and Edge installations.

[Map sources and credits](handover/credits.md) · [Milestones](handover/STATUS.md)

The map draws on OpenStreetMap, Overture Maps, ESA WorldCover, EC JRC/Google and Mapzen terrain. Distances, harvest dates and market rules are adapted for play.
