# Credit Estimate Prototype

AI-assisted local prototype. It does not upload files, access an account or charge credits.

## Run

From this directory, run `python -m http.server 8000` and open `the loopback address on port 8000`. Choose an image or PDF, enter the balance and page count if needed, then calculate. Reset restores the defaults.

## Test

Run `node --test estimate.test.mjs` for the calculation and validation tests. Run `node ui.test.cjs` for the local Edge test with Playwright installed. Set `PLAYWRIGHT_MODULE` to the installed module path if needed.

The interface identifies invalid fields, announces results and clears stale estimates when inputs change. The calculation in `estimate.mjs` assumes the public FAQ’s charge rule. Production needs an authoritative server quote and a fresh balance check before charging.

During module startup the calculator is disabled. A PDF shortfall with a positive balance offers a one-click recalculation for the affordable page count. This changes only the estimate. The browser suite checks keyboard submission, stale results, zero balance and widths of 320, 390, 768 and 1280 CSS pixels.
