// From ../sylhet/tests/browser.ts
import { chromium, webkit, firefox } from 'playwright'
import assert from 'node:assert/strict'
const url = process.env.PLAY_URL || 'http://localhost:4196/'
for (const name of process.argv.slice(2)) {
  const engine = name === 'webkit' ? webkit : name === 'firefox' ? firefox : chromium
  const b = await engine
    .launch({
      channel: engine === chromium && name !== 'blocked' ? name : undefined,
      args: engine === chromium ? ['--enable-unsafe-swiftshader'] : [],
      firefoxUserPrefs: { 'webgl.force-enabled': true, 'webgl.disabled': false },
    })
    .catch((e) => {
      console.error(name, e.message)
      process.exitCode = 1
    })
  if (!b) continue
  try {
    const p = await b.newPage({ viewport: { width: 700, height: 390 } })
    p.setDefaultTimeout(24000)
    const errors: string[] = []
    p.on('pageerror', (e) => errors.push(e.message))
    if (name === 'blocked')
      await p.addInitScript(() => {
        Object.defineProperty(window, 'localStorage', {
          get() {
            throw new Error('blocked')
          },
        })
      })
    await p.goto(url)
    if (!(await p.evaluate(() => !!document.createElement('canvas').getContext('webgl2'))))
      throw Error('WebGL2 unavailable')
    const click = async (k: string) =>
      p
        .locator('[data-act="' + k + '"]:visible')
        .first()
        .click()
    await p.locator('[data-act=new]').waitFor()
    if (name === 'blocked') assert.match(await p.locator('#menu').innerText(), /cannot save/)
    await click('new')
    await click('harvest')
    await p.locator('#sway').waitFor()
    await p.keyboard.press('f')
    await p.waitForFunction(() => document.querySelector('#hud')?.textContent?.includes('1 of 4'))
    await p.keyboard.press('Escape')
    await p.locator('[data-act=play]').waitFor()
    if (name !== 'blocked') {
      await p.reload()
      await click('resume')
      await p.waitForFunction(() => document.querySelector('#hud')?.textContent?.includes('1 of 4'))
    }
    assert.deepEqual(errors, [])
    console.log(name, 'opened and played', name === 'blocked' ? 'without storage' : 'and resumed')
  } catch (e) {
    console.error(name, e)
    process.exitCode = 1
  } finally {
    await b.close()
  }
}
