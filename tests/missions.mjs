// From reference/missions/test.mjs
// node test.mjs [places.json]   Bots play thousands of days. Run it while writing the handover; Codex runs it only in the last milestone.
import fs from 'fs'
import { heatAt, TWISTS, TYPES } from '../src/jobs/generator.js'
import { newRun, offersFor, act, summary } from '../src/jobs/run.js'
import { makeSaves } from '../src/jobs/save.js'
import { makeRng } from '../src/jobs/rng.js'
import { LIMITS, SAVE, DAYS, HOMES, ORCHARD, CARE, VARIETY, COURIER, HAAT } from '../src/tuning.ts'
import { sitesFrom } from '../src/jobs/world.js'
import { storm, spray, water, bag, ready, pick } from '../src/jobs/orchard.js'
import { arotCalls, deskCall, sellOn, basePrice, push, pulpPay } from '../src/jobs/market.js'
let bad = 0
const H_ = {}
const ok = (c, m, x) => {
  if (!c) {
    H_[m] = (H_[m] || 0) + 1
    if (bad++ < 12) console.log('FAIL', m, x ?? '')
  }
}
const places = JSON.parse(fs.readFileSync(process.argv[2] || './public/world/places.json')),
  sites = sitesFrom(places),
  byKey = Object.fromEntries(sites.map((s) => [s.key, s]))
const check = (offers, run) => {
  ok(offers.length === 3, 'three offers')
  const ph = DAYS[run.day].phase
  ok(!offers[0].big, 'calm is never the big job')
  for (const j of offers) {
    ok(j.stages.length > 1 && j.stages.every((s) => Number.isFinite(s.x) && sites[s.site]), 'stages', j.id)
    ok(j.expectedS <= LIMITS.maxJobS, 'too long', j.expectedS)
    ok(!j.timeLimitS || j.timeLimitS >= j.expectedS * LIMITS.slackMin - 1, 'time', j.id)
    ok(j.pay > 0 && j.score > 0, 'reward', j.id)
    ok(TYPES[j.type].phases.includes(ph), 'wrong phase', [j.type, ph])
    ok(
      j.twists.every((t) => !TWISTS[t].phases || TWISTS[t].phases.includes(ph)),
      'twists',
      j.twists,
    )
    ok(!/undefined|NaN|null/.test(Object.values(j.p).join(' ')), 'text', j.p)
    // every leg you drive is short enough; anything further starts with a transfer
    let cur = sites[run.siteId ?? byKey[run.siteKey].id]
    for (const s of j.stages) {
      const to = sites[s.site],
        m = cur.id === to.id ? 0 : cur.links.find(([id]) => id === to.id)[1]
      ok(s.kind === 'transfer' || m <= LIMITS.maxDriveM * 1.05, 'leg too long', [j.type, cur.key, to.key, m])
      cur = to
    }
    ok(
      j.stages.filter((s) => s.kind === 'train').every((s) => s.p.leaveH >= 16 && s.p.leaveH <= 19),
      'train hour',
    )
  }
}
// 1. every place, every played day, shallow to deep
let n = 0
for (const s of sites)
  for (let day = 0; day < DAYS.length; day++)
    for (const jobIndex of [0, 1, 4, 11, 40, 400]) {
      const run = { ...newRun({ seed: 'grid', home: 'puthia' }), day, jobIndex, siteId: s.id }
      check(offersFor(sites, run), run)
      n += 3
    }
// 2. the market keeps its promises
let trap = 0,
  calls = 0
for (const h of ['baneshwar', 'kansat', 'sapahar', 'rohanpur', 'rajshahi', 'chapai'])
  for (let d = 6; d < 16; d++)
    for (const hour of [6, 9, 12, 15, 18]) {
      const run = newRun({ seed: 'm' + d, home: 'puthia' })
      const v = Object.keys(VARIETY).find((q) => VARIETY[q].from <= d && VARIETY[q].from > d - 5) || 'fazli'
      const C = arotCalls(run, h, d, hour, v)
      if (!C.length) continue
      calls++
      ok(
        C.every((c) => c.mon >= 40 && Math.abs(c.perKg - c.price / c.mon) < 0.01),
        'a maund is never under 40 kg',
        C[0],
      )
      const big = C.reduce((a, b) => (b.price > a.price ? b : a)),
        best = C.reduce((a, b) => (b.perKg > a.perKg ? b : a))
      if (big.i !== best.i) trap++
      const desk = deskCall(run, h, d, hour, v)
      ok(desk.mon === 40, 'desk counts 40')
      const pp = push(run, C[0], 'kg', 1, 0, 'k' + d + hour)
      ok(!pp || (pp.mon === Math.max(40, C[0].mon - 2) && pp.price === C[0].price), 'push')
    }
