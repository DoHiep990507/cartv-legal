# Car TV Player help & legal

Help center, FAQ, Privacy Policy and Terms of Use for the Car TV Player: IPTV Video Pro iOS app, hosted with GitHub Pages.

- https://dohiep990507.github.io/cartv-legal/
- https://dohiep990507.github.io/cartv-legal/faq.html: Settings → FAQ (`AppEnvironmentValues.faqURL`)
- https://dohiep990507.github.io/cartv-legal/privacy.html: Settings → Privacy policy (`privacyURL`)
- https://dohiep990507.github.io/cartv-legal/terms.html: every Terms of Use link (`AppLinks.terms`)

## Editing

The pages are generated: edit the text in `build.py`, then run `python3 build.py` and commit. Styles live in `style.css`.

- Each page stands alone (no page tabs), because the app opens one page at a time in its in-app browser.
- Design: the app's OLED system (black canvas, #141416 surfaces, #242428 borders, #FF9900 brand, Figtree). Layout follows the TV Cast help site.
- Figtree is self-hosted (`fonts/figtree-latin.woff2`, SIL OFL) and preloaded. Don't go back to a Google Fonts `@import`: it chains two extra domains before the first paint.
- `app-icon.png` (header logo, apple-touch-icon, 180px) and `favicon.png` (64px) are exported from the app's `AppIcon.icon` with Icon Composer's `ictool` (`--export-image --platform iOS --rendition Default`). Export them again whenever the app icon changes.
- The DMCA contact must match the bundled `terms-of-use.html` in the app.

## Content rules

- Every statement must match what the app does today; check the code before adding one.
- Privacy says the app collects no personal data (no accounts, analytics, ads or tracking; playlists, logins and location stay on the iPhone). Adding Firebase, Crashlytics, ads or in-app purchases means updating Privacy (and Terms, for subscriptions) in the same release, along with the App Store privacy label.
- Driving numbers in the FAQ and Privacy (hide above 20 km/h, show after 5 s below 10 km/h) come from `CarPlayDrivingGate`; change them together.
