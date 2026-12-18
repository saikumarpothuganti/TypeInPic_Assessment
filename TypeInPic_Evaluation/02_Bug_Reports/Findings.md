# Documented Findings

These AI-drafted reports describe the existing observations. The first is a copy inconsistency. The second is a preview issue for one fixture.

## TIP-001 Credit terminology differs across pages

**Location and environment:** Studio upload gate and pricing page, Windows Edge, signed out, 17 December 2026.

**Steps**
1. Open [Studio](https://typeinpic.com/studio) and read the upload gate.
2. Open [pricing](https://typeinpic.com/pricing) and read the introduction.
3. Expand the free-credit FAQ and compare the units.

**Expected:** The pages explain the same charge event in consistent terms.

**Actual:** Studio says upload credits. Pricing introduces full-resolution generations. The FAQ says each image or analyzed PDF page uses one credit and re-editing or re-downloading is free.

**Severity:** Low, P2. The wording may make users uncertain about cost. The two tested uploads each reduced the balance by one. No billing error was established.

**Evidence:** [Studio gate](../03_Screenshots/public/01-studio-gate.jpg), [pricing](../03_Screenshots/public/09-pricing.jpg), [FAQ text](../01_Product_Testing/Pricing_Evidence.md).

**Suggested fix:** Use a shared charge description on both pages and show an image and PDF example. Confirm the wording against the billing contract.

## TIP-002 Longer rotated replacement overlaps nearby text

**Location and environment:** Signed-in Studio canvas and export preview, Windows Edge, 17 December 2026.

**Steps**
1. In an authorized test session, open the existing rotated-cafe project or use the [source fixture](../01_Product_Testing/fixtures/rotated-cafe.png) if an upload is separately authorized.
2. Select CAFÉ and replace it with BISTRO.
3. Inspect the canvas and export preview near NO.

**Expected:** The replacement fits the available space or the editor warns about overlap.

**Actual:** BISTRO crowds the adjacent NO in the canvas and preview. The selected region shows a rotation of -11 degrees. The downloaded image was not available for inspection.

**Severity:** Medium, P2. Crowded text can make a sign difficult to read. The issue was observed in this sample only.

**Evidence:** [Editor](../03_Screenshots/public/21-rotated-edit.jpg), [preview](../03_Screenshots/public/22-second-export-preview.jpg).

**Suggested fix:** Check the rotated bounds of the replacement against nearby text. Offer a warning and a size or position adjustment. A bounds mismatch is a possible cause and needs engineering verification.

## Other observations

The clean scan was still running at 118.3 seconds and first observed ready at 148.8 seconds. The rotated scan was first observed ready at 9.9 seconds. These intervals include observation overhead and do not establish typical processing time. The rotated line also appeared in several layers. See the [image review](../01_Product_Testing/Image_Verification.md).

