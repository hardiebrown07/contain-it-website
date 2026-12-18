#!/usr/bin/env python3
# Generates every page of the site as static HTML from Python templates.
import os
SITE = os.path.dirname(os.path.abspath(__file__))

BRAND_SVG = '''<svg viewBox="0 0 44 54" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M11 24 V15 a11 11 0 0 1 22 0 v9" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>
  <rect x="2" y="22" width="40" height="30" rx="7" fill="#F28B2E"/>
  <path d="M17 30 h11 v16 l-11 -4 z" fill="#FFFFFF"/>
</svg>'''

SITE_URL = "https://storage-site-demo.vercel.app"


import re as _re
def clean_links(h):
    return _re.sub(r'href="([a-z0-9-]+)\.html(["#?])', r'href="/\1\2', h)

def head(title, desc, slug="index.html", og_img="assets/img/og-image.jpg"):
    canon = SITE_URL + "/" + ("" if slug == "index.html" else slug[:-5])
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
<link rel="preload" as="image" imagesrcset="assets/img/hero-poster-v2-900.jpg 900w, assets/img/hero-poster-v2.jpg 1920w" imagesizes="100vw" fetchpriority="high">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/{og_img}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=1">
</head>
<body>
<p class="demo-note">Portfolio demo. Contact details, reviews and the enquiry form use sample data.</p>
<div class="loader" id="loader" aria-hidden="true">
  <img src="assets/img/logo.png" alt="Contain-It logo" width="210" height="66">
  <div class="loader-bar"><span></span></div>
</div>
'''

def header(active, overlay=False):
    links = [("/","Home"),("storages.html","Storages"),("storage-pods.html","PODS"),("locations.html","Locations"),("faq.html","FAQ"),("contact.html","Contact")]
    cur = ' aria-current="page"'
    nav = "\n      ".join(f'<a href="{h}"{cur if h==active else ""}>{t}</a>' for h,t in links)
    cls = "site-head overlay" if overlay else "site-head"
    return f'''<header class="{cls}">
  <div class="wrap head-row">
    <a class="brand" href="/" aria-label="Contain-It home">
      <img src="assets/img/{'logo-dark.png' if overlay else 'logo.png'}" alt="Contain-It — easy drive-up container storage" width="200" height="63">
    </a>
    <nav class="head-nav" id="headNav" aria-label="Main">
      <button class="nav-close" id="navClose" aria-label="Close menu">×</button>
      {nav}
      <a class="btn btn-amber nav-cta" href="storages.html">Rent your unit <span class="arr">→</span></a>
    </nav>
    <div class="head-actions">
      <a class="head-phone" href="tel:+441414960000" aria-label="Call 0141 496 0000" title="0141 496 0000"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></a>
      <a class="btn btn-amber" href="storages.html">Rent your unit <span class="arr">→</span></a>
      <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="headNav" aria-label="Menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
'''

FOOTER = '''<section class="prefoot">
  <div class="pix pix-tl" aria-hidden="true"><i class="p1 w"></i><i class="p2 a"></i><i class="p3 w"></i><i class="p4 w"></i></div>
  <div class="wrap prefoot-inner">
    <h2>Easy, affordable storage.<br>Claim your spot now.</h2>
    <p>From £100 a month with 24/7 drive-up access. Tell us what you're storing and we'll sort the rest.</p>
    <a class="btn-split on-amber" href="storages.html"><span class="bs-pill">Rent your unit</span><span class="bs-dot" aria-hidden="true">→</span></a>
  </div>
</section>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <div class="foot-logo">
        <img src="assets/img/logo-dark.png" alt="Contain-It — easy drive-up container storage" width="220" height="69">
      </div>
    </div>
    <div class="foot-col">
      <p class="foot-h">Glasgow</p>
      <p>10 Sample Street, Polmadie,<br>Glasgow G1 1AA</p>
      <a href="tel:+441414960000">0141 496 0000</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Paisley</p>
      <p>4 Example Road,<br>Paisley PA1 1AA</p>
      <a href="tel:+441414960000">0141 496 0000</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Explore</p>
      <a href="storages.html">Container sizes &amp; prices</a><br>
      <a href="locations.html">Self storage Glasgow</a><br>
      <a href="locations.html">Self storage Paisley</a><br>
      <a href="business-storage.html">Business storage</a><br>
      <a href="storage-pods.html">Storage pods delivered</a><br>
      <a href="faq.html">Storage FAQs</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Get in touch</p>
      <a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a><br>
      <a href="https://www.instagram.com/" target="_blank" rel="noopener">Instagram</a>
    </div>
  </div>
  <div class="foot-legal-band">
    <div class="wrap foot-legal"><p>© <span id="year">2026</span> Contain-It. Prices exclude VAT.</p></div>
  </div>
</footer>
<div class="wa" id="wa">
  <div class="wa-card" id="waCard" role="dialog" aria-label="Chat with Contain-It on WhatsApp" hidden>
    <button class="wa-x" type="button" aria-label="Close chat">&times;</button>
    <div class="wa-head">
      <span class="wa-av"><img src="assets/img/favicon.png" alt="" width="56" height="56" loading="lazy"><i class="wa-dot"></i></span>
      <div class="wa-who"><strong>Contain-It</strong><span>Typically replies in minutes</span></div>
    </div>
    <div class="wa-body">
      <div class="wa-typing" aria-hidden="true"><i></i><i></i><i></i></div>
      <p class="wa-msg">Hi there. Looking for a storage unit in Glasgow or Paisley? Message us and we'll get you sorted.</p>
    </div>
    <a class="wa-go" href="https://wa.me/447700900123?text=Hi%20Contain-It%2C%20I%27m%20interested%20in%20a%20storage%20unit." target="_blank" rel="noopener"><svg class="wa-ic" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75A12.95 12.95 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3Zm0 23.8c-1.95 0-3.86-.52-5.53-1.51l-.4-.24-3.96 1.04 1.06-3.86-.26-.4A10.77 10.77 0 0 1 5.2 16c0-5.97 4.86-10.83 10.84-10.83 5.97 0 10.8 4.86 10.8 10.83 0 5.98-4.85 10.8-10.8 10.8Zm5.93-8.1c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.52-.16-.73.16-.22.33-.84 1.06-1.03 1.28-.19.22-.38.24-.7.08-.33-.16-1.38-.51-2.62-1.62-.97-.86-1.62-1.93-1.81-2.25-.19-.33-.02-.5.14-.66.15-.15.33-.38.49-.57.16-.19.22-.33.33-.54.11-.22.05-.41-.03-.57-.08-.16-.73-1.76-1-2.41-.26-.63-.53-.55-.73-.56h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.71s1.17 3.15 1.33 3.36c.16.22 2.3 3.5 5.56 4.91.78.34 1.38.54 1.86.69.78.25 1.49.21 2.05.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38Z"/></svg><span>Chat on WhatsApp now</span></a>
  </div>
  <button class="wa-btn" id="waBtn" type="button" aria-expanded="false" aria-controls="waCard" aria-label="Chat to us on WhatsApp"><svg class="wa-ic" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75A12.95 12.95 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3Zm0 23.8c-1.95 0-3.86-.52-5.53-1.51l-.4-.24-3.96 1.04 1.06-3.86-.26-.4A10.77 10.77 0 0 1 5.2 16c0-5.97 4.86-10.83 10.84-10.83 5.97 0 10.8 4.86 10.8 10.83 0 5.98-4.85 10.8-10.8 10.8Zm5.93-8.1c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.52-.16-.73.16-.22.33-.84 1.06-1.03 1.28-.19.22-.38.24-.7.08-.33-.16-1.38-.51-2.62-1.62-.97-.86-1.62-1.93-1.81-2.25-.19-.33-.02-.5.14-.66.15-.15.33-.38.49-.57.16-.19.22-.33.33-.54.11-.22.05-.41-.03-.57-.08-.16-.73-1.76-1-2.41-.26-.63-.53-.55-.73-.56h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.71s1.17 3.15 1.33 3.36c.16.22 2.3 3.5 5.56 4.91.78.34 1.38.54 1.86.69.78.25 1.49.21 2.05.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38Z"/></svg><span>Chat to us now</span></button>
