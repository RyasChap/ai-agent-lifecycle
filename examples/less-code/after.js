// Shows a price, with what every browser already has.
export function price(amount, currency) {
  return new Intl.NumberFormat('en-US', { style: 'currency', currency }).format(amount)
}
