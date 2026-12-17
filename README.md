# XC Core website

The website of [XC Core](https://xccore.uk), a paragliding and paramotor
vario for Android and iPhone with a voice thermal coach, in **English and Arabic**.
Plain HTML and CSS, with one small optional script; every page works fully
with JavaScript off. No framework, no cookies, no analytics, no requests to
other sites. Served by GitHub Pages from `main` at **https://xccore.uk**
(`CNAME`).

This repository holds only the website. The app's code is elsewhere.

## Layout

| Path | What |
|---|---|
| `content/en/*.html`, `content/ar/*.html` | Each page's body in English and Arabic (header, language switch and footer are added by the build). Arabic pages are served under `/ar/`, right to left |
| `content/privacy.md` | A copy of the app's privacy policy and terms (`docs/legal/privacy-policy-and-terms.md` in the app's repo): the binding text |
| `content/ar/privacy.md` | Its Arabic translation, marked as a translation; `content/ar/privacy.source-sha256` records which English text it was made from |
| `index.html`, `*/index.html`, `ar/**`, `404.html`, `sitemap.xml` | **Generated** by `tools/build_site.py`: don't edit them by hand |
| `assets/css/site.css` | The one stylesheet (light and dark, phones first, logical properties so RTL mirrors) |
| `assets/js/site.js` | Optional extras: carousel arrows and autoplay (paused on touch, off with reduced motion), the video's teaser and "Play with sound", a one-time suggestion of the Arabic site for Arabic browsers (never a redirect) |
| `assets/img/` | Screenshots at 9:16 as WebP with JPEG fallbacks (`<name>-320/-640`), the logo's mark, the dusk scene, the topographic pattern (`topo.svg`), the Open Graph image, the Google Play, App Store and AppGallery badges (each maker's own file, unmodified, 48 px high) |
| `assets/video/` | The promo video (English and Arabic captions), the teaser, posters and caption tracks |
| `assets/fonts/` | Sora (subset to Latin) and Cairo (subset to Arabic), both SIL Open Font Licence (`OFL.txt`, `OFL-Cairo.txt`), self-hosted |
| `tools/` | `build_site.py` (the pages), `make_assets.py` (images and fonts), `make_topo.py` (the contour pattern) |

## Contact form, no email address (2026-12-15)

No page shows an email address or an app version: `--check` fails on
either (the privacy page drops the policy's "since 1.0.x" notes as it is
built). People write through the form on `/contact/` (and `/ar/contact/`):
Contact or Support (Support adds the device, the app's version and what
happened), name, email and message. It posts to **Web3Forms**, which
emails each message to the developer; the site keeps nothing. The
access key is `WEB3FORMS_ACCESS_KEY` in `tools/build_site.py` (public by
design: Web3Forms puts it in the page; it holds no email address). The
email's subject is "XC Core contact" or "XC Core support", with "(AR)"
from the Arabic page (without JavaScript always "XC Core contact"; the
topic field still says which). Spam: a hidden `botcheck` box, and
`assets/js/contact.js` refuses a message sent within 4 seconds of opening
the page. Without JavaScript the form still posts and lands on
`/contact/sent/`. The site is GitHub Pages behind Cloudflare (DNS), not
Cloudflare Pages or Netlify, so neither's forms are available.

Layout (2026-12-16): a dark panel at most 560 px wide, each label above
its own full-width box, Contact / Support as two pill buttons (Support's
fields shown only with Support chosen), Send full width on phones. The
`botcheck` box is off screen by its own inline style, `aria-hidden`,
`tabindex="-1"` and `autocomplete="off"`.

**Cache busting:** pages link `site.css`, `site.js` and `contact.js` as
`?v=<first 10 hex of the file's SHA-256>`, so a changed file gets a new
address: the form was once seen unstyled, with its honeypot showing,
because a browser kept the `site.css` from before the form. Rebuild after
changing any of the three (`--check` catches it).

## Why XC Core, and everything it does (2026-12-16)

