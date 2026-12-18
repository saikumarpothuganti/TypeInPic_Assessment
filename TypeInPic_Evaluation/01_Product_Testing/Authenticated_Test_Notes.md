# Approved image tests

Date 17 December 2026. The user signed in manually and authorized two credits. No payment was made. The account balance displayed 2 before upload, 1 after clean-poster.png and 0 after rotated-cafe.png. No extra uploads were submitted.

## Clean poster

The source contains SUMMER SALE, 50% OFF and STORE 12 in Bitstream Vera Sans Bold. The layer list showed all three strings exactly. Editing 50% OFF to 70% OFF updated the layer. The inspector displayed Work Sans and a Matched label. The known source font differs from that displayed family. This does not establish pixel-level font fidelity.

The scan was still visible at 118252 ms after file selection began. The first observed ready state was at 148828 ms. These are observation bounds, including tool overhead and intermittent checks. The exact processing completion time is unknown.

## Rotated cafe

The source contains CAFÉ NO. 12 and OPEN 09:00 over a lined background, rotated 12 degrees. The first observed ready state was 9892 ms after selection began. The layer list showed . 12, NO, CAFÉ and OPEN 09:00. This preserves the visible characters in separate regions but changes line grouping and order. The selected CAFÉ region displayed rotation -11 degrees in Position.

Replacing CAFÉ with BISTRO produced visible crowding and overlap with the adjacent NO in the canvas and export preview. The inspector showed an approximate or close-match font. Console warnings included approximate-region-opt-in-required and patch-or-mask-raster-unavailable. These messages are observations, and the underlying cause was not verified.

## Export and session

Both export dialogs showed 1200 by 800 pixels and free download. Download PNG was clicked once for each image. The first browser download event timed out after 15 seconds. The second button briefly displayed Preparing Download and returned to Download PNG. No matching file was found in the host Downloads directory. The browser may handle downloads elsewhere. Final file contents and pixel fidelity could not be verified.

The account menu showed balance, Buy credits and Sign out. Sign out returned the second tab to the upload gate. The first tab retained its existing local editor view until reload, after which it also showed the sign-in gate. A second tab had displayed the signed-in account before logout. No protected API access was tested after logout. No dedicated history or settings entry was visible in the account menu.

Screenshots 15-first-analysis.png.jpg through 22-second-export-preview.jpg record the observed UI. Test fixtures and ground truth are in fixtures. No credentials, cookies or tokens were saved.

The signed-out purchase entry point opened the account creation dialog. Checkout and promo-code entry were not reached. No payment was made.

## Signed-in follow-up

After the user signed in again, the Studio displayed 0 credits and two locally saved recent projects with layer counts. The account menu displayed an account identity, upload-credit balance, Buy credits and Sign out. No settings or separate history entry was visible in the menu. The recent projects were not opened or deleted. No upload, purchase or sign-out was performed in this follow-up. Account identity and email are omitted from this record.

## Saved draft retest · 17 December 2026

In the signed-in browser at zero credits, open Recent Projects, select the poster, inspect Export, then open Layers. Reload Studio and select the café. Inspect Layers and Export. Neither draft required a new upload. The poster moved to the top with Just now after reopening. The account menu offered Buy credits and Sign out, with no settings link visible.

| Accessible UI observation | clean-poster.png | rotated-cafe.png |
|---|---|---|
| Restored layers and edit | 3, 70% OFF | 4, BISTRO |
| Natural preview dimensions | 480 × 320 | 480 × 320 |
| Advertised output | 1200 × 800 | 1200 × 800 |
| Free PNG download event | None within 4 s, Preparing Download then idle | None within 12 s, idle at check |

Both dialogs offered PNG, JPG, WEBP and PDF. Browser policy blocked saving the embedded poster preview directly. The poster editor and café export dialog both measured 639 CSS pixels across with equal document width. Mobile layer controls worked. This checks horizontal overflow only.

After the attempts, a recursive PNG header and filename check covered 89 workspace files and 810 Downloads files. Only the two source fixtures matched 1200 × 800 or the project and fixture name filters. Renamed, resized or browser-managed files could escape this search. The event timeouts do not establish a product failure. See [poster](../03_Screenshots/public/18-first-edit-style.jpg) and [café](../03_Screenshots/public/22-second-export-preview.jpg) for prior visual evidence. These observations are a written browser record.

## Signed-in viewport and format checks

17 December 2026 · In-app browser · Saved café draft · CSS pixels

| Viewport | Document width | JPEG button bottom before focus |
|---|---|---|
| 1280 × 900 | 1280 | 761 |
| 768 × 1024 | 768 | 823 |
| 390 × 844 | 390 | 749 |
| 844 × 390 | 844 | 657 |

Keyboard focus and Tab brought the landscape control to 353 px. The extra vertical scrolling is a usability consideration. No page-wide horizontal overflow appeared. At 390 px the Layers control responded, but automation could not select BISTRO by exact text after rotation. The style panel opened. At restored size Position expanded on the . 12 layer, with left, center, right and justify controls available. No style values were changed. The selection issue needs a touch-device reproduction before classification.

After reload the poster reopened. Its 390 × 844 PNG dialog showed 70% OFF, 1200 × 800, free download and zero credits. The button bottom was at 729 px. The screenshot was captured in the browser conversation only. These are simulated layouts. See [lab performance](Performance_Report.md) for the separate speed assessment.