</div>
<script src="assets/js/main.js?v=1" defer></script>
</body>
</html>
'''

def pix(pos, colors="a w w w", small=False):
    cls = "pix pix-sm" if small else "pix"
    order = colors.split()
    cells = "".join(f'<i class="p{i+1} {c}"></i>' for i, c in enumerate(order))
    return f'<div class="{cls} {pos}" aria-hidden="true">{cells}</div>'

ICONS = {
  "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg>',
  "car": '<svg viewBox="0 0 24 24"><path d="M4 15l1.5-5.5A2 2 0 0 1 7.4 8h9.2a2 2 0 0 1 1.9 1.5L20 15"/><path d="M3 15h18v4h-2.5M3 19h2.5M7 19h10"/><circle cx="7" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/></svg>',
  "cctv": '<svg viewBox="0 0 24 24"><path d="M3 8l12-4 2 5-12 4z"/><path d="M13 11l1 3h5"/><path d="M6 12v5h4"/></svg>',
  "lock": '<svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
}

REVIEWS = [
  ("Easy to find, easy to get in and out of, and the unit was spotless.", "Jamie Sample"),
  ("Drove the van right up to the door and unloaded in twenty minutes.", "Alex Example"),
  ("Fair price and no long contract, which is exactly what I needed.", "Sam Placeholder"),
  ("Friendly on the phone and sorted everything the same day.", "Robin Testcase"),
  ("Kept our stock here for six months with no problems at all.", "Morgan Demo"),
  ("Clean, dry and secure. Would use again.", "Casey Mockup"),
  ("Simple from start to finish.", "Taylor Fixture"),
]
SIZES = [
  ("5 ft", "37 sq ft", "£100", "unit-5ft-v2.jpg", ["Contents of a small shed", "Boxes and seasonal kit", "Bikes and tools"]),
  ("7 ft", "50 sq ft", "£110", "unit-7ft-v2.jpg", ["Contents of a small bedroom", "Furniture between moves", "Business stock"]),
  ("10 ft", "75 sq ft", "£120", "unit-10ft-v2.jpg", ["Contents of a 1-bedroom house", "White goods and sofas", "Trade equipment"]),
  ("20 ft", "150 sq ft", "£150", "unit-20ft-v2.jpg", ["Contents of a 2/3-bedroom house", "Full house moves", "Archive and bulk stock"]),
]
def size_cards():
    out = []
    for i, (sz, area, price, img, fits) in enumerate(SIZES):
        lis = "".join(f"<li>{f}</li>" for f in fits)
        out.append(f'''<article class="size-card reveal d{i}">
          <img src="assets/img/{img}" alt="{sz} container at Contain-It" width="600" height="450" loading="lazy">
          <div class="size-body">
            <h3>{sz} container <small>{area}</small></h3>
            <p class="size-price">{price} <small>/month + VAT</small></p>
            <ul class="size-fits">{lis}</ul>
            <a class="btn btn-ghost" href="product-{key}.html">View the {sz}</a>
          </div>
        </article>''')
    return "\n".join(out)

GUIDE = [
  ("5ft",  "5 ft container",  "37 sq ft",  "£100/mo + VAT", "unit-5ft-v2.jpg",
   "A lockable steel room the size of a garden shed. Drive right up to the door, load in two minutes, and pay month to month.",
   [("box","Contents of a small shed"),("bike","Boxes, bikes and seasonal kit"),("tool","Garden tools and spare kit")]),
  ("7ft",  "7 ft container",  "50 sq ft",  "£110/mo + VAT", "unit-7ft-v2.jpg",
   "A small bedroom's worth of space. Furniture between moves, business stock, or everything from a studio flat.",
   [("home","Contents of a small bedroom"),("box","Furniture between moves"),("case","Business stock and archives")]),
  ("10ft", "10 ft container", "75 sq ft",  "£120/mo + VAT", "unit-10ft-v2.jpg",
   "Room for a one-bedroom flat's worth, bulky items included. Full-width double doors make sofas and white goods easy.",
   [("home","Contents of a 1-bedroom house"),("box","Sofas and white goods"),("tool","Trade stock and equipment")]),
  ("20ft", "20 ft container", "150 sq ft", "£150/mo + VAT", "unit-20ft-v2.jpg",
   "Our biggest unit: a full house move in one place, with room to walk down the middle and find things later.",
   [("home","Contents of a 2/3-bedroom house"),("box","Full house moves"),("case","Archive and bulk stock")]),
]
LICONS = {
  "pin": '<svg viewBox="0 0 24 24"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>',
  "phone": '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
  "mail": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
  "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}
GICONS = {
  "box":  '<svg viewBox="0 0 24 24"><path d="M3 8l9-4 9 4v9l-9 4-9-4z"/><path d="M3 8l9 4 9-4M12 12v9"/></svg>',
  "home": '<svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7"/><path d="M6 10v9h12v-9"/></svg>',
  "bike": '<svg viewBox="0 0 24 24"><circle cx="6" cy="16" r="3.5"/><circle cx="18" cy="16" r="3.5"/><path d="M6 16l4-8h5l3 8M10 8h4"/></svg>',
  "tool": '<svg viewBox="0 0 24 24"><path d="M14 4a5 5 0 0 0-4.8 6.4L4 15.6V20h4.4l5.2-5.2A5 5 0 0 0 20 10l-3 1-2-2 1-3z"/></svg>',
  "case": '<svg viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/></svg>',
}
def guide_row(key, title, area, price, img, para, fits):
    lis = "".join(f'<li><span class="gi">{GICONS[i]}</span>{t}</li>' for i, t in fits)
    pop = '<span class="pop">Most popular</span>' if key == "20ft" else ""
    return f'''<article class="guide-row reveal">
        <a href="product-{key}.html"><img src="assets/img/{img}" alt="Inside a {title} at Contain-It" width="900" height="900" loading="lazy"></a>
        <div class="guide-body">
          <h3><a class="plain-link" href="product-{key}.html">{title}</a> {pop}</h3>
          <p class="guide-para">{para}</p>
          <hr>
          <p class="guide-fits-h">What fits:</p>
          <ul class="guide-fits">{lis}</ul>
          <div class="guide-tags">
            <span>{area}</span><span>{price}</span><span>Glasgow &amp; Paisley</span>
          </div>
        </div>
      </article>'''

home = head("Container Storage Hire Glasgow &amp; Paisley | Contain-It",
  "Drive-up shipping container self storage in Glasgow (Polmadie) and Paisley. Your own gate code, 24/7 access, from £100 a month.") + '''
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"SelfStorage","name":"Contain-It","description":"Drive-up shipping container self storage in Glasgow and Paisley. 24/7 access, HD CCTV, no fixed contract, from £100 a month.","telephone":"+441414960000","email":"hello@example.com","url":"https://storage-site-demo.vercel.app/","image":"https://storage-site-demo.vercel.app/assets/img/og-image.jpg","priceRange":"££","currenciesAccepted":"GBP","openingHours":"Mo-Su 00:00-23:59","areaServed":[{"@type":"City","name":"Glasgow"},{"@type":"City","name":"Paisley"},{"@type":"AdministrativeArea","name":"Lanarkshire"},{"@type":"AdministrativeArea","name":"Renfrewshire"}],"sameAs":["https://www.instagram.com/"],"address":[{"@type":"PostalAddress","streetAddress":"10 Sample Street, Polmadie","addressLocality":"Glasgow","addressRegion":"Glasgow City","postalCode":"G1 1AA","addressCountry":"GB"},{"@type":"PostalAddress","streetAddress":"4 Example Road","addressLocality":"Paisley","addressRegion":"Renfrewshire","postalCode":"PA1 1AA","addressCountry":"GB"}],"makesOffer":[{"@type":"Offer","name":"5 ft container","price":"100","priceCurrency":"GBP","description":"37 sq ft drive-up container storage"},{"@type":"Offer","name":"7 ft container","price":"110","priceCurrency":"GBP","description":"50 sq ft drive-up container storage"},{"@type":"Offer","name":"10 ft container","price":"120","priceCurrency":"GBP","description":"75 sq ft drive-up container storage"},{"@type":"Offer","name":"20 ft container","price":"150","priceCurrency":"GBP","description":"150 sq ft drive-up container storage"}],"amenityFeature":[{"@type":"LocationFeatureSpecification","name":"24/7 access","value":true},{"@type":"LocationFeatureSpecification","name":"Drive-up access","value":true},{"@type":"LocationFeatureSpecification","name":"HD CCTV","value":true},{"@type":"LocationFeatureSpecification","name":"No fixed contract","value":true}]}
</script>
''' + header("index.html", overlay=True) + '''
<main>
  <section class="hero-v3">
    <div class="bgvid-mount" data-src="assets/video/hero-loop-v4.mp4" aria-hidden="true"><img class="bgvid-poster" src="assets/img/hero-poster-v2.jpg" srcset="assets/img/hero-poster-v2-900.jpg 900w, assets/img/hero-poster-v2.jpg 1920w" sizes="100vw" alt="The container corridor at the Contain-It Glasgow storage yard" width="1920" height="1080" fetchpriority="high"></div>
    <div class="scrim" aria-hidden="true"></div>
