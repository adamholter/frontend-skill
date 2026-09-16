# Frontend Verification

Verify the real user-facing path before reporting completion.

## Browser

- Start or reuse the local dev server.
- Use isolated headless Playwright/Chromium or another background browser path by default.
- Open the actual route, not a substitute fixture.
- Exercise the main interaction plus loading, empty, error, and responsive states that matter.
- Check console/runtime errors, failed requests, missing assets, broken fonts, and hydration failures.

## Screenshots

Capture representative desktop and mobile viewports. Inspect:

- first-viewport composition and product/brand signal
- reference fidelity in layout, scale, density, color, type, spacing, and imagery
- overlap, clipping, horizontal scroll, text fit, contrast, crop, and object position
- stable controls and dynamic content
- generated asset quality, mask edges, seams, alpha, and responsive framing

Use image or pixel comparison when a reference or before-state exists. Successful builds and tests are not visual proof.

## Three.js And Motion

For 3D or canvas work, verify that the scene is nonblank, framed correctly, moving or interactive as intended, and populated with the expected assets. Check representative pixels or frames as well as the DOM.

## Finish

Fix visible mismatches before completion. Close QA contexts opened for the task. Report what was checked and name any path that could not be verified.
