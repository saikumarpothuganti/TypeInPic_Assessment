import {estimate, explainEstimate} from './estimate.mjs';

const form = document.querySelector('#estimate');
const kind = document.querySelector('#kind');
const pages = document.querySelector('#pages');
const balance = document.querySelector('#balance');
const result = document.querySelector('#result');
const error = document.querySelector('#error');
const status = document.querySelector('#status');
const fields = {kind, pages, balance};

const fit = document.querySelector('#fit');
fit.addEventListener('click', () => {
  pages.value = balance.value;
  form.requestSubmit();
  pages.focus();
});
function resetOutput() {
  fit.hidden = true;
  result.hidden = true;
  error.textContent = '';
  status.textContent = '';
  Object.values(fields).forEach(field => field.removeAttribute('aria-invalid'));
}
function syncType() {
  document.querySelector('#pages-field').hidden = kind.value !== 'pdf';
}
kind.addEventListener('change', () => { syncType(); resetOutput(); });
form.addEventListener('input', resetOutput);
document.querySelector('#reset-inputs').addEventListener('click', () => {
  form.reset();
  syncType();
  resetOutput();
  status.textContent = 'Inputs reset.';
});
form.addEventListener('submit', event => {
  event.preventDefault();
  resetOutput();
  try {
    const value = estimate({kind: kind.value, pages: pages.value, balance: balance.value});
    const explanation = explainEstimate(kind.value, value);
    document.querySelector('#result-summary').textContent = explanation.summary;
    document.querySelector('#result-detail').textContent = explanation.detail;
    result.hidden = false;
    if (kind.value === 'pdf' && value.shortfall && Number(balance.value) > 0) {
      fit.textContent = 'Recalculate for ' + Number(balance.value) + (Number(balance.value) === 1 ? ' page' : ' pages');
      fit.hidden = false;
    }
    status.textContent = explanation.summary + ' ' + explanation.detail;
  } catch (e) {
    error.textContent = e.message;
    const field = fields[e.field];
    if (field) {
      field.setAttribute('aria-invalid', 'true');
      field.focus();
    }
  }
});
syncType();

const submit = form.querySelector('[type=submit]');
submit.textContent = 'Calculate estimate';
submit.disabled = false;
