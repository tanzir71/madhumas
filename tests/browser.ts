// From ../sylhet/tests/browser.ts
import { chromium, webkit, firefox, type BrowserType } from 'playwright'
import { mkdirSync } from 'node:fs'
import assert from 'node:assert/strict'
const dir = 'test-results'
mkdirSync(dir, { recursive: true })
const url = process.env.PLAY_URL || 'http://localhost:4196/'
const seconds = +(process.env.PLAY_SECONDS || 60)
async function play(engine: BrowserType, phone: boolean, name: string, channel?: string) {
  const browser = await engine.launch({
    channel,
    args: engine === chromium ? ['--enable-unsafe-swiftshader'] : [],
    firefoxUserPrefs: { 'webgl.force-enabled': true, 'webgl.disabled': false },
  })
  try {
    const context = await browser.newContext({
      viewport: phone ? { width: 844, height: 390 } : { width: 1440, height: 810 },
      hasTouch: phone,
    })
    const p = await context.newPage(),
      errors: string[] = []
    p.setDefaultTimeout(45000)
    p.on('pageerror', (e) => {
      console.log(e.message)
      errors.push(e.message)
    })
    p.on('console', (m) => {
      if (m.type() === 'error') {
        console.log(m.text())
        errors.push(m.text())
      }
    })
    let bytes = 0
    p.on('response', async (r) => {
      try {
        bytes += (await r.request().sizes()).responseBodySize
      } catch {}
    })
    await p.addInitScript({
      content:
        'globalThis.__name=(v)=>v;(' +
        (() => {
          const ctx = window.WebGL2RenderingContext?.prototype as any
          if (!ctx) return
          ;(window as any).__name = (v: unknown) => v
          let calls = 0,
            tri = 0
          const data = ((window as any).performanceSample = { frames: 0, calls: 0, tri: 0 })
          function frame() {
            data.frames++
            data.calls = Math.max(data.calls, calls)
            data.tri = Math.max(data.tri, tri)
            calls = tri = 0
            requestAnimationFrame(frame)
          }
          requestAnimationFrame(frame)
          for (const k of ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced']) {
            const old = ctx[k]
            ctx[k] = function (...args: number[]) {
              calls++
              tri += (args[k.includes('Elements') ? 1 : 2] / 3) * (k.includes('Instanced') ? args.at(-1)! : 1)
              return old.apply(this, args)
            }
          }
        }).toString() +
        ')()',
    })
    const mark = async () =>
      assert(
        await p.locator('.mark').evaluate((a) => {
          const r = a.getBoundingClientRect()
          return document.elementFromPoint(r.x + 6, r.y + 6) === a
        }),
      )
    const shot = async (s: string) => {
      await mark()
      await p.screenshot({ path: dir + '/' + name + '-' + s + '.png' })
    }
    const click = async (a: string) => {
      const b = p.locator('[data-act="' + a + '"]:visible').first()
      if (phone) await b.tap()
      else await b.click()
    }
    await p.goto(url)
    await p.locator('[data-act=new]').waitFor()
    console.log(name, 'title bytes', bytes)
    await shot('title')
    await click('new')
    await shot('setup')
    await click('harvest')
    await p.locator('#sway').waitFor()
    await p.waitForTimeout(1100)
    await shot('pick')
    await p.keyboard.press('k')
    const t = Date.now()
    const press = async (key: string) => {
      if (phone) await p.locator('[data-key="' + key + '"]').tap()
      else await p.keyboard.press(key)
    }
    await press('f')
    await p.waitForFunction(() => document.querySelector('#hud')?.textContent?.includes('1 of 4'))
    await press('e')
    await p.waitForTimeout(3000)
    await p.keyboard.down('d')
    await p.waitForTimeout(1800)
    await p.keyboard.up('d')
    await shot('walk')
    await p.waitForTimeout(Math.max(0, seconds * 1000 - (Date.now() - t)))
    console.log(name, 'frames and peak costs', await p.evaluate(() => (window as any).performanceSample))
    await p.keyboard.press('Escape')
    await shot('pause')
    await p.reload()
    await click('resume')
    await p.locator('[data-name="State"]').waitFor()
    await shot('resume')
    await p.keyboard.press('j')
    await p.locator('.offer').first().waitFor()
    await shot('jobs')
    await click('chart')
    await shot('chart')
    await click('play')
    console.log(name, 'resume', await p.locator('#hud').innerText())
    if (engine === chromium && url.startsWith('http://localhost')) {
      await p.waitForFunction(() => navigator.serviceWorker.controller !== null)
      await context.setOffline(true)
      await p.reload()
      await click('resume')
      await p.locator('[data-name="State"]').waitFor()
      await mark()
      console.log(name, 'offline OK')
    }
    assert.deepEqual(errors, [])
  } finally {
    await browser.close()
  }
}
const modes: Record<string, [BrowserType, boolean, string?]> = {
  desktop: [chromium, false],
  phone: [chromium, true],
  firefox: [firefox, false],
  webkit: [webkit, true],
  chrome: [chromium, false, 'chrome'],
  edge: [chromium, false, 'msedge'],
}
for (const name of process.argv.slice(2).length ? process.argv.slice(2) : ['desktop', 'phone']) {
  const [engine, phone, channel] = modes[name]
  try {
    await play(engine, phone, name, channel)
  } catch (e) {
    console.error(name, e)
    process.exitCode = 1
  }
}
