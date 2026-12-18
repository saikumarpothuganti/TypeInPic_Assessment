# Image Editing Evidence Review

AI-assisted review of the existing fixtures and screenshots. No new image was uploaded or downloaded.

## Text recognition

The [ground truth](fixtures/ground-truth.json) records three clean lines and two rotated lines. The [clean layer list](../03_Screenshots/public/17-first-layers.jpg) displays SUMMER SALE, 50% OFF and STORE 12. All three match the source exactly in this sample.

The [rotated layer list](../03_Screenshots/public/20-second-layers.jpg) displays . 12, NO, CAFÉ and OPEN 09:00. OPEN 09:00 matches a complete source line. The first source line is split across three regions. The characters can be reconstructed by reading the regions in their visual order, but the list order differs. This is a manual comparison of two fixtures, not a general OCR accuracy estimate.

## Typography and position

The [fixture generator](make_fixtures.py) uses Bitstream Vera Sans Bold. The [clean edit inspector](../03_Screenshots/public/18-first-edit-style.jpg) shows Work Sans and Matched. These family names differ, so the label alone does not establish an exact match. The source text color is #183F39. The screenshot shows a swatch, with no independently verified color value for the rendered replacement.

The [rotated edit](../03_Screenshots/public/21-rotated-edit.jpg) shows a selected region at -11 degrees and the approximate Inter font. The source was rotated by 12 degrees in the image generator. The sign conventions may differ, so these numbers do not establish a one-degree error. Replacing CAFÉ with BISTRO crowds NO in the canvas and [preview](../03_Screenshots/public/22-second-export-preview.jpg). This is a visible positioning issue in this example.

## Background and preview

The [clean preview](../03_Screenshots/public/19-export-preview.jpg) shows the replacement and surrounding border. The rotated preview still shows the lined background. Scaled JPEG screenshots cannot establish whether the erased area or untouched pixels match the source. No precise restoration or color error was measured. Renderer warnings in the [test notes](Authenticated_Test_Notes.md) do not establish a cause.

## Downloaded PNG fidelity

The preview showed 1200 by 800 pixels. The prior first download event timed out and the second button returned to its initial state. Neither proves a failed export. A local inventory found only the two source fixtures at 1200 by 800 in the project and no matching PNG in Downloads. No exported PNG was available for a pixel comparison.

If an existing export is available, provide its path and identify the matching source. Compare dimensions, the intended edit region and pixels outside that region after accounting for color mode and alpha. Avoid treating the preview as a substitute for the downloaded file. No new credit use is authorized.

