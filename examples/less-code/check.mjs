// Checks that both do the same job, then counts the lines that aren't blank or a comment.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { price as before } from './before.js'
import { price as after } from './after.js'

const amounts = [0, 5, 0.5, 19.99, 999.99, 1000, 1234567.89, -42.1]
for (const currency of ['USD', 'GBP', 'JPY'])
  for (const n of amounts) assert.equal(before(n, currency), after(n, currency), `${n} ${currency}`)
for (const price of [before, after]) assert.throws(() => price(1, '??'), RangeError)

const lines = (f) => readFileSync(new URL(f, import.meta.url), 'utf8').split('\n').filter((l) => l.trim() && !l.startsWith('//')).length
console.log(`Same answers for ${amounts.length * 3} prices. ${lines('./before.js')} lines before, ${lines('./after.js')} after.`)
console.log(`Only the short one can do euros: ${after(19.99, 'EUR')}`)