''' + pix('pix-tl', 'a w w w') + '''
''' + pix('pix-br', 'a w w w') + '''
    <div class="hero-inner">
      <p class="gpill"><span class="g">G</span> 4.8 sample rating</p>
      <h1>Container Storage Hire Glasgow and Paisley</h1>
      <p class="lede">Drive-up container storage.</p>
      <div class="hero-cta">
        <a class="btn btn-yellow" href="storages.html">Rent your unit <span class="arr">→</span></a>
        <a class="btn btn-white" href="https://maps.google.com/?q=Glasgow" target="_blank" rel="noopener">Find on maps</a>
      </div>
    </div>
  </section>

  <section class="section" id="sizes">
    <div class="wrap">
      <div class="guide-head">
        <div>
          <h2>Storage unit sizes and prices</h2>
          <p class="lede">Four sizes of storage unit, one simple monthly price. Drive-up loading on every container, and you can swap sizes whenever you need.</p>
        </div>
        <div class="guide-head-cta">
          <a class="btn-split" href="storages.html"><span class="bs-pill">Rent your unit</span><span class="bs-dot" aria-hidden="true">→</span></a>
          <a class="btn btn-outline" href="storages.html">Browse more sizes</a>
        </div>
      </div>
''' + guide_row(*GUIDE[2]) + '''
''' + guide_row(*GUIDE[3]) + '''
    </div>
  </section>

  <section class="section section-tint">
    <div class="wrap">
      <div class="sec-head center">
        <h2>Container storage in Glasgow<br>and Paisley, fully equipped</h2>
        <p class="lede">Both locations are fenced, lit, monitored by CCTV and open to storers around the clock.</p>
      </div>
      <div class="facts2">
        <div class="facts2-cards">
          <article class="fact-card reveal"><div class="ic"><img src="assets/img/icon-24hr.png" alt="24/7 access icon" width="591" height="591" loading="lazy"></div><h3>24/7 access</h3><p>Your own gate code and key work any hour, every day of the year. Every entry is logged.</p></article>
          <article class="fact-card reveal d1"><div class="ic"><img src="assets/img/icon-van.png" alt="Drive-up van icon" width="591" height="591" loading="lazy"></div><h3>Drive-up access</h3><p>Drive right up to your unit and load straight in. Vans and trailers are welcome on site.</p></article>
          <article class="fact-card reveal d2"><div class="ic"><img src="assets/img/icon-cctv.png" alt="HD CCTV icon" width="591" height="591" loading="lazy"></div><h3>HD CCTV</h3><p>Cameras record around the clock, with infra-red for the dark, high fencing and dusk-to-dawn lighting.</p></article>
          <article class="fact-card reveal d3"><div class="ic"><img src="assets/img/icon-padlock.png" alt="Secure padlock icon" width="591" height="591" loading="lazy"></div><h3>Free padlock</h3><p>A free heavy-duty padlock on move-in day, and shelving for your container on request.</p></article>
        </div>
        <figure class="facts2-photo reveal d1">
          <img src="assets/img/DSC02336-1800.jpg" alt="Orange container doors along the Contain-It top deck" width="1200" height="1800" loading="lazy">
        </figure>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="sec-head center">
        <h2>Start storing in<br>three easy steps</h2>
        <p class="lede">No booking systems and no waiting rooms. Container hire made simple: agree a size, get your code, drive in.</p>
      </div>
    </div>
    <div class="steps3-shell">
      <div class="wrap">
      <div class="steps3-media">
        ''' + pix('pix-tl', 'a w w w') + '''
        <img src="assets/img/DSC02307-1800.jpg" alt="Rows of white containers with orange number plates at Contain-It" width="1800" height="1200" loading="lazy">
      </div>
      <div class="steps3-band">
        <div class="steps3-col reveal">
          <div class="ic">''' + GICONS["box"] + '''</div>
          <h3>1. Pick your size</h3>
          <p>Tell us what you're storing and we'll match you to a container. We reply within 24 hours.</p>
        </div>
        <div class="steps3-col reveal d1">
          <div class="ic">''' + GICONS["case"] + '''</div>
          <h3>2. Move in</h3>
          <p>A deposit of one month's charge is taken at the start. You get your gate code and a free heavy-duty padlock.</p>
        </div>
        <div class="steps3-col reveal d2">
          <div class="ic">''' + ICONS["lock"] + '''</div>
          <h3>3. Come and go</h3>
          <p>Drive up to your door any hour you like. Up or downsize whenever your needs change.</p>
        </div>
      </div>
      <div class="steps3-cta">
        <a class="btn-split on-amber" href="storages.html"><span class="bs-pill">Rent your unit</span><span class="bs-dot" aria-hidden="true">→</span></a>
      </div>
      ''' + pix('pix-br', 'w a w w') + '''
      </div>
    </div>
    </div>
  </section>

  <section class="section" id="reviews">
    <div class="wrap">
      <div class="rev2-head">
        <h2>What our customers<br>say about our locations</h2>
        <div class="rev2-nav">
          <button class="circ" id="revPrev" aria-label="Previous reviews">←</button>
          <button class="circ circ-solid" id="revNext" aria-label="Next reviews">→</button>
        </div>
      </div>
    </div>
    <div class="rev2-track" id="revTrack">
