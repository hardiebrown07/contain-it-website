# Contain-It Website

A fast, static marketing site for a family-run container self storage business with two yards, in Glasgow and Paisley.

![Contain-It Website](docs/screenshot.png)

## What it does

The site replaced a WordPress and WooCommerce install. It has eleven pages: the homepage, a sizes and prices page, a page for each of the four container sizes, locations, FAQ, business storage, mobile storage pods and contact. A visitor can compare sizes and prices, see both yards, and send an enquiry or open a WhatsApp chat.

The production site is live for the business. This repository is a demo build of the same code. Phone numbers, addresses, email, reviews and the form key have all been replaced with sample data, and the demo is marked noindex so it never competes with the real site in search.

## How it works

**One Python script generates every page.** `build_pages.py` holds the shared head, header and footer as functions and builds each page from Python f-string templates, then writes plain HTML along with `sitemap.xml` and `robots.txt`. There is no framework and no build step beyond `python3 build_pages.py`. For a small business site that changes a few times a month, this keeps hosting cheap and the output easy to read, and anyone can deploy it by copying files.

**Clean URLs without a router.** Templates link to `storages.html`, which is convenient while writing. A post-processing pass rewrites those links to `/storages` before the files are written. In production, Apache rewrite rules serve `/storages` from `storages.html` and 301 any `.html` request to the clean form. The demo gets the same behaviour from Vercel's `cleanUrls` setting, and `serve.py` does it locally.

**Migrating without losing search rankings.** The old WordPress site had years of indexed URLs. Each one was mapped to its nearest new page with a 301. The new site went live on the same host, so DNS and email were never touched.

**Video that never shows a play button.** The hero runs a looping background video. iOS in Low Power Mode refuses autoplay and shows a native play button over the page. The video is attached fully transparent and only revealed once playback is confirmed. If playback never starts it is removed and the poster image stays. Phones and data-saver connections skip the video entirely: on mobile the still frame looks the same at that size, and skipping it took the mobile page weight from about 6.2 MB to about 1.3 MB.

**Structured data and search.** Each page has its own title, description and canonical URL. The homepage carries `SelfStorage` JSON-LD with both addresses, prices and amenities, and the FAQ page carries `FAQPage` markup. Headings were rewritten after a competitor analysis showed none of them contained the terms customers actually search.

**Smaller touches.**
- The brand loader shows once per browser session, never on every page view.
- Email addresses are put together in JavaScript, so scrapers reading the HTML find nothing usable.
- The enquiry form validates required fields with visible messages and posts to Web3Forms. In this demo it is switched off and says so.
- Animations use only transform and opacity, and all motion respects `prefers-reduced-motion`.

## Stack

- HTML, CSS and vanilla JavaScript, no frameworks
- Python 3 (standard library only) for page generation and the local server
- Production: Apache, deployed from Git
- Demo: Vercel static hosting
- Web3Forms for form delivery in production

## Running it locally

Requires Python 3.9 or later. No packages to install.

```bash
python3 build_pages.py
python3 serve.py
```

Then open http://localhost:8000. `serve.py` takes an optional port, for example `python3 serve.py 8080`.

## Status

Live: https://wecontainit.co.uk

The code in this repository uses sample contact details, reviews and form settings in place of the business's real ones. A demo build of it runs at https://storage-site-demo.vercel.app. The live site's analytics, its SEO work since launch (business directory listings, review collection) and the hosting configuration sit outside this repository.
