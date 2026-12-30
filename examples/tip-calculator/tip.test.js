const test = require('node:test')
const assert = require('node:assert')
const tip = require('./tip.js')

test('a $50 bill', () => assert.equal(tip('50'), '10.00'))
test('a $12.50 bill', () => assert.equal(tip('12.50'), '2.50'))
test('an empty bill', () => assert.equal(tip(''), '0.00'))
