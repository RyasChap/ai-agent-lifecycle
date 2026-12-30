// Uses the page the way a person might, and keeps a picture of what they'd see.
// Needs Playwright. Run: node examples/tip-calculator/try-it.js
const path = require('path')
const { chromium } = require('playwright')

;(async () => {
  const browser = await chromium.launch()
  const page = await browser.newPage({ viewport: { width: 500, height: 380 }, deviceScaleFactor: 2 })
  await page.goto('file://' + path.join(__dirname, 'index.html'))
  for (const bill of ['50', 'fifty']) {
    await page.getByLabel('Your bill').fill(bill)
    await page.getByRole('button', { name: 'Work out the tip' }).click()
    console.log(`Typed "${bill}", saw "${await page.locator('output').textContent()}"`)
  }
  await page.screenshot({ path: path.join(__dirname, 'what-it-saw.png') })
  await browser.close()
})()
