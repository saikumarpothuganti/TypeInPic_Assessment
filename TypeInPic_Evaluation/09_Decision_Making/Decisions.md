# Engineering decision scenarios

These AI-generated examples use hypothetical TypeInPic situations. They do not describe incidents observed in production or the candidate’s own decisions.

## Critical bug with regression risk

**Assessment.** Determine whether a suspected double charge is reproducible, who is affected and whether retries increase exposure.

**Options and trade-offs.** Rollback or disable the affected path if harm is ongoing. A narrow fix retains availability but may affect concurrent uploads. A broad billing rewrite carries greater regression risk.

**Action and communication.** Notify the incident owner with the reproduction, affected scope and containment options. Contain ongoing harm, add a reproducing test and stage the smallest reviewed fix with a rollback trigger.

**Validation.** Test retries, concurrent requests and failed processing against the billing contract. Monitor charge discrepancies during a gradual rollout.

## Disagreement with a senior

**Assessment.** Identify the disputed assumption and decision deadline, such as whether synchronous OCR meets the response budget.

**Options and trade-offs.** Keep the proposed design, adopt a queue or run a time-boxed experiment. A queue adds operational complexity while a synchronous path may block users.

**Action and communication.** Share a short written comparison with latency, correctness and maintenance criteria. Agree on the experiment with the senior and raise unresolved material risk through the team process.

**Validation.** Run the same fixtures under comparable load and revisit the decision if the agreed threshold is crossed.

## Work completed early

**Assessment.** Check acceptance criteria, review status and test coverage before treating the work as complete.

**Options and trade-offs.** Improve regression tests, propose a small UX experiment or take the next backlog item. An unplanned production feature risks scope drift.

**Action and communication.** Offer the owner a scoped proposal tied to the observed credit wording discrepancy, including effort and expected benefit. Obtain agreement on priority.

**Validation.** Test the prototype with representative users or review it with design, then record findings and remaining work.

## Three problems and limited capacity

**Assessment.** Compare a possible credit error, confusing pricing copy and slow gallery navigation. Establish frequency, severity and evidence for each.

**Options and trade-offs.** Investigate or contain the financial risk, ship a low-cost copy correction, or profile navigation. A confirmed charge error takes precedence. Unconfirmed risk still warrants a bounded investigation.

**Action and communication.** Share the ranking, capacity and deferred work with product. Ship copy only if it does not delay containment.

**Validation.** Reassess using billing records available to the authorized team, support volume and measured navigation timings.

## Failed proposal after two weeks

**Assessment.** Compare results with the agreed success and guardrail metrics. Check sample size, implementation and whether the hypothesis was actually tested.

**Options and trade-offs.** Stop, narrow the proposal or test an alternative. Continuing without evidence uses capacity and may expose users to a poor experience.

**Action and communication.** Present the evidence and cost to the owner. Stop or revise if the hypothesis lacks support, and time-box any follow-up with a decision date.

**Validation.** Define a measurable threshold and stop condition for the next experiment. Document the outcome for future planning.
