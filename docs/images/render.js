// Renders source.html to PNG. Needs Playwright, and internet access for the fonts.
// Renaming the project? Change these two lines and run: node docs/images/render.js
const NAME = 'AI Agent Lifecycle'
const CMD = 'lifecycle'

const fs = require('fs')
const path = require('path')
const { chromium } = require('playwright')

;(async () => {
  const html = fs.readFileSync(path.join(__dirname, 'source.html'), 'utf8').replaceAll('{{NAME}}', NAME).replaceAll('{{CMD}}', CMD)
    .replace('{{SHOT}}', 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../../examples/tip-calculator/what-it-saw.png'), 'base64'))
    .replaceAll('{{LOGO}}', 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, 'logo.svg'), 'base64'))
  const browser = await chromium.launch()
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 })
  await page.setContent(html, { waitUntil: 'networkidle' })
  await page.evaluate(() => document.fonts.ready)
  for (const s of await page.$$('section')) {
    await s.screenshot({ path: path.join(__dirname, (await s.getAttribute('id')) + '.png') })
  }
  await browser.close()
})()
