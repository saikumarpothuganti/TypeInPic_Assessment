# Credit Estimate Design

The Studio gate says “upload credits” while the pricing introduction says “generations.” A customer may not know when a charge occurs. TIP-001 documents the wording difference. The two tested uploads each reduced the balance by one.

The prototype shows an estimate before upload. Choose an image or PDF, enter the page count and balance, and calculate. The result shows the cost, remaining balance or shortfall. Invalid inputs receive a field-level message. Reset restores the defaults.

The calculation is local. It assumes one credit per image or analyzed PDF page, as described in the public FAQ. Production must get the actual page count, quote and balance from the server and revalidate before charging. The prototype has no upload or payment connection.

## Measuring impact

Track credit-related support contacts per 1,000 upload starts and completed uploads per upload start. Compare a controlled rollout with a baseline and record sample size and uncertainty. Monitor quote-to-charge discrepancies, including retries and failures. Stop the rollout if unexplained discrepancies appear.

The tests verify calculations and interface behavior. They do not measure customer adoption, support savings or revenue.

