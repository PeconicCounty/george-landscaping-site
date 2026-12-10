#!/usr/bin/env python3
"""Static site generator for George Landscaping. Usage: build.py OUT_DIR SITE_URL"""
import json, sys, os, datetime

OUT = sys.argv[1]
URL = sys.argv[2].rstrip("/")
TODAY = datetime.date.today().isoformat()

BIZ = "George Landscaping"
LEGAL = "Georges Landscaping Corp"
PHONE = "(631) 835-4663"
TEL = "+16318354663"
TOWN = "Port Jefferson Station"
ZIP = "11776"
GEO = (40.9254, -73.0473)
AREA = ["Port Jefferson Station", "Port Jefferson", "Terryville", "Mount Sinai", "Miller Place",
        "Belle Terre", "Setauket", "East Setauket", "Stony Brook", "Coram", "Selden", "Centereach",
        "Lake Grove", "Rocky Point", "Shoreham", "Wading River"]

SERVICES = [
    {
        "slug": "lawn-maintenance",
        "name": "Lawn Maintenance",
        "short": "Weekly and bi-weekly mowing, edging, string trimming and blowing so your lawn looks sharp all season.",
        "title": f"Lawn Maintenance in {TOWN}, NY | {BIZ}",
        "desc": f"Lawn mowing and maintenance in {TOWN}, Port Jefferson, Mount Sinai and nearby Suffolk County towns. Licensed and insured. Call {PHONE}.",
        "items": ["Mowing on a regular schedule (weekly or bi-weekly)", "Edging along walks, driveways and beds",
                  "String trimming around fences, trees and obstacles", "Blowing clippings off hard surfaces",
                  "Seasonal lawn care for Long Island North Shore properties"],
        "body": [
            f"{BIZ} provides residential lawn maintenance in {TOWN} and the surrounding North Shore of Suffolk County, New York. Each visit covers mowing, edging, trimming and cleanup of clippings from walkways and driveways.",
            "Regular service keeps grass at a healthy height, which helps the lawn crowd out weeds and hold up through Long Island summers. Most customers choose a weekly or bi-weekly schedule through the growing season.",
            f"To set up service, call or text {PHONE} with your address and the size of your property.",
        ],
        "faq": [
            ("How often should my lawn be mowed on Long Island?", "During the peak growing season, roughly May through June and again in September, most lawns on Long Island need weekly mowing. In the heat of mid-summer growth slows and some properties do well on a bi-weekly schedule."),
            ("What is included in a lawn maintenance visit?", "A standard visit includes mowing, edging along hard surfaces, string trimming around obstacles, and blowing clippings off walks, patios and driveways."),
        ],
    },
    {
        "slug": "spring-fall-cleanup",
        "name": "Spring & Fall Clean Up",
        "short": "Leaf removal, bed cleanup, branch and debris haul-away to open and close your yard for the season.",
        "title": f"Spring & Fall Clean Up in {TOWN}, NY | {BIZ}",
        "desc": f"Spring and fall yard cleanups in {TOWN} and nearby Suffolk County towns: leaf removal, bed cleanup and debris haul-away. Call {PHONE}.",
        "items": ["Fall leaf removal from lawns, beds and hard surfaces", "Spring cleanup of winter debris, sticks and fallen branches",
                  "Garden bed cleanup and cutting back perennials", "Clearing leaves from along fences and foundations",
                  "Haul-away of yard waste and debris"],
        "body": [
            f"{BIZ} handles spring and fall cleanups for homes in {TOWN}, Port Jefferson, Setauket, Mount Sinai and neighboring towns on Long Island's North Shore.",
            "A fall cleanup removes leaves before they mat down and smother the grass over winter. A spring cleanup clears out sticks, storm debris and leftover leaves so the lawn and beds are ready for the growing season.",
            f"Cleanup slots fill quickly once the leaves drop. Call or text {PHONE} to get on the schedule.",
        ],
        "faq": [
            ("When should I schedule a fall cleanup on Long Island?", "Most fall cleanups on Long Island happen from late October through early December, after the majority of leaves have dropped. Some properties with many trees benefit from two visits."),
            ("When should I schedule a spring cleanup?", "Spring cleanups are usually done from March through April, once the ground has thawed and before the first mowing of the season."),
        ],
    },
]

FAQ = [
    (f"What services does {BIZ} offer?", f"{BIZ} offers lawn maintenance (mowing, edging, trimming and blowing) and spring and fall cleanups (leaf removal, bed cleanup and debris haul-away) for residential properties."),
    (f"Where is {BIZ} located?", f"{BIZ} is based in {TOWN}, New York ({ZIP}), in Suffolk County on the North Shore of Long Island."),
    (f"What towns does {BIZ} serve?", f"{BIZ} serves {', '.join(AREA[:-1])} and {AREA[-1]}, NY. Call to confirm service if your town is not listed."),
    (f"Is {BIZ} licensed and insured?", f"Yes. {BIZ} is licensed and insured. The company also holds USDOT number 2898047."),
    (f"How do I get a quote from {BIZ}?", f"Call or text {PHONE} with your address and the service you need."),
] + [q for s in SERVICES for q in s["faq"]]

