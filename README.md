# Madhumas · A mango farming game in Rajshahi, Bangladesh

[Play Madhumas](https://tanzir71.github.io/madhumas/) on a phone or computer. The game runs in your browser.

It’s 30 May in Puthia. The Khirsapat mangoes are ready. Walk under a tree and watch the branch. When it rests, pull with your bamboo picking pole, the kota. A clean catch goes in the net. A fall can bruise the fruit.

Move with **WASD** or the arrows, hold **Shift** to run and press **F** when the marker rests in the middle. Press **E** to empty the net. Let the sap drain for ten seconds to keep the best grade. Each pull represents a cluster of mangoes. Four full nets fill a 100 kg jhuri. On a phone, use the stick and action buttons.

## About me

I’m [Tanzir Rahman](https://tanziro.com). I make browser games about places and livelihoods in Bangladesh. In [Two Leaves](https://github.com/tanzir71/two-leaves) you pick tea in Sylhet. In [Rangamati](https://github.com/tanzir71/rangamati) you ferry people across Kaptai Lake. For Madhumas, I wanted to put the player on both sides of a harvest decision. When should you take a mango off the tree, and what is a fair price for a kilo?

## Development

Use Node.js 24 and run `npm ci`, then `npm run dev`. The production build uses `npm run build`. GitHub Pages serves `docs/` on the main branch. The game uses Vite, TypeScript and Three.js.

[Map sources and credits](handover/credits.md) · [Milestones](handover/STATUS.md)

The map draws on OpenStreetMap, Overture Maps, ESA WorldCover, EC JRC/Google and Mapzen terrain. Distances, harvest dates and market rules are adapted for play.
