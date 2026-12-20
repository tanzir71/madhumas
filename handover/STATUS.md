
## 1. Pick Khirsapat mangoes at Puthia

Built the 30 May orchard with the supplied map, shaders, canopy cut, pixel kit, kota, sap and grades. Reused Sylhet's input, framing, map, HUD, RNG and model detail code, and Sonargaon's walk. The public game is tanzir71/madhumas. About me lives in the README.

One pull represents a cluster of 25 fruit so four nets can fill a jhuri. E sends each net to the tarp and drains it automatically. A second E during draining packs early. The first release uses only the home block. Build and browser play passed.

Next is the road, market and saves.

## 2. Drive to the haat, compare ten calls and save the run

Added person, seed and three homes, van loading and driving, mixed traffic, gate queues, services, prices, bargaining, slips, pause, run history and local backups. Reused Ambulance van and traffic code, Sylhet save slots, Kolkata file export and the mission market and run logic. Build and Chromium play passed.

The first start is still 30 May. The gate queue and service counter use the board as their centre. The share card is in the run-ended screen until PNG export in milestone 7. Music and calls come then. Import merges past scores only.

Next is the full calendar and orchard care.

## 3. Grow through sixteen days and settle the season

Added the season start, morning card, calendar, spray and traps, bagging, water, changing tree overlays, softening, marks, settlement and gear. Used the mission calendar and Sylhet run and HUD patterns. Build and browser play passed.

30 May remains a quick start. Water can also be started on the touch pad. New young rows use a spare young block in Porsha. Sleep advances from the pause card or calendar.

Next is the job board and chart.

## 4. Take orchard and delivery jobs across 21 places

Ported the supplied generator, world sites, lens, RNG and job text. Added offer selection, eight job types, road twists, timers, stage saves, the map and transfer cut. Reused Sylhet's jobs, board and route overlay code. Build and Chromium play passed.

J opens the nearest board from anywhere. Long transfers move the player and van together. Contract fruit is accounted for separately from the player's fruit and contract tools are lent. The supplied landmarks and roads are in the streamed scene.

Next is storm, watch and crew play.

## 5. Watch the orchard, catch crew baskets and gather storm drop

Added a 90 s forecast, changing daylight, hail and rain, crop damage, early notes, pulp sales, night shifts, lamp, whistle, gap, dog and crew basket timers. Reused Sylhet's weather and crew patterns and the mission storm and can rules. Build and Chromium play passed.

The free watch starts at the current post. Contract watches use the block's machan. The crew sheet is a timed catch with Space. The warning uses the fog and a countdown. A quiet watch has storm drop and a goat.

Next is train, truck, export, lease and courier work.

## 6. Bid for crops and deliver by courier, train or truck

Added all five remaining contracts, the station clock, porter, morning train proceeds, packhouse checks, courier cutoff, buyer loading, bloom counting and bids. Reused the generator and market formulas and the Sylhet offer UI. Build and Chromium play passed.

The reference generator picks two sources per truck. The board adds a third if there is an eligible nearby orchard. Export grading uses a seeded sample with a sorting deduction. Leases deliver one crop at harvest. The bold slot prefers a valid big job outside the last two areas.

Next is sound, settings, offline play, share PNG and the phone finish.

## 7. Add four scores, phone controls, settings and offline play

Adapted Sylhet's four Web Audio scores and key bindings, Ambulance settings, offline builder and PNG share card, plus the reference credit copy. Added synthesized effects, safe areas, easy hands, clear type, reduced motion, colour-safe warnings, remapping and a landscape suggestion. Instancing and three model detail levels use Sylhet's geometry simplifier. Updated site metadata and the README. Build and Chromium play passed.

The haat calls are musical cues with written offers. No recorded voices or external audio. The offline cache fills after entering the page.

Next is verification, balance and final fixes.

## 8. Verify the season, saves, controls and browser play

Built the verification suite and fixed picking, routing, timers, keyboard and gamepad input, touch controls, the title and smaller screens. Brought in the supplied title artwork. Added adjustable rendering resolution, courier boxes at participating haats and retail by the hour at Rajshahi. A partial sale leaves other varieties in the van. Backups merge past results and preserve the live run.

### Verification

- Production build passed. The public folder is under 9 MB. Open Bengal's checker reports “fits” with zero fixes. The future adapter belongs to the separate Open Bengal project.
- All ten game tests passed. The ported mission check generated 6,048 offers across 21 places and 16 days. The largest quote lost on true kilo price in 62% of rows.
- In 60 seasons per home and play style, careful play paid the dues 98% of the time in Puthia and 100% in Shibganj and Porsha. Careless play paid 0%, 18% and 22% respectively.
- The stage bot completed 200 jobs in each of four phases, covering all 14 types and four areas. It advances time and position to exercise stage transitions. The game’s offer filter skips big jobs from the last two areas. The raw reference generator sometimes repeats an area.
- Covered 20 quiet nights, the 90-second forecast, first-tree timing and grades, early sales, wear, fuel, tea, partial sales, save slots and backup import. Browser fixtures exercised the market, watch, drive and early note. Downloading the score PNG, exporting the backup and replaying the saved seed passed.
- Framing sampled 300 positions per place along roads or near boards in ten places, yielding 92–100% enterable ground. These samples approximate the five-minute camera check. They do not measure occlusion by every model.
- Playwright exercised the harvest, walking, reloading, resuming, job board, chart and offline reload at 844 × 390 with touch and 1440 × 810 with a keyboard. The walks peaked at 56 calls and 75,778 triangles on the phone viewport and 60 calls and 82,874 triangles on desktop. A phone run timed out on a resume tap during the combined session. A separate run passed.
- Browser checks covered Chrome, Edge, Firefox, Playwright WebKit and Chromium with storage blocked. The game remains playable in memory when storage is denied.

### Remaining checks

Check sustained 60 fps, touch and safe areas on physical mid-range Android Chrome and iPhone Safari. WebKit here is an engine check. The camera sampling, simulated job stages and short browser runs leave real five-minute drives, first-time player feedback and local Bangla review open. The smaller versions of transfers, crew work, auctions, night watch, traffic and audio described above remain in this release.