''' + "\n".join(
f'''        <blockquote class="rev2">
          <p>"{q}"</p>
          <div class="rev2-who"><span class="rev2-av">{n[0]}</span><div><strong>{n}</strong><span>Sample review</span></div></div>
        </blockquote>''' for q, n in REVIEWS) + '''
  </section>

  <section class="band2">
    ''' + pix('pix-tl', 'w a w w') + '''
    <div class="wrap band2-grid">
      <div class="band2-copy">
          <h2>Book in minutes, store for as long as you like</h2>
          <p>Monthly rolling contract, 30 days' notice, and prices up to 50% below conventional self storage.</p>
          <a class="btn-split on-amber" href="storages.html"><span class="bs-pill">Rent your unit</span><span class="bs-dot" aria-hidden="true">→</span></a>
        </div>
      <figure class="band2-photo reveal">
        <img src="assets/img/DSC02332-1800.jpg" alt="Orange container doors along the Contain-It walkway" width="900" height="1200" loading="lazy">
      </figure>
    </div>
    ''' + pix('pix-br', 'w a w w') + '''
  </section>

  <section class="section" id="locations">
    <div class="wrap">
      <div class="sec-head">
        <h2>Our storage yards in Glasgow and Paisley</h2>
        <p class="lede">Storage units at two locations in the west of Scotland, in Glasgow and Paisley.</p>
      </div>
    </div>
    <div class="wrap">
      <article class="lpage-row reveal">
        <figure class="lpage-photo">
          <img src="assets/img/DSC02339-1800.jpg" alt="Container doors at the Contain-It Glasgow location" width="1800" height="1200" loading="lazy">
        </figure>
        <div class="lpage-body">
          <h3>Glasgow · Polmadie</h3>
          <p>Just off Junction 1 of the M74, minutes from the city centre. Ground-level rows and a top deck, open to storers around the clock.</p>
          <div class="loc2-row">''' + LICONS["phone"] + '''<a href="tel:+441414960000">0141 496 0000</a></div>
          <div class="loc2-row">''' + LICONS["pin"] + '''<span>10 Sample Street, Polmadie, Glasgow G1 1AA</span></div>
          <div class="loc2-row">''' + LICONS["arrow"] + '''<a href="https://maps.google.com/?q=Glasgow" target="_blank" rel="noopener">Directions to Glasgow</a></div>
          <p class="mt-14"><a class="plain-link" href="locations.html"><strong>More about self storage in Glasgow →</strong></a></p>
        </div>
      </article>
      <article class="lpage-row rev reveal">
        <figure class="lpage-photo">
          <img src="assets/img/hero-poster-v2.jpg" alt="Containers at the Contain-It Paisley location" width="2560" height="1440" loading="lazy">
        </figure>
        <div class="lpage-body">
          <h3>Paisley · Example Rd</h3>
          <p>Ten minutes from Paisley town centre on Example Road, with the same security and monthly rolling terms as Glasgow.</p>
          <div class="loc2-row">''' + LICONS["phone"] + '''<a href="tel:+441414960000">0141 496 0000</a></div>
          <div class="loc2-row">''' + LICONS["pin"] + '''<span>4 Example Road, Paisley PA1 1AA</span></div>
          <div class="loc2-row">''' + LICONS["arrow"] + '''<a href="https://maps.google.com/?q=Paisley" target="_blank" rel="noopener">Directions to Paisley</a></div>
          <p class="mt-14"><a class="plain-link" href="locations.html"><strong>More about self storage in Paisley →</strong></a></p>
        </div>
      </article>
    </div>
  </section>
</main>
''' + FOOTER

about = head("About us · Contain-It", "How Contain-It works: drive-up access, flexible monthly storage, and staffed, secure yards in Glasgow and Paisley.") + header("about.html") + '''
<main>
  <section class="page-hero">
    ''' + pix('pix-tr', 'a a a a', small=True) + '''
    <div class="wrap">
      <h1>Storage without the faff.</h1>
      <p class="lede">Two yards, one idea: make storing your things as easy as parking your car.</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="about-grid">
        <div class="about-card reveal"><h3>Service</h3><p>Ask for a quote and we get back to you within 24 hours with a package tailored to what you're storing. On site, our staff help you move in and out, and answer anything else.</p></div>
        <div class="about-card reveal"><h3>Drive-up access</h3><p>You get 100% drive-up access to your container, one of few sites in the UK to offer it. Trailers and larger vehicles are welcome on site too.</p></div>
        <div class="about-card reveal"><h3>Moving in</h3><p>Agree a size and we'll sort the paperwork. You get your gate code on move-in day, plus a free heavy-duty padlock.</p></div>
        <div class="about-card reveal"><h3>Flexibility</h3><p>No contract locks you in. It rolls monthly, you give 30 days' notice when you're done, and you can move to a bigger or smaller container at any point.</p></div>
        <div class="about-card reveal"><h3>Security</h3><p>HD CCTV records around the clock with infra-red cameras for the dark. Your personal gate code logs every entry, and both locations have high perimeter fencing, alarms and dusk-to-dawn lighting.</p></div>
        <div class="about-card reveal"><h3>Deliveries</h3><p>We accept and sign for deliveries in office hours, keep them safe or put them straight into your container, and let you know they've arrived.</p></div>
      </div>
      <figure class="about-photo reveal">
        <img src="assets/img/DSC02347-1800.jpg" alt="Your own numbered orange door at Contain-It" width="1800" height="2700" loading="lazy">
      </figure>
      <div class="about-mascots" aria-hidden="true">
        <img src="assets/img/mascot-sign.png" alt="" loading="lazy">
        <img src="assets/img/mascot-box.png" alt="" loading="lazy">
        <img src="assets/img/mascot-clipboard.png" alt="" loading="lazy">
      </div>
    </div>
  </section>
</main>
''' + FOOTER

def faq_item(q, a):
    return f'<details class="reveal"><summary><span class="q-ic" aria-hidden="true">?</span>{q}</summary><p>{a}</p></details>'
faqs = [
  ("How much does a storage unit cost in Glasgow?", "Our storage units start at £100 a month plus VAT for a 5ft container (37 sq ft), rising to £150 a month for a 20ft container (150 sq ft). Container storage works out considerably cheaper than conventional indoor self storage, and the longer you store the better the price."),
  ("What size storage unit do I need?", "As a rough guide: a 5ft container holds the contents of a small shed, a 7ft holds a small bedroom, a 10ft holds a one-bedroom house, and a 20ft holds a two or three-bedroom house. If you are between sizes, go larger so you can walk in and reach things at the back."),
  ("What's the minimum stay?", "A calendar month. After that it rolls monthly, and you give 30 days' notice when you want to leave. You can move to a bigger or smaller container at any point."),
  ("When can I get to my things?", "Any hour, any day of the year. Your gate code opens the entry gate and your key opens your door. You never need to book a visit."),
  ("How do payments work?", "A deposit equivalent to one month's charge is taken at the start, on top of your first month. We'll go through payment options with you when you book. Store longer and the price gets better."),
  ("Do I need insurance for my storage unit?", "You are responsible for insuring the contents of your unit. Many home contents policies extend to goods in storage, so it is worth checking with your insurer before you take out anything separate."),
  ("Can I drive up to my storage unit?", "Yes. You bring your car, van or trailer right up to your container door and load straight in. There are no lifts, corridors or trolleys to deal with."),
  ("How secure are the locations?", "HD CCTV and infra-red cameras record around the clock. Sliding entry gates open with customer-specific codes and every entry is logged. High fencing and dusk-to-dawn lighting cover both locations."),
  ("Do you supply padlocks?", "Yes. You get a free heavy-duty padlock on move-in day. We can also fit shelving in your container on request."),
  ("Can you take deliveries for me?", "Yes. We accept and sign for deliveries in office hours, keep them in our holding area or put them straight into your container, and let you know they've arrived."),
  ("Can businesses use the storage?", "Yes. Plenty of our storers are tradespeople and small businesses keeping stock, tools, equipment and archive files. The same monthly rolling terms apply."),
  ("What can't I store?", "Anything dangerous: fireworks, chemicals, fuel and the like. If you're not sure about something, ask us first."),
  ("Where are you based?", "We have two locations: 10 Sample Street, Polmadie, Glasgow G1 1AA, just off Junction 1 of the M74, and 4 Example Road, Paisley PA1 1AA, ten minutes from the town centre."),
]
faq = head("FAQ · Contain-It", "Answers on access, contracts, payments, security and moving in at Contain-It Glasgow and Paisley.") + header("faq.html") + '''
<main>
  <section class="page-hero center">
    ''' + pix('pix-tr', 'a a a a', small=True) + '''
    <div class="wrap">
      <h1>The things people ask.</h1>
    </div>
  </section>
  <section class="section pt-24">
    <div class="wrap">
      <div class="faq-list">
