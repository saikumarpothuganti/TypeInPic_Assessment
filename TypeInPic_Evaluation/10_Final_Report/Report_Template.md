# TypeInPic Product and Technical Evaluation

**February 2027 Internship Assessment**

**Technical review · 17 December 2026**

AI tools drafted the evaluation, bug reports and competitive analysis. The original brief prohibits this use. This document is an AI-generated review example and does not meet the independent-work policy.

[Live credit estimator](https://saikumarpothuganti.github.io/TypeInPic_Assessment/) · [Traceability matrix](Requirement_Traceability_Matrix.md) · [Verification report](../Final_Verification_Report.md)

## Contents

{{CONTENTS}}

## 1 Executive summary

TypeInPic’s layer editor handled a simple poster edit in the tested sample. A longer replacement on a rotated sign overlapped nearby text in the preview. The two approved uploads each reduced the displayed balance by one credit. Downloaded PNG fidelity remains unknown.

The most practical first change is to show the expected charge before upload. A local prototype explains the cost and balance. Its tests pass, but its effect on customer behavior has not been measured.

## 2 Scope and method

The review combines saved browser evidence, two labeled PNG fixtures, public Playwright checks and Lighthouse lab reports. The user signed in manually and previously approved two uploads. This review used no further credits or payments.

The [image evidence review](../01_Product_Testing/Image_Verification.md) compares the source text with the saved layer lists. The [public review results](../01_Product_Testing/public-review-results.json) cover the signed-out mobile Studio, registration dialog and pricing page. No form was submitted.

## 3 Product investigation

### Text and typography

The clean poster’s three strings matched the layer list. The edit changed 50% OFF to 70% OFF. The source used Bitstream Vera Sans Bold, while the inspector displayed Work Sans and Matched. The label does not prove an exact font match.

The rotated sign contained two lines. Its layer list split the first into CAFÉ, NO and . 12. OPEN 09:00 remained together. Replacing CAFÉ with BISTRO crowded NO. The selected region showed -11 degrees. The source rotation was 12 degrees, with a potentially different angle convention.

### Background and export

The clean preview showed the replacement and border. The rotated preview retained a lined background and showed the overlap. Scaled screenshots cannot establish pixel preservation or restoration quality. Both dialogs displayed 1200 by 800 pixels. The first download event timed out, and the second button returned to its initial state. On reopening, both preview images measured 480 × 320. A [monitored free download](../01_Product_Testing/PNG_Diagnostics.md) yielded no file or console error. A free JPEG attempt showed the same symptom. HTTP status and file delivery remain unknown. Text placement, font appearance, background restoration and quality in the downloaded files remain unknown. See the [retest record](../01_Product_Testing/Authenticated_Test_Notes.md).

### Account and credits

Manual sign-in persisted across tabs. Sign-out returned the active tab to the upload gate. The other tab showed its local editor until reload. The signed-in follow-up showed the balance, Buy credits and Sign out in the account menu. Studio listed two locally saved projects with layer counts. Both drafts reopened with their saved edits at zero credits. Reopening the poster moved it to the top. The menu showed no settings link. Registration submission, OAuth and session expiry remain unverified.

The displayed balance moved from 2 to 1 to 0. The purchase entry opened account creation. The public pricing page showed no promo-code text in the targeted check. Checkout and refunds were not tested.

## 4 Documented findings

### TIP-001 Credit terminology differs

On the signed-out Studio gate, read “upload credits.” Open pricing and compare “generations” with the free-credit FAQ. The FAQ says each image or analyzed PDF page uses one credit.

The pages should describe the charge consistently. The wording may leave customers unsure when they pay. Severity is low. The sampled deductions matched the FAQ. Use a shared description and show an image and PDF example after confirming the billing contract.

[Studio gate](../03_Screenshots/public/01-studio-gate.jpg) · [Pricing](../03_Screenshots/public/09-pricing.jpg) · [FAQ text](../01_Product_Testing/Pricing_Evidence.md)

### TIP-002 Rotated replacement crowds adjacent text

In an authorized session with the rotated fixture, select CAFÉ, replace it with BISTRO and open the preview. The replacement overlaps NO in the saved example. The editor should fit the text or warn about overlap. Severity is medium because crowded signage can be hard to read.

Check the rotated text bounds against nearby regions and offer a size or position adjustment. The cause remains unverified. The downloaded result was not inspected.

[Editor](../03_Screenshots/public/21-rotated-edit.jpg) · [Preview](../03_Screenshots/public/22-second-export-preview.jpg)

## 5 Supporting screenshots

![Clean edit inspector](../03_Screenshots/public/18-first-edit-style.jpg)

![Rotated edit preview](../03_Screenshots/public/22-second-export-preview.jpg)

## 6 Performance and accessibility

The [signed-in export checks](../01_Product_Testing/Authenticated_Test_Notes.md) found no horizontal overflow at desktop, tablet or phone widths. In landscape, keyboard navigation brought the download button into view. A phone-width layer selection could not be confirmed after rotation. The public mobile Studio check returned HTTP 200 and showed no horizontal overflow at 390 pixels. The registration dialog opened without submission.

The Lighthouse 12.8.2 mobile simulated runs scored the homepage 72 for performance and 100 for accessibility. Studio scored 70 and 96. These are single lab runs. The Studio label audit flagged a clipped file input. Screen-reader behavior still needs review.

The clean scan was still running at 118.3 seconds and first observed ready at 148.8 seconds. The rotated scan was first observed ready at 9.9 seconds. These observations include tool overhead and do not establish typical processing time.

## 7 Competitive intelligence

Prices below are published examples. The features come from vendor pages, and output quality was not tested against TypeInPic.

{{MATRIX}}

{{RESEARCH}}

## 8 Product evaluation

{{EVALUATION}}

## 9 Proposed improvement

{{DESIGN}}

[Prototype setup](../07_Improvement_Prototype/README.md) · [Interface](../07_Improvement_Prototype/index.html) · [Tests](../07_Improvement_Prototype/estimate.test.mjs)

## 10 Prototype verification

The local prototype shows a cost summary, identifies invalid fields and resets inputs. Thirteen calculation tests passed. The Edge test passed shortfall, field focus, status announcements, reset and keyboard submission. The [affordable-page shortcut](../03_Screenshots/estimate-320.png) lets users recalculate a PDF estimate within their balance. Layout checks passed at 320, 390, 768 and 1280 pixels. These tests do not measure business impact.

## 11 First 30 days

{{PLAN}}

## 12 Decision making

{{DECISIONS}}

## 13 Conclusion

The sample supports a focused improvement to charge clarity. The rotated preview also warrants a bounds check. More evidence is needed to judge export fidelity, reliability across image types and customer demand.

## 14 References

- [TypeInPic Studio](https://typeinpic.com/studio) and [pricing](https://typeinpic.com/pricing)
- [PhoText](https://photext.ai/) and [ReWords pricing](https://rewords.ai/pricing/)
- [Photoshop plans](https://www.adobe.com/products/photoshop/plans.html) and [Content-Aware Fill](https://helpx.adobe.com/photoshop/desktop/repair-retouch/remove-objects-fill-space/remove-objects-with-content-aware-fill.html)
- [Canva Grab Text](https://www.canva.com/features/edit-text-in-image/) and [pricing](https://www.canva.com/pricing/)
- [Cleanup.pictures](https://cleanup.pictures/)
- [Acrobat scanned editing](https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/edit-scans.html) and [plans](https://www.adobe.com/acrobat/plans.html)
- [Competitor source checks](../05_Competitor_Research/Competitor_Claim_Verification.md)

## 15 Limitations

The [manual testing guide](Manual_Checklist.md) prioritizes the 15 remaining checks.

The two fixtures do not establish general OCR accuracy. Other formats, non-Latin text, exact font and color preservation, failed-operation refunds, checkout and downloaded PNG fidelity remain unverified. No paid competitor tests or customer study were performed.

The brief requires independent candidate work. The AI-generated examples here cannot meet that requirement.

