# Requirement Traceability Matrix

Source assessment brief (held privately). Review date 17 December 2026. See the [outstanding requirements review](Outstanding_Requirements_Review.md) for the previous status and evidence decisions.

Complete means the requested artifact or sampled evidence is present. Partial means some required elements remain. Unverified means evidence cannot establish the result. Missing means the requirement is not satisfied. Status does not establish human authorship.

| ID | Original requirement | Status | Evidence | Assessment |
|---|---|---|---|---|
| T1.1 | Navigation and overall UX | Complete | [Evidence](../01_Product_Testing/Testing.md) | Sampled routes, menus and responsive public views. |
| T1.2 | Registration, login, logout and sessions | Partial | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Manual sign-in and logout observed; registration submission and OAuth not observed. |
| T1.3 | Dashboard experience | Complete | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Both recent drafts reopened with saved edits. Recency changed after opening. Balance and menu checked. No settings entry visible in this menu. |
| T1.4 | Image uploading and processing | Partial | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Two PNGs processed; other formats and invalid inputs untested. |
| T1.5 | Text detection and OCR accuracy | Partial | [Evidence](../01_Product_Testing/Image_Verification.md) | Three clean strings match; one of two rotated lines remains a single region. No broad accuracy estimate. |
| T1.6 | Font matching, replacement, positioning and alignment | Partial | [Evidence](../01_Product_Testing/Image_Verification.md) | Inspector and preview reviewed; exact font and alignment fidelity remain unverified. |
| T1.7 | Preview versus final export accuracy | Unverified | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | 480 × 320 previews and 1200 × 800 labels. No file recovered. See PNG diagnostics for the inconclusive event and console checks. |
| T1.8 | Credit consumption and payment flow | Partial | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Displayed 2 to 1 to 0; purchase entry gated. Promo and checkout untested. No payment. |
| T1.9 | Mobile responsiveness and performance | Complete | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Signed-in export measured in four viewport simulations, with keyboard check and linked mobile Lighthouse results. Field performance unknown. |
| T1.10 | Issue locations, reproduction, expected and actual, severity and fixes | Complete | [Evidence](../02_Bug_Reports/Findings.md) | Two documented findings with module, steps, expected and actual, severity and proposed fix. Copy and preview scope only. |
| T1.11 | Screenshots or recordings where possible | Complete | [Evidence](../03_Screenshots/) | Screenshots retained. No video was captured. |
| T2.1 | At least five relevant competing products including starting points | Complete | [Evidence](../05_Competitor_Research/Research.md) | PhoText and ReWords plus four adjacent alternatives. Their scopes differ. |
| T2.2 | What each does better than TypeInPic | Complete | [Evidence](../05_Competitor_Research/Research.md) | Each product has a published feature comparison and conditional fit. No measured quality ranking is claimed. |
| T2.3 | Potential TypeInPic edge | Complete | [Evidence](../05_Competitor_Research/Research.md) | Focused workflow and one-time packs proposed conditionally. |
| T2.4 | Missing features and overlooked market gaps | Partial | [Evidence](../05_Competitor_Research/Research.md) | OCR review and export comparison proposed; absence of these features and segment demand were not independently established. |
| T2.5 | Pricing and monetization | Partial | [Evidence](../05_Competitor_Research/Competitor_Comparison.csv) | Five numeric competitor prices or tiers verified; PhoText numeric paid price unavailable. |
| T2.6 | Why customers pay for each product | Complete | [Evidence](../05_Competitor_Research/Research.md) | Motivations are reasoned hypotheses, not customer research. |
| T2.7 | Why choose TypeInPic over alternatives | Complete | [Evidence](../05_Competitor_Research/Research.md) | Conditional use cases and one-time pricing are explained; actual customer preference is unmeasured. |
| T2.8 | Three specific competitive opportunities | Complete | [Evidence](../05_Competitor_Research/Research.md) | Charge estimate, OCR review and export comparison with proposed measures. |
| T3.1 | Would you personally use TypeInPic | Partial | [Evidence](../06_Product_Evaluation/Evaluation.md) | Existing answer describes a marketer. A candidate's own view is absent. |
| T3.2 | Would you pay and why | Partial | [Evidence](../06_Product_Evaluation/Evaluation.md) | Conditional customer motivation given. Candidate's own willingness is absent. |
| T3.3 | Single biggest weakness | Complete | [Evidence](../06_Product_Evaluation/Evaluation.md) | Trust in fidelity and cost clarity identified. |
| T3.4 | First-time return barriers | Complete | [Evidence](../06_Product_Evaluation/Evaluation.md) | Potential misses, seams and cost surprises identified as risks. |
| T3.5 | Feature to build and what to remove or simplify | Complete | [Evidence](../06_Product_Evaluation/Evaluation.md) | The AI example prioritizes a charge estimate and simplifies competing charge labels. Candidate opinion remains unverified. |
| T3.6 | Biggest business model concern | Complete | [Evidence](../06_Product_Evaluation/Evaluation.md) | Variable processing cost versus one-time credits, with unknown economics. |
| T3.7 | Realistic market potential with reasoning | Complete | [Evidence](../06_Product_Evaluation/Evaluation.md) | Niche plausibility and evidence gaps stated. |
| T4.1 | One meaningful improvement | Complete | [Evidence](../07_Improvement_Prototype/Design.md) | Local charge estimator addresses observed terminology ambiguity. |
| T4.2 | Why selected and approach | Complete | [Evidence](../07_Improvement_Prototype/Design.md) | Design explains trade-offs and server contract dependency. |
| T4.3 | Working prototype and links | Complete | [Evidence](../07_Improvement_Prototype/README.md) | Local interface, modules and setup present. Thirteen unit tests and local UI checks passed. |
| T4.4 | Expected measurable impact | Complete | [Evidence](../07_Improvement_Prototype/Design.md) | Metrics and comparison plan proposed. Actual business impact and user outcomes remain unmeasured. |
| T5.1 | Week 1 investigation | Complete | [Evidence](../08_30_Day_Plan/Plan.md) | Architecture, incidents, tests, baselines and journey map. |
| T5.2 | Day 15 improvements | Complete | [Evidence](../08_30_Day_Plan/Plan.md) | Priorities, regression, critical fixes and design review proposed. |
| T5.3 | Day 30 shipping aim | Complete | [Evidence](../08_30_Day_Plan/Plan.md) | Reviewed change, tests, profiling and documentation subject to review. |
| T5.4 | Support and independent ownership | Complete | [Evidence](../08_30_Day_Plan/Plan.md) | Intern, senior, design and product responsibilities and dependencies. |
| T6.1 | Critical bug with regression risk | Complete | [Evidence](../09_Decision_Making/Decisions.md) | Containment, narrow fix, rollback and validation. |
| T6.2 | Disagreement with senior | Complete | [Evidence](../09_Decision_Making/Decisions.md) | Compare assumptions, experiment and communicate decision. |
| T6.3 | Early completion and unrequested improvement | Complete | [Evidence](../09_Decision_Making/Decisions.md) | Check acceptance, propose scoped work and seek owner agreement. |
| T6.4 | Three problems and limited resources | Complete | [Evidence](../09_Decision_Making/Decisions.md) | Rank possible billing harm, copy and navigation. |
| T6.5 | Unsuccessful solution after two weeks | Complete | [Evidence](../09_Decision_Making/Decisions.md) | Review evidence, stop or narrow and set decision date. |
| S1 | One organized document with bug report and evidence | Complete | [Evidence](TypeInPic_Complete_Evaluation.md) | Consolidated report includes both findings and screenshots. |
| S2 | Competitive research in document | Complete | [Evidence](TypeInPic_Complete_Evaluation.md) | Matrix, source references and opportunities included with limitations above. |
| S3 | Independent product opinion in document | Partial | [Evidence](TypeInPic_Complete_Evaluation.md) | Seven topics present with personal perspective gaps. |
| S4 | Improvement and prototype links in document | Complete | [Evidence](TypeInPic_Complete_Evaluation.md) | Local paths and setup included. |
| S5 | 30-day plan in document | Complete | [Evidence](TypeInPic_Complete_Evaluation.md) | Week 1, day 15 and day 30 included. |
| S6 | Five decision responses in document | Complete | [Evidence](TypeInPic_Complete_Evaluation.md) | All five scenarios included. |
| P1 | Independent work policy for answers, bugs and competitive analysis | Missing | [Evidence](TypeInPic_Complete_Evaluation.md) | Existing material was prepared with AI assistance. It cannot be represented as compliant independent candidate work. |
| P2 | Candidate account creation and personal walkthrough readiness | Unverified | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Manual sign-in observed; account creation and candidate's own reasoning were not verified. |
| P3 | Optional promo purchase and seven-credit exploration | Unverified | [Evidence](../01_Product_Testing/Authenticated_Test_Notes.md) | Two free credits used previously. Optional purchase was declined and is not required. Promo not tested. |
| P4 | Submission deadline and suggested completion time | Unverified | [Evidence](TypeInPic_Complete_Evaluation.md) | Brief states December 25, 2026 and suggests 72 hours from access. Submission and access time were not verified. |
