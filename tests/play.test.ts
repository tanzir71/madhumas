import { test } from 'node:test'
import assert from 'node:assert/strict'
import { world } from './map'
import { advance, care } from '../src/sim/season'
import { branch, stepPick, begin, under, weight } from '../src/sim/picking'
import { makeSaves } from '../src/jobs/save'
import { offers, stage, accept, target, work, next, nearWork } from '../src/sim/work'
import { walk } from '../src/sim/walk'
import { night, watch, weather } from '../src/sim/weather'
import { board, knock, drive, service } from '../src/sim/road'
import { openRow, sell, counterSale, counterRate } from '../src/sim/sales'
import { act, summary } from '../src/jobs/run'
import { KOTA, MOVE, FRUIT, CARE, COURIER, RETAIL } from '../src/tuning'
import { sortLot, accepted, bid } from '../src/sim/contracts'
const map = await world(),
  home = map.place('puthia'),
  dt = MOVE.stepS
const game = () => begin(home)
const wait = (r: ReturnType<typeof begin>, s: number) => {
  for (let i = 0; i < s / dt; i++) stepPick(r, under(r), false, false, dt)
}
test('first tree fills a jhuri, timing, capacity, grade and sap', () => {
  const r = game(),
    t = under(r)!
  assert.ok(t.crop >= 100, 'first tree must have enough fruit')
  for (let n = 0; n < 4; n++) {
    for (let j = 0; j < 4; j++) {
      assert.ok(branch(r, true).period >= KOTA.swayS[0])
      while (!branch(r).rest) wait(r, dt)
      stepPick(r, t, true, false, dt)
    }
    assert.equal(r.netCount, 4)
    stepPick(r, t, false, true, dt)
    wait(r, KOTA.emptyS + 0.1)
  }
  wait(r, FRUIT.sapS + 0.1)
  assert.ok(Math.abs(weight(r.lots) - 100) < 1e-6)
  assert.ok(weight(r.lots.filter((l) => l.grade === 'C')) < 30)
  assert.ok(weight(r.lots.filter((l) => l.grade === 'A')) > 0)
})
test('misses bruise and premature packing downgrades', () => {
  const r = game()
  stepPick(r, under(r), true, false, dt)
  stepPick(r, under(r), false, true, dt)
  wait(r, 2)
  stepPick(r, under(r), false, true, dt)
  assert.ok(weight(r.lots.filter((l) => l.grade === 'C')) > 3)
  assert.equal(
    r.lots.find((l) => l.grade === 'A'),
    undefined,
  )
})
test('movement, collision, van fuel, wear and tea', async () => {
  const r = game(),
    w = await map.region(r.pose.x, r.pose.z, 360)
  const z = r.pose.z
  for (let i = 0; i < 60; i++) walk(r, { ...w, edge: () => 20, road: () => [10, ''] }, 0, 1, true, dt, 1, [])
  assert.equal(r.pose.z, z)
  walk(r, w, 0, 1, true, dt, 1, [])
  assert.ok(r.pose.z > z)
  r.gear.vehicle = 'van'
  Object.assign(r.pose, r.van)
  board(r)
  assert.equal(r.pose.on, 'van')
  for (let i = 0; i < 60; i++) drive(r, w, 1, 0, dt)
  assert.ok(r.needs.diesel < CARE.dieselL)
  r.speed = 8
  knock(r)
  assert.equal(r.needs.wear, 0.875)
  r.needs.strength = 0
  service(r, 'tea')
  assert.equal(r.needs.strength, CARE.teaStrength)
})
test('calendar, sale, actual kg, single pocket and dhalta', () => {
  const r = game()
  r.cargo = [{ variety: 'khirsapat', kg: 100, early: true, bagged: false, grade: 'A', soft: false, day: 8 }]
  r.day = 8
  assert.equal(openRow(r, 'baneshwar'), false)
  r.cargo[0].permit = true
  assert.ok(openRow(r, 'baneshwar'))
  assert.equal(r.calls.length, 11)
  const balance = r.money,
    a = sell(r, 'baneshwar')!
  assert.ok(a.amount > 0 && a.dhalta > 0)
  assert.equal(r.money, balance + a.amount)
  assert.equal(r.stats.kgSold, 100)
})
test('20 quiet nights and 90 seconds to a storm', () => {
  const r = game()
  r.pickers = false
  for (let i = 0; i < 20; i++) {
    watch(r, r.pose)
    while (r.watching) {
      night(r, false, false, dt)
      assert.equal(r.visitor, '')
    }
  }
  r.hour = 11
  r.storms = [{ day: r.day, hour: 14, strength: 1 }]
  for (let i = 0; i < 89 / dt; i++) weather(r, dt)
  assert.equal(r.hitS, 0)
  for (let i = 0; i < 2 / dt; i++) weather(r, dt)
  assert.ok(r.hitS > 0 && r.fallenKg > 0)
})
test('restart restores mid-pick, vehicle and watch', () => {
  const r = game(),
    store = makeSaves()
  for (let i = 0; i < 3; i++) {
    if (i === 0) stepPick(r, under(r), true, false, dt)
    if (i === 1) {
      Object.assign(r.pose, r.van)
      board(r)
      r.speed = 5
    }
    if (i === 2) {
      watch(r, r.pose)
      night(r, true, false, dt)
    }
    store.saveRun(r)
    assert.deepEqual(store.loadRun(), JSON.parse(JSON.stringify(r)))
  }
})
test('200 successive offers and job completions in each phase', () => {
  const areas = new Set(),
    types = new Set()
  for (const day of [0, 3, 10, 14]) {
    const r = game()
    r.day = day
    r.siteId = ({ 0: 18, 3: 11, 10: 2, 14: 16 } as Record<number, number>)[day]
    for (let i = 0; i < 200; i++) {
      r.hour = 5 // Each successive assignment starts at the start of a playable day.
      const jobs = offers(r, map, r.siteId ?? home.id)
      assert.equal(jobs.length, 3)
      const job = jobs[i % 3]
      if (job.area) {
        assert.ok(!r.recent.areas.includes(job.area))
        areas.add(job.area)
      }
      types.add(job.type)
      accept(r, job)
      while (r.job) {
        const s = stage(r)!
        Object.assign(r.pose, target(r, map))
        assert.ok(nearWork(r, map, s))
        if (s.kind === 'guard') {
          watch(r, r.pose)
          night(r, false, false, 110)
        } else if (s.kind === 'bid') {
          r.money += 100000
          bid(r, 1)
        } else if (s.kind === 'inspect') {
          sortLot(r)
          assert.ok(accepted(r))
          next(r)
        } else work(r, map, true, true, 1000)
        assert.ok(!r.job || stage(r) !== s, s.kind)
      }
    }
    assert.equal(r.stats.jobs, 200)
  }
  assert.equal(areas.size, 4)
  assert.equal(types.size, 14)
  console.log('Types completed', Array.from(types))
})
test('three unpaid seasons end a run, all player trees retain stable ids', () => {
  for (const key of ['puthia', 'shibganj', 'porsha']) {
    const r = begin(map.place(key))
    r.day = 0
    for (let i = 0; i < 48; i++) {
      assert.ok(r.trees.every((t) => t.id.startsWith(key + ':')))
      advance(r, map)
    }
    assert.equal(r.marks, 0)
    assert.ok(r.over)
  }
})