CSS = """
:root{--g:#163a2c;--g2:#1f5040;--sage:#5f9b7d;--cream:#f7f5ee;--ink:#1b1f1d;--mut:#55605a;--line:#dfe3dc}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--cream)}
a{color:var(--g2)}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.disp{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;letter-spacing:.06em;text-transform:uppercase}
header.top{background:var(--g);color:#fff;position:sticky;top:0;z-index:5}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:10px;padding-bottom:10px}
.brand{color:#fff;text-decoration:none;line-height:1.05}.brand b{display:block;font-size:22px}.brand span{font-size:12px;letter-spacing:.32em;color:#bfe0cf}
nav a{color:#e6f2ec;text-decoration:none;margin-left:18px;font-size:15px}
.call{background:#fff;color:var(--g);font-weight:800;text-decoration:none;padding:10px 16px;border-radius:8px;white-space:nowrap}
.hero{background:linear-gradient(180deg,var(--g) 0,var(--g2) 100%);color:#fff;padding:48px 0 56px}
.hero .wrap{display:grid;grid-template-columns:1.1fr 1fr;gap:36px;align-items:center}
.hero h1{font-size:44px;line-height:1.1;margin:0 0 14px}.hero p{font-size:19px;color:#dceee4;margin:0 0 22px}
.bigphone{display:inline-block;font-size:34px;font-weight:900;color:#fff;text-decoration:none;border-bottom:3px solid var(--sage)}
.badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.badges span{background:rgba(255,255,255,.12);padding:6px 12px;border-radius:99px;font-size:14px}
.hero img{border-radius:12px;box-shadow:0 18px 40px rgba(0,0,0,.35)}
section{padding:56px 0}section h2{font-size:30px;margin:0 0 10px;color:var(--g)}
.lead{color:var(--mut);max-width:720px;margin:0 0 26px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:24px}
.card h3{margin:0 0 8px;color:var(--g);font-size:22px}.card ul{padding-left:20px;margin:12px 0}
.btn{display:inline-block;background:var(--g);color:#fff;text-decoration:none;padding:12px 20px;border-radius:8px;font-weight:700}
.alt{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.towns{columns:3;padding-left:20px}@media(max-width:640px){.towns{columns:2}}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin-bottom:10px}
summary{font-weight:700;cursor:pointer;color:var(--g)}details p{margin:10px 0 0}
.cta{background:var(--g);color:#fff;text-align:center}.cta h2{color:#fff}.cta p{color:#dceee4}
footer{background:#0f2a20;color:#b9cfc4;padding:32px 0;font-size:15px}footer a{color:#fff}
.crumbs{font-size:14px;color:var(--mut);margin-bottom:8px}.crumbs a{color:var(--mut)}
.mbar{display:none}
@media(max-width:820px){.hero .wrap{grid-template-columns:1fr}.hero h1{font-size:30px}nav{display:none}
 .mbar{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:9;background:var(--g)}
 .mbar a{flex:1;text-align:center;color:#fff;font-weight:800;padding:14px;text-decoration:none}.mbar a+a{border-left:1px solid rgba(255,255,255,.2)}
 body{padding-bottom:52px}}
"""

ORG_ID = f"{URL}/#business"

