# Product testing

Environment: Windows Edge with Playwright, interactive browser automation and Lighthouse. Date 17 December 2026.

All 16 public Playwright checks passed after waiting for the upload gate to hydrate. The first immediate assertion failed during loading. The public run recorded an expected 401 on the signed-out session check and matching console error. Six public routes returned HTTP 200.

The user manually signed in and authorized two credits. Two PNG fixtures were processed and the displayed balance changed from 2 to 1 to 0. See Authenticated_Test_Notes.md for OCR, editing, timing and export observations. Sign out returned the active tab to the gate and the original tab returned to the gate on reload.

Public demo controls, navigation, responsive layouts, empty sign-in validation and pricing selection were exercised. The authenticated image tests used known text and font. The rotated replacement overlapped an adjacent region in preview. Downloaded file fidelity remains unverified.

## Coverage limits

Registration submission, Google OAuth, password reset delivery, long-term session expiry, history and settings remain unverified. JPEG, WEBP, PDF validation, non-Latin OCR, decorative fonts, failure refunds and promo entry were not tested. No payment was made. Lighthouse performance traces failed with NO_NAVSTART. Accessibility scores are automated indicators only.

The Lighthouse 12.8.2 read-only retry completed on both public pages using mobile simulated throttling. See Performance_Report.md and the lighthouse-retry HTML and JSON files for the lab results. These are single runs.

No destructive or security probing was performed.

