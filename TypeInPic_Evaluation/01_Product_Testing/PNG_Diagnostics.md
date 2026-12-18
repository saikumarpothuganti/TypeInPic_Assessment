# PNG download investigation

17 December 2026 · AI-assisted browser observations · [Earlier attempts](Authenticated_Test_Notes.md)

**T1.7 remains unverified.** The in-app browser did not yield a file. The cause is unresolved. No new image was uploaded or edited.

| Signal | One instrumented retry on the saved BISTRO edit |
|---|---|
| Studio | Free download was visible. Download PNG became disabled during Preparing Download and returned to idle. No failure or success message was visible at the final check. |
| Console | The tab returned no warning or error entries before or after the click. |
| Network visibility | The browser resource inventory listed 46 assets including /api/export both before and after. It exposed no status, response size or per-click request history. A repeated URL can appear once. This cannot establish whether a new request succeeded or even ran. |
| Download | The event listener registered before the click yielded no file within 20 seconds. The top-level Downloads folder had no PNG, .part or .crdownload modified during the five-minute check window. |

The earlier browser restriction applied to direct retrieval of the embedded preview. It does not establish that the normal download was blocked. A missed automation event, a browser restriction and an application failure all remain possible. No new defect was counted.

## One manual check to distinguish causes

1. Use the browser profile that holds the drafts. If it lacks DevTools, record that limit and use its download list. Do not re-upload or transfer the project to force a test.
2. Open the café draft and Export. Confirm Free download. Open DevTools if available, enable Preserve log in Network, clear the Network view and select All. Keep Console available. Note the time and click Download PNG once.
3. Inspect the new export request if present. Record status, content type, transferred size and any readable error. Check the browser download list and destination. Save a redacted screenshot of the outcome. Omit headers containing credentials, signed URLs and raw HAR files.
4. A saved, decodable PNG with no automation event supports an event-capture limitation. An explicit blocked-download entry supports browser enforcement. A reproducible server error or invalid response warrants application investigation. A successful HTTP status alone does not establish a valid PNG. A missing request can also reflect local rendering.
5. If successful, save the poster through the same free flow. Keep both original files unchanged. Pair each with its [saved evidence](Image_Verification.md). Record actual dimensions, edited strings, baseline, letterforms, overlap and background continuity. Compare untouched regions to the corresponding source at full size. Compare the visual layout at preview scale separately. A scaled screenshot cannot prove pixel equality.

## Alternate format control

The café JPG option disclosed white transparency flattening, quality controls and a free download. One JPEG request went from Preparing Download back to idle. No event arrived within 8.5 seconds. The tab returned zero console warnings or errors. The host Downloads check found no recent JPG, JPEG, PNG or CRDOWNLOAD in the eight-minute window. This extends the symptom to another format without isolating its cause.

Only the in-app browser held the local drafts. Its available controls exposed neither download permissions and destination settings nor response headers, content type or request status. Windows Downloads is a search location, not a confirmed browser destination. Edge ran the local prototype separately and had no shared draft session available. No profile data was transferred. The poster was checked for free PNG availability without repeating the earlier failed request.