ok(trap / calls >= 0.5, 'the biggest number is often not the best price a kg', (trap / calls).toFixed(2))
// 3. the calendar
{
  const run = newRun({ seed: 'cal', home: 'puthia' }),
    t = run.trees.find((q) => q.variety === 'khirsapat')
  ok(!ready(t, VARIETY.khirsapat.from - 1), 'no picking before the date')
  ok(ready(t, VARIETY.khirsapat.from - 1, true), 'a permit allows one day early')
  ok(!ready(t, VARIETY.khirsapat.from - 2, true), 'but not two')
}
// 4. whole seasons with two kinds of player
function season(home, seed, smart, jobsToo = true) {
  const run = newRun({ seed, home })
  const H = HOMES[home]
  let jobs = 0,
    crewSeen = true
  const sell = (lots, hour) => {
    for (const l of lots) {
      if (l.grade === 'C') {
        act.sold(run, pulpPay(l.kg) * 2, l.kg)
        continue
      }
      const C = arotCalls(run, H.haat, run.day, hour, l.variety)
      if (!C.length) continue
      const desk = deskCall(run, H.haat, run.day, hour, l.variety)
      let call = smart
        ? C.reduce((a, b) => (b.perKg > a.perKg ? b : a))
        : C.reduce((a, b) => (b.price > a.price ? b : a))
      if (smart && desk.perKg > call.perKg) call = desk
      if (smart) {
        const p = push(run, call, 'kg', run.name[H.haat] || 0, 0, `${seed}:${run.day}:${l.variety}`)
        if (p) call = p
      }
      act.sold(run, sellOn(l, call), l.kg, l.kg - (l.kg / call.mon) * 40, H.haat)
    }
  }
  for (let guard = 0; guard < 400 && !run.over; guard++) {
    const D = DAYS[run.day],
      my = run.trees.filter((t) => ready(t, run.day))
    let busy = false
    if (smart && D.phase === 'bloom') {
      for (const t of run.trees) {
        if (run.day === 0) {
          spray(t, 0)
          act.spend(run, ORCHARD.hopper.sprayCost)
        }
      }
      busy = run.day === 0
    }
    if (smart && D.phase === 'set') {
      for (const t of run.trees) {
        water(t)
        act.spend(run, ORCHARD.heat.dieselPerTree * CARE.dieselTk)
      }
      if (run.day === 3)
        for (const t of run.trees.filter((q, i) => i % 2 === 0))
          act.spend(run, bag(t) * (ORCHARD.bag.cost + ORCHARD.bag.labour))
      busy = true
    }
    const st = run.storms.find((s) => s.day === run.day)
    if (st) {
      const kg = storm(run, run.trees, st.strength)
      if (smart) act.sold(run, pulpPay(kg * 0.7), kg * 0.7)
    }
    if (my.length) {
      const crews = Math.ceil(my.length / 8)
      act.spend(run, crews * CARE.crewWage)
      const lots = []
      for (const t of my) lots.push(...pick(t, run.day, smart ? 0.8 : 0.55, true))
      sell(lots, smart ? 8 : 14)
      busy = true
    }
    if (jobsToo && !busy) {
      const offers = offersFor(sites, run)
      check(offers, run)
      const j = offers[smart ? 1 : 0]
      act.take(run, j)
      while (act.stageDone(run) === 'next')
        if (run.aboard.crew > 0 && !['pick', 'truck'].includes(j.type)) crewSeen = false
      act.complete(run, j.stages.at(-1).site)
      ok(run.aboard.crew === 0, 'crew goes home')
      jobs++
    }
    const card = act.nextDay(run)
    if (card.kind === 'settle') return { run, card, jobs, crewSeen }
  }
  return { run, jobs, crewSeen }
}
const econ = {}
let played = 0
const t0 = performance.now()
for (const home of Object.keys(HOMES))
  for (const smart of [true, false]) {
    let paid = 0,
      net = 0
    const N = 60
    for (let i = 0; i < N; i++) {
      const r = season(home, `s${i}`, smart)
      paid += !r.card.short
      net += r.card.earned
      ok(r.crewSeen, 'crew only on picking jobs')
      played += 16
    }
    econ[`${home} ${smart ? 'careful' : 'careless'}`] =
      `${Math.round((paid / N) * 100)}% paid, earned ${Math.round(net / N / 1000)}k`
  }
ok(
  +econ['puthia careful'].split('%')[0] >= 90 &&
    +econ['shibganj careful'].split('%')[0] >= 90 &&
    +econ['porsha careful'].split('%')[0] >= 90,
  'a careful player pays the first dues most years',
  econ,
)
ok(
  Object.keys(HOMES).every((h) => +econ[h + ' careless'].split('%')[0] < 30),
  'careless pays under 30%',
  econ,
)
ok(
  Object.keys(HOMES).every((h) => +econ[`${h} careful`].split('%')[0] > +econ[`${h} careless`].split('%')[0]),
  'care and the price a kg matter',
  econ,
)
// 5. long runs: the big job goes round the belt and does not sit in one area
const areas = {},
  types = {}
let lastBig = []
let repeats = 0,
  bigs = 0
