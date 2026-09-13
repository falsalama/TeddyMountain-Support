# Teddy Mountain website

Public home, support and privacy pages for Teddy Mountain.

## Publishing

GitHub Pages publishes the root of `main` to:

https://falsalama.github.io/TeddyMountain-Support/

There is no build step, framework, JavaScript bundle or third-party font service.
Push changes to `main`, then check the GitHub Pages deployment before assuming
they are live.

Keep `support.html` and `privacy.html` at their existing paths: these are public
support and privacy links used by the app's App Store listing.

## Local preview

From this directory:

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

Open http://127.0.0.1:8080/ and check all three pages at phone, tablet and desktop
widths. Support answers use native HTML disclosure controls and work without
JavaScript. Check keyboard navigation, image loading, contact links and privacy
section links after changes.

## Content and artwork

- `styles.css` is shared by all pages.
- Ted, Pom Pom and the logo come from the Teddy Mountain app's own asset catalog.
  WebP versions reduce transfer size; the small PNG is the favicon.
- The redesign preserves the privacy policy wording dated 26 June 2026.
  Its substantive promises must be checked against the app whenever data handling
  changes; changing the page design does not update the policy date.
- Contact: `dannygriffin@yahoo.com`.
- App Store: https://apps.apple.com/gb/app/teddy-mountain/id6760923488
