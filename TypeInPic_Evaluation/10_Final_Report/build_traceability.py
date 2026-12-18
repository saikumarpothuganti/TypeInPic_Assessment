from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
out=root/'10_Final_Report'
# Status describes evidence in the project, not independent authorship.
refs={
 'test':'../01_Product_Testing/Testing.md','auth':'../01_Product_Testing/Authenticated_Test_Notes.md',
 'cases':'../01_Product_Testing/Test_Cases.csv','perf':'../01_Product_Testing/Performance_Report.md',
 'bugs':'../02_Bug_Reports/Findings.md','shots':'../03_Screenshots/',
 'research':'../05_Competitor_Research/Research.md','prices':'../05_Competitor_Research/Competitor_Comparison.csv',
 'eval':'../06_Product_Evaluation/Evaluation.md','design':'../07_Improvement_Prototype/Design.md',
 'proto':'../07_Improvement_Prototype/README.md','plan':'../08_30_Day_Plan/Plan.md',
 'dec':'../09_Decision_Making/Decisions.md','report':'TypeInPic_Complete_Evaluation.md',
 'perfjson':'../01_Product_Testing/Performance_Report.md',
 'image':'../01_Product_Testing/Image_Verification.md',
 'public':'../01_Product_Testing/public-review-results.json'
}
data="""T1.1|Navigation and overall UX|Complete|test|Sampled routes, menus and responsive public views.
T1.2|Registration, login, logout and sessions|Partial|auth|Manual sign-in and logout observed; registration submission and OAuth not observed.
T1.3|Dashboard experience|Complete|auth|Both recent drafts reopened with saved edits. Recency changed after opening. Balance and menu checked. No settings entry visible in this menu.
T1.4|Image uploading and processing|Partial|auth|Two PNGs processed; other formats and invalid inputs untested.
T1.5|Text detection and OCR accuracy|Partial|image|Three clean strings match; one of two rotated lines remains a single region. No broad accuracy estimate.
T1.6|Font matching, replacement, positioning and alignment|Partial|image|Inspector and preview reviewed; exact font and alignment fidelity remain unverified.
T1.7|Preview versus final export accuracy|Unverified|auth|480 × 320 previews and 1200 × 800 labels. No file recovered. See PNG diagnostics for the inconclusive event and console checks.
T1.8|Credit consumption and payment flow|Partial|auth|Displayed 2 to 1 to 0; purchase entry gated. Promo and checkout untested. No payment.
T1.9|Mobile responsiveness and performance|Complete|auth|Signed-in export measured in four viewport simulations, with keyboard check and linked mobile Lighthouse results. Field performance unknown.
T1.10|Issue locations, reproduction, expected and actual, severity and fixes|Complete|bugs|Two documented findings with module, steps, expected and actual, severity and proposed fix. Copy and preview scope only.
T1.11|Screenshots or recordings where possible|Complete|shots|Screenshots retained. No video was captured.
T2.1|At least five relevant competing products including starting points|Complete|research|PhoText and ReWords plus four adjacent alternatives. Their scopes differ.
T2.2|What each does better than TypeInPic|Complete|research|Each product has a published feature comparison and conditional fit. No measured quality ranking is claimed.
T2.3|Potential TypeInPic edge|Complete|research|Focused workflow and one-time packs proposed conditionally.
T2.4|Missing features and overlooked market gaps|Partial|research|OCR review and export comparison proposed; absence of these features and segment demand were not independently established.
T2.5|Pricing and monetization|Partial|prices|Five numeric competitor prices or tiers verified; PhoText numeric paid price unavailable.
T2.6|Why customers pay for each product|Complete|research|Motivations are reasoned hypotheses, not customer research.
T2.7|Why choose TypeInPic over alternatives|Complete|research|Conditional use cases and one-time pricing are explained; actual customer preference is unmeasured.
T2.8|Three specific competitive opportunities|Complete|research|Charge estimate, OCR review and export comparison with proposed measures.
T3.1|Would you personally use TypeInPic|Partial|eval|Existing answer describes a marketer. A candidate's own view is absent.
T3.2|Would you pay and why|Partial|eval|Conditional customer motivation given. Candidate's own willingness is absent.
T3.3|Single biggest weakness|Complete|eval|Trust in fidelity and cost clarity identified.
T3.4|First-time return barriers|Complete|eval|Potential misses, seams and cost surprises identified as risks.
T3.5|Feature to build and what to remove or simplify|Complete|eval|The AI example prioritizes a charge estimate and simplifies competing charge labels. Candidate opinion remains unverified.
T3.6|Biggest business model concern|Complete|eval|Variable processing cost versus one-time credits, with unknown economics.
T3.7|Realistic market potential with reasoning|Complete|eval|Niche plausibility and evidence gaps stated.
T4.1|One meaningful improvement|Complete|design|Local charge estimator addresses observed terminology ambiguity.
T4.2|Why selected and approach|Complete|design|Design explains trade-offs and server contract dependency.
T4.3|Working prototype and links|Complete|proto|Local interface, modules and setup present. Thirteen unit tests and local UI checks passed.
T4.4|Expected measurable impact|Complete|design|Metrics and comparison plan proposed. Actual business impact and user outcomes remain unmeasured.
T5.1|Week 1 investigation|Complete|plan|Architecture, incidents, tests, baselines and journey map.
T5.2|Day 15 improvements|Complete|plan|Priorities, regression, critical fixes and design review proposed.
T5.3|Day 30 shipping aim|Complete|plan|Reviewed change, tests, profiling and documentation subject to review.
T5.4|Support and independent ownership|Complete|plan|Intern, senior, design and product responsibilities and dependencies.
T6.1|Critical bug with regression risk|Complete|dec|Containment, narrow fix, rollback and validation.
T6.2|Disagreement with senior|Complete|dec|Compare assumptions, experiment and communicate decision.
T6.3|Early completion and unrequested improvement|Complete|dec|Check acceptance, propose scoped work and seek owner agreement.
T6.4|Three problems and limited resources|Complete|dec|Rank possible billing harm, copy and navigation.
T6.5|Unsuccessful solution after two weeks|Complete|dec|Review evidence, stop or narrow and set decision date.
S1|One organized document with bug report and evidence|Complete|report|Consolidated report includes both findings and screenshots.
S2|Competitive research in document|Complete|report|Matrix, source references and opportunities included with limitations above.
S3|Independent product opinion in document|Partial|report|Seven topics present with personal perspective gaps.
S4|Improvement and prototype links in document|Complete|report|Local paths and setup included.
S5|30-day plan in document|Complete|report|Week 1, day 15 and day 30 included.
S6|Five decision responses in document|Complete|report|All five scenarios included.
P1|Independent work policy for answers, bugs and competitive analysis|Missing|report|Existing material was prepared with AI assistance. It cannot be represented as compliant independent candidate work.
P2|Candidate account creation and personal walkthrough readiness|Unverified|auth|Manual sign-in observed; account creation and candidate's own reasoning were not verified.
P3|Optional promo purchase and seven-credit exploration|Unverified|auth|Two free credits used previously. Optional purchase was declined and is not required. Promo not tested.
P4|Submission deadline and suggested completion time|Unverified|report|Brief states December 25, 2026 and suggests 72 hours from access. Submission and access time were not verified.
"""
rows=[line.split('|') for line in data.strip().splitlines()]
names=['ID','Requirement','Status','Evidence','Assessment']
with (out/'Requirement_Traceability_Matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f); w.writerow(names)
 for i,req,status,ref,note in rows: w.writerow([i,req,status,refs[ref],note])
text=['# Requirement Traceability Matrix','','Source assessment brief (held privately). Review date 17 December 2026. See the [outstanding requirements review](Outstanding_Requirements_Review.md) for the previous status and evidence decisions.','',
'Complete means the requested artifact or sampled evidence is present. Partial means some required elements remain. Unverified means evidence cannot establish the result. Missing means the requirement is not satisfied. Status does not establish human authorship.','',
'| ID | Original requirement | Status | Evidence | Assessment |','|---|---|---|---|---|']
for i,req,status,ref,note in rows:
 text.append(f'| {i} | {req} | {status} | [Evidence]({refs[ref]}) | {note} |')
(out/'Requirement_Traceability_Matrix.md').write_text('\n'.join(text)+'\n',encoding='utf-8')
print(len(rows),'requirements')