The home page has a short "Why XC Core" (`#why`); `/features/` has the
full comparison table, "XC Core" against "Most vario apps" (`#why`, rows
become cards on phones), and "Everything XC Core does" in four groups
(`#everything`). No other app is named. Every claim was checked against
the released app's code; the table's date line says when the other apps'
side was read from the stores: update it when the table changes.

The old `/beta/` addresses send visitors on to `/download/` (`REDIRECTS`).

## Changing the site

```sh
python tools/build_site.py           # after editing content/ or the frame
python tools/build_site.py --check   # what CI runs: pages up to date, no broken internal links, Arabic policy current
```

Every change goes into both languages. Content tokens are listed at the top
of `tools/build_site.py`; a carousel is

```
{{carousel ID|Label}}
name | Caption | Alt text
{{/carousel}}
```

**The privacy policy** is kept in step with the app: after the policy
changes in the app's repo, run

```sh
python tools/build_site.py --policy ../thermal_vario/docs/legal/privacy-policy-and-terms.md
```

then translate the changes into `content/ar/privacy.md` and run
`python tools/build_site.py --arabic-policy-done`. Until then `--check`
fails. Commit the content and the generated pages.

**Screenshots** (Pillow): take them with the app at exactly 9:16
(`adb shell wm size 1080x1920`, then `wm size reset`), name them
`<name>.png` and run

```sh
python tools/make_assets.py --screens DIR
```

Anything not 9:16 is cut to 9:16 from the centre, never stretched.

The pages use **slots** (`SCREENS` in `tools/build_site.py`):
`mode-picker`, `flying-xc`, `circling-3d`, `waypoint`, `route-badge`,
`ppg-screen`, `flights`, `sound-settings`, `my-sites`, `site-forecast`,
`model-compare`, `sensors-devices`. A slot shows its own image once
`assets/img/<slot>-640.jpg` exists; until then its old stand-in (the
2026-11 Android shots: `modes`, `xc-map`, `thermal-3d`, `wp-reached`,
`badge`, `ppg`, `flight-log`, `vario-settings`), or nothing (no frame, no
slide) for a new slot. The build lists the slots still waiting. Once all
are in, delete the stand-ins' files and the column.

**Watch screenshots** (Pillow): the Watches page's galleries read the
files listed in `WATCH_SHOTS` (`tools/make_assets.py`) from the app
repository and write `assets/img/watch-<name>.webp/.jpg`, 480 px wide at
most, never enlarged:

```sh
python tools/make_assets.py --watches ../thermal_vario
```

A gallery in a page: `{{gallery round|LABEL}}` (or `rect` for the Apple
Watch), one `NAME | CAPTION | ALT` a line, then `{{/gallery}}`. Shared
blocks: `{{include NAME}}` puts in `content/<lang>/_NAME.html`. A note in
the source that never reaches the page: `{# ... #}` (the repository is public: keep private notes out).

**Measured in flight** (`_vario-test.html`): only numbers from real test
flights, compared from the IGC files (climb from the barometric altitude
over 4 s, second by second while flying); never coordinates, never a
simulation.

**Fonts** (fontTools and brotli):

```sh
python tools/make_assets.py ../thermal_vario/Assets SCREENSHOTS_DIR Sora-Variable.ttf
python tools/make_assets.py --arabic-font Cairo-Variable.ttf
```

## Rules

- Claim only what the released app does; mark what is being built or
  tested as such.
- No trackers, analytics, cookies or third-party requests (the contact
  form sends to Web3Forms only when someone presses Send).
- Nothing from the app's code, keys, secrets or pilots' flight files.
  Screenshots and the video come from the app's generated demo flight.
- The safety note stays in every page's footer: XC Core is a flight aid,
  not a certified instrument.

© 2026 Tarek Lasheen. Google Play and the Google Play logo are trademarks
of Google LLC. HUAWEI and AppGallery are trademarks of Huawei Technologies
Co., Ltd.