for (let r = 0; r < 120; r++) {
  const rng = makeRng('bot' + r),
    run = newRun({ seed: 'run-' + r, home: rng.pick(Object.keys(HOMES)) })
  run.siteId = byKey[run.siteKey].id
  for (let i = 0; i < 120; i++) {
    if (run.day > 13) run.day = rng.int(0, 13)
    const offers = offersFor(sites, run)
    check(offers, run)
    const j = offers[rng.int(0, 2)]
    types[j.type] = (types[j.type] || 0) + 1
    if (j.big && j.area) {
      areas[j.area] = (areas[j.area] || 0) + 1
      bigs++
      if (lastBig.slice(0, 2).includes(j.area)) repeats++
      lastBig = [j.area, ...lastBig]
    }
    act.take(run, j)
    while (act.stageDone(run) === 'next');
    rng.chance(0.07) ? act.fail(run, j.stages.at(-1).site) : act.complete(run, j.stages.at(-1).site)
    ok(sites[run.siteId], 'ends somewhere real')
    if (rng.chance(0.3)) run.day = Math.min(15, run.day + 1)
  }
}
ok(
  ['rajshahi', 'chapai', 'barind', 'naogaon'].every((a) => areas[a] > 20),
  'every area hosts big jobs',
  areas,
)
ok(repeats / bigs < 0.25, 'the big job moves', (repeats / bigs).toFixed(2))
// 6. same seed, same run. Saving and loading changes nothing
const play = (cut) => {
  let run = newRun({ seed: 'same', home: 'shibganj' })
  run.siteId = byKey.shibganj.id
  const rng = makeRng('picks'),
    log = []
  for (let i = 0; i < 60; i++) {
    if (cut && i % 7 === 0) run = JSON.parse(JSON.stringify(run))
    const j = offersFor(sites, run)[rng.int(0, 2)]
    log.push(j.id, j.type)
    act.take(run, j)
    while (act.stageDone(run) === 'next');
    act.complete(run, j.stages.at(-1).site)
    if (i % 4 === 3) act.nextDay(run)
  }
  return log.join() + run.score + run.money
}
ok(play(false) === play(true), 'resume equals no break')
// 7. saves: newest wins, a torn write falls back, full or blocked storage still plays
class Fake {
  constructor(max = 1e9) {
    this.m = new Map()
    this.max = max
  }
  getItem(k) {
    return this.m.get(k) ?? null
  }
  setItem(k, v) {
    let s = v.length
    for (const [q, w] of this.m) if (q !== k) s += w.length
    if (s > this.max) throw new Error('quota')
    this.m.set(k, v)
  }
  removeItem(k) {
    this.m.delete(k)
  }
}
{
  const st = new Fake(),
    s = makeSaves(st),
    run = newRun({ seed: 'a', home: 'puthia' })
  for (let i = 1; i <= 5; i++) {
    run.score = i
    s.saveRun(run)
  }
  ok(s.loadRun().score === 5, 'newest slot')
  const top = [...st.m]
    .filter(([k]) => /run\.[ab]/.test(k))
    .sort((x, y) => JSON.parse(y[1]).n - JSON.parse(x[1]).n)[0][0]
  st.m.set(top, st.m.get(top).slice(0, 80))
  ok(s.loadRun().score === 4, 'torn write falls back')
  for (let i = 0; i < 70; i++) s.addRun({ id: 'r' + i, score: (i * 37) % 1000, when: i })
  ok(s.runs().length === SAVE.keepRuns, 'keeps the best')
  const s2 = makeSaves(new Fake())
  ok(
    s2.importAll(s.exportAll(), true).added === SAVE.keepRuns && s2.loadRun().score === 4,
    'export and import',
  )
  ok(!s2.importAll('junk').ok, 'bad import refused')
  const none = makeSaves({
    getItem() {
      throw 1
    },
    setItem() {
      throw 1
    },
    removeItem() {},
  })
  ok(!none.persistent && none.saveRun(run) && none.loadRun(), 'plays on without storage')
  const full = makeSaves(new Fake(JSON.stringify(run).length * 2.6))
  for (let i = 0; i < 50; i++) full.addRun({ id: 'x' + i, score: i, when: i })
  ok(full.saveRun(run) && full.loadRun(), 'makes room when full')
  ok(summary(run).seed === 'a', 'summary')
}
console.log(
  `${n} offers checked on ${sites.length} places and ${DAYS.length} days, ${played} season days played, ${((performance.now() - t0) / played).toFixed(2)} ms a day`,
)
console.log('seasons', econ)
console.log('job types', types)
console.log('big jobs by area', areas, 'repeats', (repeats / bigs).toFixed(2))
console.log('the biggest number was not the best a kg in', Math.round((trap / calls) * 100) + '% of calls')
console.log('heat', [0, 5, 10, 30, 100].map((i) => heatAt(i).toFixed(2)).join(' '))
console.log(H_)
console.log(bad ? bad + ' problems' : 'all good')
process.exit(bad ? 1 : 0)