''' + "\n".join(faq_item(q, a) for q, a in faqs) + '''
      </div>
      <p class="center mt-34"><a class="btn btn-ghost" href="contact.html">Still wondering? Ask us</a></p>
    </div>
  </section>
</main>
''' + FOOTER

photos = [
  ("DSC02351", "Numbered orange doors on white containers"),
  ("DJI_0184", "Aerial view of the Glasgow location"),
  ("DSC02347", "The orange door of unit TD-16"),
  ("DSC02300", "Containers around the ground-level apron"),
  ("DSC02332", "Orange doors along the top-deck walkway"),
  ("DSC02353", "The entry gate beside row C"),
  ("DSC02336", "The top-deck corridor"),
  ("DSC02341", "20ft units on the top deck"),
  ("DSC02307", "Rows B and C at ground level"),
]
gal_items = "\n".join(
  f'<a href="assets/img/{p}-1800.jpg" class="reveal"><img src="assets/img/{p}-1800.jpg" alt="{alt}" width="900" height="600" loading="lazy"></a>'
  for p, alt in photos)
gallery = head("Gallery · Contain-It", "Have a look around the Contain-It locations in Glasgow and Paisley.") + header("gallery.html") + f'''
<main>
  <section class="page-hero center">
    ''' + pix('pix-tr', 'a a a a', small=True) + '''
    <div class="wrap">
      <h1>Have a look around.</h1>
      <p class="lede">The Glasgow location, from the ground and the air.</p>
    </div>
  </section>
  <section class="section pt-24">
    <div class="wrap">
      <div class="gal-grid">
{gal_items}
      </div>
      <div class="gal-video reveal">
        <video autoplay muted loop playsinline preload="metadata" poster="assets/img/DSC02336-1800.jpg">
          <source src="assets/video/containit-45s.mp4" type="video/mp4">
        </video>
      </div>
    </div>
  </section>
</main>
<div class="lightbox" id="lightbox" role="dialog" aria-label="Photo viewer">
  <button aria-label="Close">×</button>
  <img src="" alt="Yard photo, enlarged">
</div>
''' + FOOTER

contact = head("Contact Contain-It | Self Storage Glasgow &amp; Paisley", "Get in touch with Contain-It self storage in Glasgow and Paisley. Call 0141 496 0000, WhatsApp us, or send the enquiry form and we reply within 24 hours.", "contact.html") + header("contact.html") + f'''
<main>
  <section class="contact-hero">
    {pix('pix-tl', 'a w w w')}
    <div class="wrap">
      <h1>Come and see<br>our locations</h1>
      <p>Two locations in the west of Scotland. Get in touch and we'll reply within 24 hours.</p>
    </div>
  </section>

  <section class="locs-acc-sec">
    <div class="locs-acc-grid">
      <figure class="locs-acc-photo">
        <img id="accImg" src="assets/img/DSC02338-1800.jpg" alt="Container doors with steel lock rods at the Glasgow location" width="1800" height="1200" loading="lazy">
        {pix('pix-br', 'w a w w')}
      </figure>
      <div class="locs-acc-list">
        <details class="loc-acc" open data-img="assets/img/DSC02338-1800.jpg" data-alt="Container doors with steel lock rods at the Glasgow location">
          <summary><h2>Glasgow · Polmadie</h2><span class="acc-btn" aria-hidden="true"></span></summary>
          <div class="loc-acc-body">
            <p>Just off Junction 1 of the M74, minutes from the city centre. Ground-level rows and a top deck.</p>
            <div class="loc2-row">{LICONS["mail"]}<a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a></div>
            <div class="loc2-row">{LICONS["phone"]}<a href="tel:+441414960000">0141 496 0000</a></div>
            <div class="loc2-row">{LICONS["pin"]}<span>10 Sample Street, Polmadie, Glasgow G1 1AA</span></div>
            <div class="loc2-row">{LICONS["arrow"]}<a href="https://maps.google.com/?q=Glasgow" target="_blank" rel="noopener">Directions to Glasgow</a></div>
          </div>
        </details>
        <details class="loc-acc" data-img="assets/img/DSC02353-1800.jpg" data-alt="The entry gate at the Paisley location">
          <summary><h2>Paisley</h2><span class="acc-btn" aria-hidden="true"></span></summary>
          <div class="loc-acc-body">
            <p>Ten minutes from Paisley town centre on Example Road, with the same security and monthly rolling terms as Glasgow.</p>
            <div class="loc2-row">{LICONS["mail"]}<a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a></div>
            <div class="loc2-row">{LICONS["phone"]}<a href="tel:+441414960000">0141 496 0000</a></div>
            <div class="loc2-row">{LICONS["pin"]}<span>4 Example Road, Paisley PA1 1AA</span></div>
            <div class="loc2-row">{LICONS["arrow"]}<a href="https://maps.google.com/?q=Paisley" target="_blank" rel="noopener">Directions to Paisley</a></div>
          </div>
        </details>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap contact2-grid">
      <div class="contact2-intro">
        <h2>Contact us</h2>
        <p class="lede">Tell us what you're storing and we'll come back with a price and a move-in date.</p>
        <hr>
        <h3>More details:</h3>
        <div class="loc2-row">{LICONS["phone"]}<a href="tel:+441414960000">0141 496 0000</a></div>
        <div class="loc2-row">{LICONS["phone"]}<a href="https://wa.me/447700900123" target="_blank" rel="noopener">07700 900123 (WhatsApp)</a></div>
        <div class="loc2-row">{LICONS["mail"]}<a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a></div>
        <div class="loc2-row">{LICONS["pin"]}<span>10 Sample Street, Polmadie, Glasgow G1 1AA</span></div>
        <div class="loc2-row">{LICONS["pin"]}<span>4 Example Road, Paisley PA1 1AA</span></div>
        <div class="contact-mascot">
          <img src="assets/img/mascot-clipboard.png" alt="The Contain-It character holding a clipboard" width="220" height="220">
          <p>No fixed contract. A one-month deposit is taken at the start.</p>
        </div>
      </div>
      <form class="quote-form contact2-card" id="quoteForm">
        <div class="ff-row">
          <div class="ff"><label for="qName">Full name <span class="req" aria-hidden="true">*</span></label><input id="qName" name="name" type="text" autocomplete="name" placeholder="Your full name" required></div>
          <div class="ff"><label for="qEmail">Email address <span class="req" aria-hidden="true">*</span></label><input id="qEmail" name="email" type="email" autocomplete="email" placeholder="example@youremail.com" required></div>
        </div>
        <div class="ff-row">
          <div class="ff"><label for="qPhone">Phone number <span class="req" aria-hidden="true">*</span></label><input id="qPhone" name="phone" type="tel" autocomplete="tel" placeholder="07123 456789" required></div>
          <div class="ff"><label for="qWhere">Which location? <span class="req" aria-hidden="true">*</span></label>
            <select id="qWhere" name="location" required><option value="" disabled selected>Choose a location</option><option>Glasgow (Polmadie)</option><option>Paisley (Example Road)</option></select>
          </div>
        </div>
        <div class="ff-row">
          <div class="ff"><label for="qSize">Size</label>
            <select id="qSize" name="size"><option>Not sure yet</option><option>5ft container</option><option>7ft container</option><option>10ft container</option><option>20ft container</option></select>
          </div>
          <div class="ff"><label for="qWhen">Move-in date</label><input id="qWhen" name="movein" type="text" placeholder="e.g. start of October"></div>
        </div>
        <div class="ff"><label for="qMsg">Message <span class="req" aria-hidden="true">*</span></label><textarea id="qMsg" name="message" rows="4" placeholder="Type your message here" required></textarea></div>
        <button class="btn btn-amber btn-block" type="submit">Send message</button>
        <p class="form-status" id="formStatus" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>


