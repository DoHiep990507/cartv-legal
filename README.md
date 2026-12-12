# Car TV Player help & legal

Help center, FAQ, Privacy Policy and Terms of Use for the Car TV Player: IPTV Video Pro iOS app, hosted with GitHub Pages.

- https://dohiep990507.github.io/cartv-legal/
- https://dohiep990507.github.io/cartv-legal/faq.html: Settings → FAQ (`AppEnvironmentValues.faqURL`)
- https://dohiep990507.github.io/cartv-legal/privacy.html: Settings → Privacy policy (`privacyURL`)
- https://dohiep990507.github.io/cartv-legal/terms.html: every Terms of Use link (`AppLinks.terms`)

Translations live in a folder per language, with the same page names: `zh-Hans/`, `ja/`, `de/`
(for example https://dohiep990507.github.io/cartv-legal/ja/terms.html). The app opens the folder of the language picked in
the app (`AppLinks.helpPage`); English stays at the root.

## Editing

The pages are generated: the text lives in `i18n/<lang>.json` (`en`, `zh-Hans`, `ja`, `de`), the markup in `build.py`.
Edit the JSON, then run `python3 build.py` and commit. Styles live in `style.css`.

- English is the source. Change `i18n/en.json` first, then the same keys in every other language, so no page falls behind.
- Each translation sets `prevails` ("if it differs, the English version prevails"), shown under the effective date of
  Privacy and Terms. English leaves it `null`.
- In-app names (buttons, screens) must match the app's String Catalog (`Localizable.xcstrings`) in that language.

- Each page stands alone (no page tabs), because the app opens one page at a time in its in-app browser.
- Design: the app's OLED system (black canvas, #141416 surfaces, #242428 borders, #FF9900 brand, Figtree). Layout follows the TV Cast help site.
- Figtree is self-hosted (`fonts/figtree-latin.woff2`, SIL OFL) and preloaded. Don't go back to a Google Fonts `@import`: it chains two extra domains before the first paint.
- `app-icon.png` (header logo, apple-touch-icon, 180px) and `favicon.png` (64px) are exported from the app's `AppIcon.icon` with Icon Composer's `ictool` (`--export-image --platform iOS --rendition Default`). Export them again whenever the app icon changes.
- The DMCA contact must match the bundled `terms-of-use.html` in the app.

## Content rules

- Every statement must match what the app does today; check the code before adding one.
- Privacy says the app collects no personal data (no accounts, analytics, ads or tracking; playlists and logins stay on the iPhone) and does not use location. CarTV Pro is an App Store subscription: Privacy (Purchases) and Terms (Subscriptions) describe it. Adding Firebase, Crashlytics, ads or other purchases means updating Privacy and Terms in the same release, along with the App Store privacy label.
- In the car the app is audio only (CarPlay audio entitlement): no video on the car screen, no speed gate, no location. If car video ships, add back the Location section and the driving FAQ with the numbers from `CarPlayDrivingGate`.
