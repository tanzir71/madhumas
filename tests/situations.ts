import { chromium } from 'playwright'
import { begin } from '../src/sim/picking'
import { point } from '../src/world/map'
import { world } from './map'
import { watch } from '../src/sim/weather'
import { makeSaves } from '../src/jobs/save'
import assert from 'node:assert/strict'
const map = await world(),
  url = process.env.PLAY_URL || 'http://localhost:4196/'
const browser = await chromium.launch({ args: ['--enable-unsafe-swiftshader'] })
try {
  const p = await browser.newPage({ viewport: { width: 1000, height: 560 } })
  const errors: string[] = []
  p.on('pageerror', (e) => {
    errors.push(e.message)
    console.error(e)
  })
  p.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text())
  })
  await p.goto(url)
  await p.locator('[data-act=new]').waitFor()
  const click = async (k: string) =>
    p
      .locator('[data-act="' + k + '"]:visible')
      .first()
      .click()
  const shot = async (k: string) => p.screenshot({ path: 'test-results/' + k + '.png' })
  for (const state of ['market', 'watch', 'drive', 'storm']) {
    const r = begin(map.place('puthia'))
    if (state === 'market' || state === 'drive') {
      const at = point(map.place('baneshwar').board)
      Object.assign(r.pose, at, { on: 'cycle' })
      Object.assign(r.van, at)
      Object.assign(r.safePose, r.pose)
      r.speed = state === 'drive' ? 4 : 0
      r.cargo.push({
        variety: 'khirsapat',
        day: 9,
        grade: 'A',
        kg: 100,
        early: false,
        soft: false,
        bagged: false,
      })
    }
    if (state === 'watch') {
      watch(r, r.pose)
      r.lamp = true
    }
    if (state === 'storm') {
      r.day = 8
      r.storms = [{ day: r.day, hour: 14, strength: 1 }]
      r.hour = 10.99
    }
    const data: Record<string, string> = {}
    makeSaves({
      getItem: (k) => data[k] || null,
      setItem: (k, v) => {
        data[k] = v
      },
      removeItem: (k) => {
        delete data[k]
      },
    }).saveRun(r)
    await p.evaluate((d) => {
      for (const [k, v] of Object.entries(d)) localStorage.setItem(k, v)
      localStorage.removeItem('madhumas.run.b')
    }, data)
    await p.reload()
    await click('resume')
    await p.locator('#hud [data-name=State], #hud [data-name="Job strip"]').first().waitFor()
    await p.waitForTimeout(1200)
    await shot(state)
    if (state === 'market') {
      await p.keyboard.press('e')
      await p.locator('.calls').waitFor()
      assert.equal(await p.locator('.calls button').count(), 11)
      await shot('arots')
      await p.keyboard.press('p')
      await click('call-1')
      await click('sell')
      await shot('slip')
      assert.match(await p.locator('#menu').innerText(), /Weigh slip/)
      await click('play')
    }
    if (state === 'storm') {
      await p.locator('[data-act=note]').waitFor()
      await click('note')
    }
    if (state === 'drive') {
      await p.keyboard.down('w')
      await p.waitForTimeout(1600)
      await p.keyboard.up('w')
    }
    if (state === 'watch') await p.keyboard.press(' ')
    await p.keyboard.press('Escape')
    await p.locator('[data-act=play]').waitFor()
    const before = await p.evaluate(
      () =>
        ['a', 'b']
          .map((k) => JSON.parse(localStorage.getItem('madhumas.run.' + k)!))
          .sort((a, b) => b.n - a.n)[0].body,
    )
    const saved = JSON.parse(before)
    assert.ok(state !== 'drive' || saved.pose.on === 'cycle')
    assert.ok(state !== 'watch' || saved.watching)
    assert.ok(state !== 'storm' || saved.permitFor === 'khirsapat')
    assert.ok(state !== 'market' || saved.stats.kgSold === 100)
    await p.reload()
    await click('resume')
    await p.locator('#hud [data-name="Job strip"]').waitFor()
    const text = await p.locator('#hud').innerText()
    if (state === 'watch') assert.match(text, /Night watch/)
    if (state === 'drive') assert.match(text, /km\/h/)
    console.log(state, 'passed')
    await click('escape')
    await p.locator('[data-act=play]').waitFor()
    await click('quit')
  }
  // Close a season, download both formats, and replay the saved seed.
  await click('resume')
  await p.locator('#hud [data-name="Job strip"]').waitFor()
  await click('escape')
  await click('end')
  await click('end')
  for (const [button, name] of [
    ['share', 'madhumas.png'],
    ['backup', 'madhumas.txt'],
  ]) {
    const download = p.waitForEvent('download')
    await click(button)
    const file = await download
    assert.equal(file.suggestedFilename(), name)
    await file.saveAs('test-results/' + name)
  }
  await click('quit')
  await click('runs')
  await click('replay-0')
  assert.equal(await p.locator('input#seed').inputValue(), begin(map.place('puthia')).seed)
  console.log('score card, export and replay passed')
  assert.deepEqual(errors, [])
} finally {
  await browser.close()
}