</main>
''' + FOOTER


def shop_card(key, title, area, price, img, para, fits):
    lis = "".join(f'<li><span class="gi">{GICONS[i]}</span>{t}</li>' for i, t in fits)
    pop = '<span class="pop">Most popular</span>' if key == "20ft" else ""
    href = f"product-{key}.html"
    return f'''<article class="shop-card reveal">
        <a href="{href}"><img src="assets/img/{img}" alt="Inside a {title} at Contain-It" width="900" height="675" loading="lazy"></a>
        <div class="shop-body">
          <div class="shop-title-row"><h3><a class="plain-link" href="{href}">{title}</a> {pop}</h3><span class="badge">{area.upper()}</span></div>
          <p class="shop-para">{para}</p>
          <p class="guide-fits-h">What fits:</p>
          <ul class="guide-fits">{lis}</ul>
          <div class="shop-cta">
            <p class="shop-price">{price.split("/")[0]} <small>/month + VAT</small></p>
            <a class="btn btn-amber" href="{href}">View the {title}</a>
          </div>
        </div>
      </article>'''

shop_cards = "\n".join(shop_card(*g) for g in GUIDE)
sizespage = head("Container Storage Sizes &amp; Prices | Contain-It", "All four Contain-It container sizes with prices: 5ft, 7ft, 10ft and 20ft, from £100 a month in Glasgow and Paisley.", "storages.html") + header("storages.html") + f'''
<main>
  <section class="shop-hero">
    <div class="pix pix-tl" aria-hidden="true"><i class="p1 w"></i><i class="p2 a"></i><i class="p3 w"></i><i class="p4 w"></i></div>
    <div class="wrap">
      <h1>Smart, secure storage<br>for every need</h1>
      <p>Storage container hire across Glasgow and Paisley, four sizes from £100 a month. Every unit is a secure steel shipping container you rent monthly, 30 days' notice, swap sizes whenever you like.</p>
    </div>
    <div class="pix pix-br" aria-hidden="true"><i class="p1 w"></i><i class="p2 w"></i><i class="p3 a"></i><i class="p4 w"></i></div>
  </section>
  <section class="shop-list">
    <div class="wrap">
      <div class="shop-grid">
{shop_cards}
      </div>
    </div>
  </section>
</main>
''' + FOOTER


TESTS = {
  "5ft":  ("Drove the van right up to the door and unloaded in twenty minutes.", "Alex Example"),
  "7ft":  ("Fair price and no long contract, which is exactly what I needed.", "Sam Placeholder"),
  "10ft": ("Kept our stock here for six months with no problems at all.", "Morgan Demo"),
  "20ft": ("Easy to find, easy to get in and out of, and the unit was spotless.", "Jamie Sample"),
}

def product_page(key, title, area, price, img, para, fits):
    fits_html = "".join(f'<li><span class="gi">{GICONS[i]}</span>{t}</li>' for i, t in fits)
    others = "\n".join(shop_card(*g) for g in GUIDE if g[0] != key)
    tq, tn = TESTS[key]
    return head(f"{title} Storage Unit Glasgow &amp; Paisley | Contain-It", f"The Contain-It {title}: {area} of drive-up container storage from {price.split('/')[0]} a month in Glasgow and Paisley.", f"product-{key}.html", f"assets/img/{img}") + header("storages.html") + f'''
<main>
  <section class="phero">
    <figure class="phero-photo">
      <img src="assets/img/{img}" alt="Inside the {title} at Contain-It" width="900" height="900" fetchpriority="high">
      {pix('pix-tr', 'a w w w')}
    </figure>
    <div class="phero-panel">
      <p class="phero-meta"><span class="pill-tag">Personal &amp; business</span><span class="phero-area">{area.upper()}</span></p>
      <h1>{title}</h1>
      <p class="phero-lede">{para}</p>
      <p class="guide-fits-h">What fits:</p>
      <ul class="guide-fits">{fits_html}</ul>
      <div class="phero-cta">
        <p class="shop-price">{price.split("/")[0]} <small>/month + VAT</small></p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="p-anchors" role="tablist" aria-label="Storage details">
        <button class="anchor-pill on" data-tab="about" role="tab" aria-selected="true">About storage</button>
        <button class="anchor-pill" data-tab="tips" role="tab" aria-selected="false">Storage tips</button>
      </div>
      <div class="p-about">
        <div>
          <div class="p-panel on" id="panel-about">
            <h2>About the storage</h2>
            <p>Your own lockable steel container with your number on the door. Drive your car, van or trailer right up to it, load straight in, and come back any hour of any day with your personal gate code.</p>
            <p>It rolls monthly with no fixed contract. A deposit equivalent to one month's charge is taken at the start. Give 30 days' notice when you're done, or swap to a bigger or smaller unit whenever your needs change.</p>
            <h4 class="p-h4">What's part of the service</h4>
            <ul class="guide-fits">
              <li><span class="gi">{GICONS["home"]}</span>24/7 access with your own gate code</li>
              <li><span class="gi">{GICONS["box"]}</span>Free heavy-duty padlock on move-in day</li>
              <li><span class="gi">{GICONS["tool"]}</span>HD CCTV, fencing and dusk-to-dawn lighting</li>
              <li><span class="gi">{GICONS["case"]}</span>Staff on site to help you move in and out</li>
            </ul>
          </div>
          <div class="p-panel" id="panel-tips">
            <h2>Storage tips</h2>
            <ul class="p-tips">
              <li><strong>Heavy at the bottom.</strong> Load appliances and boxes of books first, light and fragile things on top.</li>
              <li><strong>Leave a walkway.</strong> Keep a narrow path down the middle so you can reach things at the back.</li>
              <li><strong>Ask about shelving.</strong> We can fit shelves in your container so nothing has to sit in a pile.</li>
            </ul>
          </div>
        </div>
        <aside class="reserve-card">
          <h3>Reserve your space today</h3>
          <p class="r-sub">Tell us who you are and we'll reply within 24 hours with a move-in date.</p>
          <form id="quoteForm">
            <p class="r-price">{price.split("/")[0]}<small> /month + VAT</small></p>
            <div class="guide-tags r-tags"><span>{area.upper()}</span><span>Glasgow &amp; Paisley</span></div>
            <div class="ff"><label for="qName">Full name <span class="req" aria-hidden="true">*</span></label><input id="qName" name="name" type="text" autocomplete="name" placeholder="Your full name" required></div>
            <div class="ff"><label for="qEmail">Email <span class="req" aria-hidden="true">*</span></label><input id="qEmail" name="email" type="email" autocomplete="email" placeholder="example@youremail.com" required></div>
            <div class="ff"><label for="qPhone">Phone number <span class="req" aria-hidden="true">*</span></label><input id="qPhone" name="phone" type="tel" autocomplete="tel" placeholder="07123 456789" required></div>
            <div class="ff"><label for="qWhere">Which location? <span class="req" aria-hidden="true">*</span></label>
              <select id="qWhere" name="location" required><option value="" disabled selected>Choose a location</option><option>Glasgow (Polmadie)</option><option>Paisley (Example Road)</option></select>
            </div>
            <input type="hidden" name="size" value="{title}">
            <input type="hidden" name="movein" value="">
            <div class="ff"><label for="qMsg">Message <span class="req" aria-hidden="true">*</span></label><textarea id="qMsg" name="message" rows="3" placeholder="What are you storing, and when from?" required></textarea></div>
            <button class="btn btn-amber btn-block" type="submit">Request information</button>
            <p class="form-status" id="formStatus" role="status" aria-live="polite"></p>
          </form>
          <div class="contact-mascot mt-18">
            <img src="assets/img/mascot-clipboard.png" alt="The Contain-It character holding a clipboard" width="220" height="220">
            <p>No fixed contract. One-month deposit at the start.</p>
          </div>
        </aside>
      </div>
    </div>
  </section>

  <section class="section section-tint">
    <div class="wrap">
      <div class="guide-head">
        <div>
          <h2>More of our storages</h2>
        </div>
        <div class="guide-head-cta">
          <a class="btn btn-outline" href="storages.html">Browse all storage</a>
        </div>
      </div>
      <div class="shop-grid p-others">
{others}
      </div>
    </div>
  </section>
