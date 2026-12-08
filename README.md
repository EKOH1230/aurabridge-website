# AuraBridge website

A static B2B website for AuraBridge, a brand of Hong Kong Bright Bridge Group Co., Limited. It introduces the company and shows the range in three groups: seven scalp-care devices (KH-2406, KH-2307, KH-2306A, KH-2401C, KH-2408, KH-2205, KH-2403A), two facial-care devices (SR-2003B, SR-1903), and one alternating-pressure air mattress (OB-1600).

**View the website:** https://ekoh1230.github.io/aurabridge-website/

## View locally

Open `index.html` in a browser, or serve the folder with any static file server. The site uses plain HTML, CSS, and a small JavaScript file, with no build step required to view it. To regenerate pages after editing copy, run `python3 scripts/build_pages.py`.

## Pages

- `index.html` — home
- `products.html` — all models, grouped as scalp care, facial care, and the air mattress
- `about.html` — what AuraBridge does
- `partnerships.html` — how a wholesale conversation can start
- `contact.html` — addresses, email, phone, and the quote form
- `legal.html` — legal notice
- `privacy.html` — privacy policy (GDPR Article 13)
- `cookies.html` — cookie policy
- `terms.html` — terms of use
- `products/<model>.html` — one detail page per model

Copy for KH-2406, KH-2307 and OB-1600 lives in `scripts/content.py`. Copy, specs and images for the models added in November 2026 live in `scripts/range_products.py`.

English is at the site root. Simplified Chinese, French, German, and Spanish copies are under `zh/`, `fr/`, `de/`, and `es/`. Shared assets live in `assets/`. The header mark is `assets/aurabridge-logo.png`, the original bridge drawing with heavier strokes.

## Fonts

Headings use Source Serif 4 and body text uses Source Sans 3, both designed by Adobe and licensed under the SIL Open Font License, Version 1.1. The font files are hosted in `assets/fonts/`; licence texts are in those folders. The site does not load fonts from a third-party CDN.

## Privacy and forms

The site sets no cookies, uses no sessionStorage, and loads no analytics or other third-party resources. The only browser storage is the localStorage key `ab-theme` (the visitor's light/dark choice), which is exempt from consent as a user-requested interface setting, so no consent banner is shown. The quote form opens the visitor's email application with a pre-filled message to ohashi@brightbridgegroup.com, with no copy to any other address. Nothing is stored on the website itself.

The legal texts live in `scripts/legal.py`. Facts only the company can supply are left out until it decides them (listed in a TODO comment in `scripts/legal.py`). `scripts/check_site.py` fails if any placeholder appears. `scripts/check_site.py` checks that every page links to all four legal pages, that each quote form carries the privacy notice, and that no consent checkbox or cc address is used.

Prices, certification marks, and treatment claims are not shown. No payment or account system is connected.

Publishing this repository with GitHub Pages makes the site publicly accessible to anyone with the URL. Keep internal source documents out of this repository.
