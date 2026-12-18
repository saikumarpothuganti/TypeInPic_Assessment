# Performance report

Date 17 December 2026. Windows Edge, headless Playwright. Timings are single navigation observations in one browser context. Cache state differs.

| Viewport | DOM content loaded ms | Load ms |
|---|---:|---:|
| layout-1280 | 740.8 | 1030.5 |
| layout-768 | 124.5 | 220.5 |
| layout-390 | 212.1 | 317.8 |

Lighthouse 13.9.0 accessibility scores were 100 home and 94 Studio. Initial performance traces returned NO_NAVSTART on both pages. The 12.8.2 retry completed with mobile simulated throttling.

Studio label audit flagged a clipped file input with tabindex -1. Review with assistive technology. The visible Choose File button has an accessible name.

The signed-out session check returned HTTP 401 and a matching console error. Raw browser traces are private.

## Approved image tests

The clean PNG was still scanning at 118.3 seconds and first observed ready at 148.8 seconds. The rotated PNG was first observed ready at 9.9 seconds. These are observation bounds including automation overhead, not precise processing times. See Authenticated_Test_Notes.md.

home: performance 72, accessibility 100, FCP 1036 ms, LCP 5998 ms. Single mobile simulated lab run.

studio: performance 70, accessibility 96, FCP 944 ms, LCP 9721 ms. Single mobile simulated lab run.