</main>
''' + FOOTER

product5 = product_page(*GUIDE[0])
product7 = product_page(*GUIDE[1])
product10 = product_page(*GUIDE[2])
product20 = product_page(*GUIDE[3])


locpage = head("Storage Locations in Glasgow &amp; Paisley | Contain-It", "Visit Contain-It: 10 Sample Street, Polmadie, Glasgow G1 1AA and 4 Example Road, Paisley PA1 1AA. Fenced, CCTV-monitored container storage with 24/7 access.", "locations.html") + header("locations.html") + f'''
<main>
  <section class="lpage-hero">
    {pix('pix-tl', 'a w w w')}
    {pix('pix-br', 'w a w w')}
    <div class="wrap">
      <h1>Visit our locations</h1>
      <p>Two locations in the west of Scotland, in Glasgow and Paisley, with 24/7 access for storers.</p>
    </div>
  </section>

  <section class="lpage-rows">
    <div class="wrap">
    <article class="lpage-row reveal">
      <figure class="lpage-photo">
        <img src="assets/img/DSC02339-1800.jpg" alt="Container doors at the Contain-It Glasgow location" width="1800" height="1200" loading="lazy">
      </figure>
      <div class="lpage-body">
        <h2>Glasgow · Polmadie</h2>
        <p>Just off Junction 1 of the M74, minutes from the city centre. Ground-level rows and a top deck, open to storers around the clock.</p>
        <div class="loc2-row">{LICONS["mail"]}<a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a></div>
        <div class="loc2-row">{LICONS["phone"]}<a href="tel:+441414960000">0141 496 0000</a></div>
        <div class="loc2-row">{LICONS["pin"]}<span>10 Sample Street, Polmadie, Glasgow G1 1AA</span></div>
        <div class="loc2-row">{LICONS["arrow"]}<a href="https://maps.google.com/?q=Glasgow" target="_blank" rel="noopener">Directions to Glasgow</a></div>
      </div>
    </article>
    <article class="lpage-row rev reveal">
      <figure class="lpage-photo">
        <img src="assets/img/hero-poster-v2.jpg" alt="Containers at the Contain-It Paisley location" width="2560" height="1440" loading="lazy">
      </figure>
      <div class="lpage-body">
        <h2>Paisley · Example Rd</h2>
        <p>Ten minutes from Paisley town centre on Example Road, with the same security and monthly rolling terms as Glasgow.</p>
        <div class="loc2-row">{LICONS["mail"]}<a class="eml" data-u="hello" data-d="example.com" href="#">hello <span class="at">(at)</span> example.com</a></div>
        <div class="loc2-row">{LICONS["phone"]}<a href="tel:+441414960000">0141 496 0000</a></div>
        <div class="loc2-row">{LICONS["pin"]}<span>4 Example Road, Paisley PA1 1AA</span></div>
        <div class="loc2-row">{LICONS["arrow"]}<a href="https://maps.google.com/?q=Paisley" target="_blank" rel="noopener">Directions to Paisley</a></div>
      </div>
    </article>
    </div>
  </section>
</main>
''' + FOOTER

SERVICES = [
 dict(slug="business-storage",
   title="Business Storage Glasgow &amp; Paisley | Contain-It",
   desc="Business storage in Glasgow and Paisley from £100 a month. Secure containers for stock, tools and archives, with drive-up loading and 24/7 access.",
   h1="Business storage in Glasgow and Paisley",
   intro="Secure container storage for stock, tools, equipment and archive files, on monthly rolling terms that flex with your business.",
   body=[
     ("Made for tradespeople and small businesses",
      "Plenty of our storers are joiners, electricians, landscapers, online sellers and shops. A container gives you a lockable steel store two minutes from the van: keep tools and materials out of the house, hold stock close to your customers, or archive paperwork without paying office rates."),
     ("Load in seconds, not trips",
      "Drive right up to your unit and work out of it like a lock-up. Deliveries can be accepted and signed for in office hours and put straight into your container, with a note sent to let you know they've arrived."),
     ("Terms that follow your workload",
      "It rolls monthly with 30 days' notice, and you can move up or down a size whenever stock levels change. Shelving can be fitted on request to keep picking easy."),
   ],
   fits=[("case","Stock, spares and sales material"),("tool","Tools and site equipment"),("box","Archive files and office kit")]),
]

def service_page(S):
    paras = "".join(f'<h2 class="mt-34">{h}</h2><p>{p}</p>' for h, p in S["body"])
    lis = "".join(f'<li><span class="gi">{GICONS[i]}</span>{t}</li>' for i, t in S["fits"])
    return head(S["title"], S["desc"], S["slug"] + ".html") + header("storages.html") + f'''
<main>
  <section class="loc-hero">
    <div class="wrap">
      <h1>{S["h1"]}</h1>
      <p class="lede">{S["intro"]}</p>
      <div class="cta-row">
        <a class="btn-split" href="storages.html"><span class="bs-pill">Rent your unit</span></a>
        <a class="btn btn-ghost" href="contact.html">Get in touch</a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap split">
      <div class="split-copy">
        {paras}
        <p class="guide-fits-h mt-26">Good for:</p>
        <ul class="guide-fits">{lis}</ul>
        <p class="mt-26">Available at both our locations: <a href="locations.html">self storage in Glasgow</a> (Polmadie, off Junction 1 of the M74) and <a href="locations.html">self storage in Paisley</a> (Example Road). See <a href="storages.html">sizes and prices</a>.</p>
      </div>
      <figure class="split-media">
        <img src="assets/img/DSC02339-1800.jpg" alt="Container doors at Contain-It" width="900" height="600" loading="lazy">
      </figure>
    </div>
  </section>