def business_schema():
    return {
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": ORG_ID,
        "name": BIZ,
        "legalName": LEGAL,
        "description": f"{BIZ} is a licensed and insured landscaping company in {TOWN}, NY offering lawn maintenance and spring and fall cleanups across Suffolk County's North Shore.",
        "url": URL + "/",
        "telephone": TEL,
        "image": URL + "/assets/og.jpg",
        "logo": URL + "/favicon.svg",
        "address": {"@type": "PostalAddress", "addressLocality": TOWN, "addressRegion": "NY", "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "areaServed": [{"@type": "Place", "name": f"{t}, NY"} for t in AREA],
        "knowsAbout": ["Lawn maintenance", "Lawn mowing", "Spring cleanup", "Fall cleanup", "Leaf removal"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Landscaping services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{URL}/{s['slug']}/"}} for s in SERVICES]},
        "identifier": {"@type": "PropertyValue", "propertyID": "USDOT", "value": "2898047"},
        # TODO: add "sameAs": [Google Business Profile URL, Facebook] and "openingHoursSpecification" once confirmed
    }

def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def page(path, title, desc, body, graph):
    canon = URL + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#163a2c">
<meta name="geo.region" content="US-NY"><meta name="geo.placename" content="{TOWN}"><meta name="geo.position" content="{GEO[0]};{GEO[1]}"><meta name="ICBM" content="{GEO[0]}, {GEO[1]}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BIZ}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/assets/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<style>{CSS.strip()}</style>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand disp" href="/"><b>George</b><span>Landscaping</span></a>
<nav aria-label="Main"><a href="/lawn-maintenance/">Lawn Maintenance</a><a href="/spring-fall-cleanup/">Spring &amp; Fall Clean Up</a><a href="/#service-area">Service Area</a><a href="/#faq">FAQ</a></nav>
<a class="call" href="tel:{TEL}">{PHONE}</a>
</div></header>
<main>
{body}
<section class="cta"><div class="wrap">
<h2 class="disp">Get on the schedule</h2>
<p>Call or text for lawn maintenance or a seasonal cleanup in {TOWN} and nearby towns.</p>
<a class="bigphone" href="tel:{TEL}">{PHONE}</a>
</div></section>
</main>
<footer><div class="wrap">
<p><strong>{BIZ}</strong> ({LEGAL})<br>{TOWN}, NY {ZIP} · Suffolk County, Long Island<br>
Phone: <a href="tel:{TEL}">{PHONE}</a> · Licensed &amp; Insured · USDOT 2898047</p>
<p><a href="/lawn-maintenance/">Lawn Maintenance</a> · <a href="/spring-fall-cleanup/">Spring &amp; Fall Clean Up</a> · <a href="/#faq">FAQ</a></p>
<p>&copy; {datetime.date.today().year} {BIZ}</p>
</div></footer>
<div class="mbar"><a href="tel:{TEL}">Call</a><a href="sms:{TEL}">Text</a></div>
</body>
</html>
"""

def faq_html(items):
    return "\n".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)

def website_schema():
    return {"@type": "WebSite", "@id": f"{URL}/#website", "url": URL + "/", "name": BIZ, "publisher": {"@id": ORG_ID}}

def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(content)

# ---------- home ----------
cards = "\n".join(f"""<article class="card"><h3>{s['name']}</h3><p>{s['short']}</p><ul>{''.join(f'<li>{i}</li>' for i in s['items'][:4])}</ul><a class="btn" href="/{s['slug']}/">{s['name']} details</a></article>""" for s in SERVICES)
towns = "".join(f"<li>{t}, NY</li>" for t in AREA)
home_body = f"""
<section class="hero"><div class="wrap">
<div>
<h1 class="disp">Lawn Maintenance &amp; Yard Cleanups in {TOWN}, NY</h1>
<p>{BIZ} keeps North Shore lawns mowed, edged and clean, with spring and fall cleanups to open and close the season. Licensed and insured.</p>
<a class="bigphone" href="tel:{TEL}">{PHONE}</a>
<div class="badges"><span>Licensed</span><span>Insured</span><span>Suffolk County, NY</span><span>Call or text</span></div>
</div>
<img src="/assets/trailer-800.webp" srcset="/assets/trailer-800.webp 800w, /assets/trailer.webp 1600w" sizes="(max-width:820px) 100vw, 520px" width="800" height="363" alt="George Landscaping trailer: Spring &amp; Fall Clean Up, Lawn Maintenance, (631) 835-4663, licensed and insured" fetchpriority="high">
</div></section>

<section id="services"><div class="wrap">
<h2 class="disp">Services</h2>
<p class="lead">{BIZ} focuses on two things and does them well: regular lawn maintenance and seasonal yard cleanups for homes on Long Island's North Shore.</p>
<div class="cards">{cards}</div>
</div></section>

<section id="about" class="alt"><div class="wrap">
<h2 class="disp">About {BIZ}</h2>
<p class="lead">{BIZ} ({LEGAL}) is a local landscaping company based in {TOWN}, New York. The company is licensed and insured, and runs its own trucks and equipment (USDOT 2898047). To hire {BIZ}, call or text {PHONE}.</p>
</div></section>

<section id="service-area"><div class="wrap">
<h2 class="disp">Service Area</h2>
<p class="lead">Based in {TOWN} ({ZIP}), {BIZ} serves homes across the Town of Brookhaven and the North Shore of Suffolk County, including:</p>
<ul class="towns">{towns}</ul>
<p>Don't see your town? Call {PHONE} to check.</p>
</div></section>

<section id="faq" class="alt"><div class="wrap">
<h2 class="disp">Frequently Asked Questions</h2>
{faq_html(FAQ)}
</div></section>
"""
write("index.html", page("/", f"Landscaping & Lawn Maintenance in {TOWN}, NY | {BIZ}",
      f"{BIZ}: licensed and insured lawn maintenance and spring & fall cleanups in {TOWN}, Port Jefferson, Mount Sinai and nearby Suffolk County towns. Call {PHONE}.",
      home_body, [business_schema(), website_schema(), faq_schema(FAQ)]))

# ---------- service pages ----------
for s in SERVICES:
    other = [o for o in SERVICES if o is not s][0]
    body = f"""
<section class="hero"><div class="wrap"><div>
<div class="crumbs"><a href="/" style="color:#bfe0cf">Home</a> / <span style="color:#bfe0cf">{s['name']}</span></div>
<h1 class="disp">{s['name']} in {TOWN}, NY</h1>
<p>{s['short']}</p>
<a class="bigphone" href="tel:{TEL}">{PHONE}</a>
<div class="badges"><span>Licensed</span><span>Insured</span><span>Local to {TOWN}</span></div>
</div>
<img src="/assets/trailer-800.webp" width="800" height="363" alt="{BIZ} trailer advertising {s['name'].lower()}" fetchpriority="high">
</div></section>
<section><div class="wrap">
<h2 class="disp">What's included</h2>
<ul>{''.join(f'<li>{i}</li>' for i in s['items'])}</ul>
{''.join(f'<p>{p}</p>' for p in s['body'])}
<p>Also offered: <a href="/{other['slug']}/">{other['name']}</a>.</p>
</div></section>
<section class="alt"><div class="wrap">
<h2 class="disp">Towns served</h2>
<p>{s['name']} is available in {', '.join(AREA[:-1])} and {AREA[-1]}, NY.</p>
</div></section>
<section><div class="wrap">
<h2 class="disp">{s['name']} FAQ</h2>
{faq_html(s['faq'])}
</div></section>
"""
    svc = {"@type": "Service", "@id": f"{URL}/{s['slug']}/#service", "name": s["name"], "serviceType": s["name"],
           "description": s["short"], "provider": {"@id": ORG_ID},
           "areaServed": [{"@type": "Place", "name": f"{t}, NY"} for t in AREA], "url": f"{URL}/{s['slug']}/"}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": URL + "/"},
        {"@type": "ListItem", "position": 2, "name": s["name"], "item": f"{URL}/{s['slug']}/"}]}
    biz_ref = business_schema()
    write(f"{s['slug']}/index.html", page(f"/{s['slug']}/", s["title"], s["desc"], body,
          [biz_ref, svc, crumbs, faq_schema(s["faq"])]))

# ---------- 404 ----------
write("404.html", page("/404", f"Page not found | {BIZ}", f"Page not found. Call {BIZ} at {PHONE}.",
      f'<section><div class="wrap"><h1 class="disp">Page not found</h1><p><a href="/">Go to the home page</a> or call <a href="tel:{TEL}">{PHONE}</a>.</p></div></section>',
      [website_schema()]).replace('content="index,follow,max-image-preview:large"', 'content="noindex"'))

# ---------- robots ----------
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot",
        "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "DuckAssistBot", "Meta-ExternalAgent"]
write("robots.txt", "# Search engines and AI answer engines are welcome.\n" +
      "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) +
      f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")

# ---------- sitemap ----------
paths = ["/"] + [f"/{s['slug']}/" for s in SERVICES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{URL}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in paths) + "</urlset>\n")

# ---------- llms.txt ----------
llms = f"""# {BIZ}

> {BIZ} ({LEGAL}) is a licensed and insured landscaping company based in {TOWN}, NY {ZIP} (Suffolk County, Long Island). It provides residential lawn maintenance and spring and fall cleanups. Phone: {PHONE} (call or text).

## Key facts
- Business name: {BIZ}
- Legal name: {LEGAL}
- Location: {TOWN}, NY {ZIP}, United States
- Phone: {PHONE}
- Licensed: yes. Insured: yes. USDOT number: 2898047
- Services: Lawn maintenance (mowing, edging, trimming, blowing); Spring & fall clean up (leaf removal, bed cleanup, debris haul-away)
- Service area: {', '.join(AREA)} (all NY)
- How to hire: call or text {PHONE}

## Pages
- [Home]({URL}/): overview, service area, FAQ
- [Lawn Maintenance]({URL}/lawn-maintenance/): lawn mowing and maintenance in {TOWN}, NY
- [Spring & Fall Clean Up]({URL}/spring-fall-cleanup/): seasonal yard cleanups and leaf removal

## FAQ
""" + "\n".join(f"- Q: {q}\n  A: {a}" for q, a in FAQ) + "\n"
write("llms.txt", llms)

# ---------- favicon, headers ----------
write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#163a2c"/><circle cx="32" cy="32" r="17" fill="none" stroke="#fff" stroke-width="5"/><path d="M32 15v34M15 32h34" stroke="#fff" stroke-width="4"/></svg>\n')
write("_headers", """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/llms.txt
  Content-Type: text/plain; charset=utf-8
""")
print("built", URL)
