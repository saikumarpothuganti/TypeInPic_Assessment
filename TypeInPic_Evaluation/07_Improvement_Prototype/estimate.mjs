class InputError extends Error {
  constructor(field, message) { super(message); this.field = field; }
}
function integer(value, field, label, min, max) {
  if (typeof value !== 'string' || !/^\d+$/.test(value.trim())) throw new InputError(field, label + ' must be a whole number.');
  const n = Number(value);
  if (!Number.isSafeInteger(n) || n < min || n > max) throw new InputError(field, label + ' must be between ' + min + ' and ' + max + '.');
  return n;
}
export function estimate({kind, pages, balance}) {
  if (!['image', 'pdf'].includes(kind)) throw new InputError('kind', 'Choose a supported file type.');
  const available = integer(balance, 'balance', 'Credit balance', 0, Number.MAX_SAFE_INTEGER);
  const cost = kind === 'image' ? 1 : integer(pages, 'pages', 'Page count', 1, 40);
  return {cost, remaining: Math.max(0, available - cost), shortfall: Math.max(0, cost - available)};
}
export function explainEstimate(kind, value) {
  const unit = kind === 'image' ? 'one image' : value.cost + (value.cost === 1 ? ' PDF page' : ' PDF pages');
  const summary = value.shortfall
    ? 'Additional credits needed: ' + value.shortfall + '.'
    : 'Estimated balance afterward: ' + value.remaining + '.';
  return {
    summary: 'Estimated cost: ' + value.cost + (value.cost === 1 ? ' credit. ' : ' credits. ') + summary,
    detail: 'Estimate for ' + unit + '. No credits are charged by this prototype.'
  };
}