</main>
''' + FOOTER

import json as _json
faq_schema = _json.dumps({"@context":"https://schema.org","@type":"FAQPage",
  "mainEntity":[{"@type":"Question","name":q,
                 "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
  ensure_ascii=False)

faqpage = head("Storage FAQs | Prices, Sizes &amp; Access | Contain-It",
  "Answers on storage unit prices, what size you need, 24/7 access, security, insurance and contracts at Contain-It self storage in Glasgow and Paisley.",
  "faq.html") + f'<script type="application/ld+json">{faq_schema}</script>' + header("faq.html") + f'''
<main>
  <section class="page-hero center">
    {pix('pix-tr', 'a a pch pch', small=True)}
    <div class="wrap">
      <h1>Storage questions, answered</h1>
      <p class="lede">Prices, unit sizes, access, security and contracts at our Glasgow and Paisley locations.</p>
    </div>
  </section>
  <section class="section pt-24">
    <div class="wrap">
      <div class="faq-list">
{chr(10).join(faq_item(q, a) for q, a in faqs)}
      </div>
      <p class="center mt-40">
        <a class="btn btn-amber" href="contact.html">Still wondering? Ask us</a>
      </p>
    </div>
  </section>
</main>
''' + FOOTER


def pods_page():
    pods_faqs = [
      ("How do Contain-It PODS work?",
       "We deliver a storage unit to your property and our technicians assemble it in the location of your choice. Keep your belongings in it as long as you need; when you are done, we disassemble and collect the empty unit."),
      ("How big is the unit?",
       "The unit is 2.1m by 3m (68 sq ft of floor space), 2 metres tall, and weighs roughly 370kg. It sits on adjustable self-levelling feet, set up by our technicians."),
      ("How is it charged?",
       "Hire is charged weekly, with payment collected every four weeks. At booking we take the installation fee and the first four weeks of hire, which is the minimum hire period. There is no maximum."),
      ("Can I assemble it myself and save the installation fee?",
       "No. The unit is transported and assembled only by our trained technicians, so the setup is correct and safe."),
      ("What about security and insurance?",
       "The door carries two deadlocks; engage both whenever the unit is unattended. You are responsible for securing and insuring the unit and its contents. Stored contents are often covered by standard home contents policies, so check with your insurer. Contain-It is not liable for loss or damage to the contents."),
      ("What areas do you deliver to?",
       "Greater Glasgow, Lanarkshire, Paisley, Falkirk and Ayrshire. If your postcode is outside those areas, get in touch and we will see what we can do."),
    ]
    faq = "\n".join(faq_item(q, a) for q, a in pods_faqs)
    title = "Storage Pods Glasgow | Delivered Self Storage | Contain-It"
    desc = "Contain-It PODS: a 68 sq ft storage unit delivered and assembled at your home from £35 a week plus VAT. Covering Glasgow, Lanarkshire, Paisley, Falkirk and Ayrshire."
    return head(title, desc, "storage-pods.html", "assets/img/contain-it-pod-1800.jpg") + header("storage-pods.html") + f'''
<main>
  <section class="phero">
    <figure class="phero-photo">
      <img src="assets/img/contain-it-pod-1800.jpg" alt="A dark grey Contain-It POD storage unit" width="1800" height="1080" fetchpriority="high">
      {pix('pix-tr', 'a w w w')}
    </figure>
    <div class="phero-panel">
      <p class="phero-meta"><span class="pill-tag">Delivered to you</span><span class="phero-area">68 SQ FT</span></p>
      <h1>Contain-It PODS</h1>
      <p class="phero-lede">Storage that comes to you. We deliver this unit to your home or site, assemble it where you want it, and collect it when you are done.</p>
      <p class="guide-fits-h">The unit:</p>
      <ul class="guide-fits">
        <li><span class="gi">{GICONS["home"]}</span>2.1m x 3m floor, 2m tall, dark grey</li>
        <li><span class="gi">{GICONS["tool"]}</span>Delivered and assembled by our technicians</li>
        <li><span class="gi">{GICONS["box"]}</span>Double-deadlocked door</li>
        <li><span class="gi">{GICONS["case"]}</span>Self-levelling feet, sits on any firm ground</li>
      </ul>
      <div class="phero-cta">
        <p class="shop-price">£35 <small>/week + VAT</small></p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="p-about">
        <div>
          <div class="p-panel on">
            <h2>How it works</h2>
            <p><strong>1. Book.</strong> Send the form or call. At booking we take the £100 installation fee and the first four weeks of hire, which is the minimum period.</p>
            <p><strong>2. We deliver and build.</strong> Our technicians bring the POD to your property and assemble it in the spot you choose, anywhere across Greater Glasgow, Lanarkshire, Paisley, Falkirk and Ayrshire.</p>
            <p><strong>3. Use it as long as you like.</strong> After the first four weeks, hire runs weekly and is billed every four weeks. No maximum stay.</p>
            <p><strong>4. We collect.</strong> Done? We disassemble and take the empty unit away for a £100 removal fee.</p>
            <h4 class="p-h4">Want drive-up storage instead?</h4>
            <p>If you would rather bring your things to us, our <a href="storages.html">container storage starts at £100 a month</a> at the <a href="locations.html">Glasgow</a> and <a href="locations.html">Paisley</a> yards, with 24/7 access.</p>
          </div>
        </div>
        <aside class="reserve-card">
          <h3>Book a POD</h3>
          <p class="r-sub">Call us or send a message and we will come back within 24 hours with a delivery date.</p>
          <p class="r-price">£35<small> /week + VAT</small></p>
          <div class="guide-tags r-tags"><span>68 SQ FT</span><span>Delivered &amp; assembled</span></div>
          <a class="btn btn-amber r-btn" href="/contact">Get in touch</a>
          <a class="btn btn-ghost r-btn mt-10" href="tel:+441414960000">0141 496 0000</a>
          <p class="r-note">£100 installation and £100 removal. Minimum hire four weeks.</p>
        </aside>
      </div>
    </div>
  </section>

  <section class="section section-tint">
    <div class="wrap">
      <div class="sec-head center"><h2>Storage pod questions</h2></div>
      <div class="faq-list">{faq}</div>
    </div>
  </section>
</main>
''' + FOOTER

for name, html in [("index.html", home), ("storages.html", sizespage), ("contact.html", contact), ("product-5ft.html", product5), ("product-7ft.html", product7), ("product-10ft.html", product10), ("product-20ft.html", product20), ("locations.html", locpage), ("faq.html", faqpage)] + [(S["slug"] + ".html", service_page(S)) for S in SERVICES] + [("storage-pods.html", pods_page())]:
    with open(os.path.join(SITE, name), "w") as f:
        f.write(clean_links(html))
    print(name, len(html))



PAGES = ["index.html","storages.html","locations.html","contact.html","faq.html","business-storage.html","storage-pods.html",
         "product-5ft.html","product-7ft.html","product-10ft.html","product-20ft.html"]
with open(os.path.join(SITE, "robots.txt"), "w") as f:
    f.write("User-agent: *\nDisallow: /\n\nSitemap: " + SITE_URL + "/sitemap.xml\n")
urls = "".join(
    f'  <url><loc>{SITE_URL}/{"" if p=="index.html" else p[:-5]}</loc><priority>{"1.0" if p=="index.html" else "0.8"}</priority></url>\n'
    for p in PAGES)
with open(os.path.join(SITE, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
print("robots.txt + sitemap.xml written")
