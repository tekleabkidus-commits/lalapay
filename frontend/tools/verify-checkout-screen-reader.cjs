// Run once per width in a fresh isolated X11 desktop with Orca's desktop keymap,
// English speech and --debug-file enabled. Serve the compiled iframe-checkout
// on loopback. The result contains observations only and the raw log stays local.
const assert = require('node:assert/strict')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const { chromium } = require('playwright')

const [address, transcript, size, output] = process.argv.slice(2)
if (!address || !transcript || !output || !['390', '800', '1280'].includes(size)) {
  throw new Error('Expected LOOPBACK_CHECKOUT_URL ORCA_DEBUG_FILE WIDTH RESULT_FILE (width 390, 800 or 1280)')
}
const url = new URL(address)
assert.equal(url.protocol, 'http:')
assert.equal(url.hostname, '127.0.0.1')
assert.equal(url.username + url.password, '')

async function press(key) {
  execFileSync('xdotool', ['key', '--clearmodifiers', key])
  await new Promise((resolve) => setTimeout(resolve, 170))
}

async function tabTo(locator) {
  for (let step = 0; step < 35; step++) {
    if (await locator.evaluate((element) => document.hasFocus() && document.activeElement === element)) return
    await press('Tab')
    await locator.page().waitForTimeout(150)
  }
  throw new Error('Keyboard navigation did not reach the intended control')
}

function speechMark() {
  return fs.readFileSync(transcript, 'utf8').length
}

function speechSince(start) {
  return fs.readFileSync(transcript, 'utf8').slice(start).split('\n')
    .filter(line => line.includes('SPEECH OUTPUT:'))
}
async function waitForSpeech(start, text) {
  for (let n = 0; n < 50; n++) {
    if (speechSince(start).some(line => line.includes(text))) return true
    await new Promise(resolve => setTimeout(resolve, 80))
  }
  return false
}
async function focusAnnouncedSelect(select, label) {
  // Move focus back to this control along the actual keyboard sequence. The
  // DOM and Orca announce focus independently, so wait for both.
  for (let i = 0; i < 3; i++) {
    await press('shift+Tab')
    const mark = speechMark()
    await tabTo(select)
    if (await waitForSpeech(mark, label + ' combo box')) return
  }
  throw new Error('Screen reader did not announce select: ' + label)
}

async function choose(select, value) {
  const count = await select.locator('option').count()
  for (let option = 0; option < count + 2 && await select.inputValue() !== value; option++) {
    await press('Down')
  }
  assert.equal(await select.inputValue(), value)
}

async function exercise(browser, width) {
  const context = await browser.newContext({
    viewport: { width, height: 860 },
    locale: 'en-ET',
    timezoneId: 'Africa/Addis_Ababa',
  })
  try {
    const page = await context.newPage()
    const unexpected = []
    page.on('pageerror', (err) => unexpected.push(err.message))
    await context.route('**/*', async (route) => {
      if (new URL(route.request().url()).origin !== url.origin || route.request().method() !== 'GET') {
        unexpected.push(route.request().resourceType())
        await route.abort()
      } else {
        await route.continue()
      }
    })
    await page.goto(url.href)
    const state = page.getByRole('combobox', { name: 'Review session state' })
    await state.waitFor()
    await page.bringToFront()
    execFileSync('xdotool', ['search', '--onlyvisible', '--name', '^LalaPay.*Checkout.*Chromium', 'windowactivate', '--sync'])
    await press('ctrl+l')
    await press('Return')
    await state.waitFor()
    await page.waitForTimeout(500)

    await tabTo(state)
    await focusAnnouncedSelect(state, 'Review session state')
    const readyAt = speechMark()
    // Orca's documented double Insert+A selects sticky focus mode for native form controls.
    execFileSync('xdotool', ['keydown', 'Insert', 'key', '--repeat', '2', '--delay', '70', 'a', 'keyup', 'Insert'])
    assert(await waitForSpeech(readyAt, 'Focus mode is sticky.'), 'Orca did not confirm focus mode')
    await choose(state, 'depositInstructions')
    const region = page.getByRole('region', { name: 'Sample deposit instructions' })
    assert.match(await region.innerText(), /1,250.00 ETB/)
    await tabTo(region.getByRole('button', { name: 'Choose a sample reference' }))
    await press('Return')

    const reference = region.getByRole('combobox', { name: 'Sample transaction reference' })
    const submit = region.getByRole('button', { name: 'Submit sample reference' })
    await tabTo(reference)
    await choose(reference, 'used')
    await tabTo(submit)
    const errorAt = speechMark()
    await press('Return')
    const alert = region.getByRole('alert')
    await alert.waitFor()
    assert.match(await alert.innerText(), /already used/)
    assert(await waitForSpeech(errorAt, 'This example reference was already used.'), 'Missing spoken duplicate warning')

    await tabTo(reference)
    await press('Home')
    await choose(reference, 'first')
    await tabTo(submit)
    const receiptAt = speechMark()
    await press('Return')
    const heading = region.getByRole('heading', { name: 'Sample reference submitted' })
    await heading.waitFor()
    assert(await heading.evaluate((element) => document.hasFocus() && document.activeElement === element))
    assert.match(await region.innerText(), /No payment was verified or credited/)
    const observation = await page.evaluate(() => ({
      locale: navigator.language,
      timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
      width: innerWidth,
      overflow: document.documentElement.scrollWidth > innerWidth,
      language: document.documentElement.lang,
    }))
    assert.equal(observation.width, width)
    assert.equal(observation.overflow, false)
    assert.deepEqual(unexpected, [])
    assert(await waitForSpeech(receiptAt, 'Sample reference submitted heading'), 'Missing spoken receipt heading')
    return { ...observation, duplicateAnnounced: true, receiptAnnounced: true }
  } finally {
    await context.close()
  }
}

async function main() {
  assert(fs.readFileSync(transcript, 'utf8').includes('SPEECH: Using speech server factory: speechdispatcherfactory'),
    'The isolated Orca session needs a running Speech Dispatcher')
  const browser = await chromium.launch({
    executablePath: '/usr/bin/chromium',
    headless: false,
    args: ['--force-renderer-accessibility=complete', '--disable-dev-shm-usage'],
  })
  try {
    const observation = await exercise(browser, Number(size))
    fs.writeFileSync(output, JSON.stringify(observation, null, 2) + '\n', { flag: 'wx' })
  } finally {
    await browser.close()
  }
}

main().catch((error) => {
  console.error(error)
  process.exitCode = 1
})
