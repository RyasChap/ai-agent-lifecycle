// Shows a price, built by hand.
const CURRENCIES = {
  USD: { symbol: '$', group: ',', point: '.', decimals: 2 },
  GBP: { symbol: '£', group: ',', point: '.', decimals: 2 },
  JPY: { symbol: '¥', group: ',', point: '.', decimals: 0 },
}

function groupDigits(digits, separator) {
  let out = ''
  for (let i = 0; i < digits.length; i++) {
    if (i > 0 && (digits.length - i) % 3 === 0) out += separator
    out += digits[i]
  }
  return out
}

export function price(amount, currency) {
  const rules = CURRENCIES[currency]
  if (!rules) throw new RangeError('Unknown currency: ' + currency)
  const [whole, cents] = Math.abs(amount).toFixed(rules.decimals).split('.')
  let text = rules.symbol + groupDigits(whole, rules.group)
  if (cents) text += rules.point + cents
  return amount < 0 ? '-' + text : text
}
