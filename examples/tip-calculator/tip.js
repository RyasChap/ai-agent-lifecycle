// The bug is here on purpose. See README.md.
function tip(bill) {
  return (bill * 0.2).toFixed(2)
}
if (typeof module !== 'undefined') module.exports = tip