test('retail and courier sales preserve unsold fruit, apply the cutoff and obey picking dates', () => {
  const r = game(),
    balance = r.money,
    start = r.hour
  const lot = { variety: 'khirsapat', kg: 5, early: false, bagged: false, grade: 'A', soft: false, day: 9 }
  r.cargo.push(lot, { ...lot, kg: 75 }, { ...lot, variety: 'gopalbhog', kg: 20 })
  r.day = 8
  assert.equal(counterSale(r, 'rajshahi', true), undefined)
  assert.equal(counterSale(r, 'rajshahi', false), undefined)
  r.day = 9
  const fresh = counterRate(r, 'rajshahi', true)
  r.hour = COURIER.cutoffH
  assert.ok(counterRate(r, 'rajshahi', true) < fresh)
  r.hour = start
  const box = counterSale(r, 'rajshahi', true)!
  assert.equal(box.kg, COURIER.boxKg)
  assert.equal(r.orders, 1)
  const sale = counterSale(r, 'rajshahi', false)!
  assert.equal(sale.kg, RETAIL.kgPerHour)
  assert.equal(r.hour, start + 1)
  assert.equal(weight(r.cargo), 100 - sale.kg - box.kg)
  assert.equal(r.cargo.at(-1)?.kg, 20)
  assert.equal(r.money, balance + sale.amount + box.amount)
})
test('backups preserve the active game and merge past scores without duplicates', () => {
  const source = makeSaves(),
    target = makeSaves(),
    a = game(),
    b = game()
  a.score = 800
  b.score = 10
  source.saveRun(a)
  source.addRun(summary(a))
  target.saveRun(b)
  const backup = source.exportAll()
  assert.equal(target.importAll(backup).added, 1)
  assert.equal(target.importAll(backup).added, 0)
  assert.equal(target.loadRun()?.score, b.score)
  assert.equal(target.runs()[0].score, a.score)
  assert.equal(target.importAll('bad data').ok, false)
})
