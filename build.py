#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RealZodiacTest static generator: 133 sitemap pages.
Template + structured data (content.py, score.py, city-quiz-data.json)
-> static HTML in this directory. Never hand-edit generated pages;
edit the template/data and re-run. Deploy from this directory so
functions/ is packaged: wrangler pages deploy . --project-name zodiac-test
"""
import html, json, os, shutil
from content import SIGNS, BY_SLUG, ELEMENT_PAIRS, MODE_PAIRS, RULER_MEANING
from score import score_pair, pair_slug, verdict

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://realzodiactest.com"
GA4 = "G-7CVX1D4PLB"
CLARITY = "zk6jgonxhs"
LASTMOD = "2026-12-26"
HELLO = "hello@realzodiactest.com"
CITY = json.load(open(os.path.join(ROOT, "city-quiz-data.json"), encoding="utf-8"))

# Canonical offer — keep byte-identical meaning everywhere (Waffo audit).
OFFER = {
    "free": "Free: unlimited compatibility scores with brief readings, your Big Three and full birth-chart placements, the city quiz with your #1 match, and the Sun-sign daily horoscope. No sign-up needed.",
    "report": "Full Report $6.99 one-time: one complete report with the compatibility deep reading, birth-chart deep reading, and your city Top 5 with six-dimension breakdown. No subscription, no auto-renewal; viewable permanently by report link or account.",
    "monthly": "Pro Monthly $9.99/month: 30 compatibility deep readings/month, 3 birth-chart archives, 3 full city reports/month, personalised daily horoscope, save 10 reports.",
    "yearly": "Pro Yearly $39/year (best value, save 67% vs monthly): 300 compatibility deep readings/month, 10 birth-chart archives, unlimited full city reports (fair use 100/month), personalised daily horoscope plus 1 annual outlook report/year, save 100 reports, priority support.",
    "cancel": f"Subscriptions auto-renew. To cancel, email {HELLO} with the subject \"Cancel Pro\" at least 24 hours before renewal; access continues to the end of the paid period.",
    "refund": "14-day refund: within 14 days, a Full Report that has not been viewed or a subscription whose deep-reading features have not been used can be refunded in full; technical failures that prevent delivery are refunded at any time.",
}
PAGES = []  # (path, priority) for sitemap, in order

def esc(x):
    return html.escape(str(x), quote=True)

def hub():
    compat = "".join(f'<a href="/compatibility/{s["slug"]}/">{s["glyph"]} {s["name"]} compatibility</a>' for s in SIGNS)
    cities = "".join(f'<a href="/{s["slug"]}-city/">Best city for {s["name"]}</a>' for s in SIGNS)
    return f"""<section class="hub wrap" aria-label="Site directory"><div class="cols">
<div><h3>Compatibility</h3><a href="/zodiac-compatibility/">Zodiac compatibility test</a><a href="/zodiac-love-compatibility/">Zodiac love compatibility</a><a href="/chinese-zodiac-compatibility/">Chinese zodiac compatibility</a>{compat}</div>
<div><h3>Calculators</h3><a href="/tools/">All astrology calculators</a><a href="/birth-chart-calculator/">Birth chart calculator</a><a href="/big-three-calculator/">Big Three calculator</a><a href="/rising-sign-calculator/">Rising sign calculator</a><a href="/moon-sign-calculator/">Moon sign calculator</a><a href="/zodiac-sign-calculator/">Zodiac sign calculator</a><a href="/real-zodiac-test/">Real zodiac test</a><a href="/daily-horoscope/">Daily horoscope</a></div>
<div><h3>City Match</h3><a href="/zodiac-city-match/">Cosmic City Match quiz</a>{cities}</div>
<div><h3>Signs</h3>{''.join(f'<a href="/compatibility/{s["slug"]}-{s["slug"]}/">{s["glyph"]} {s["name"]} ({s["dates"]})</a>' for s in SIGNS)}</div>
<div><h3>Company</h3><a href="/pricing/">Pricing</a><a href="/about/">About &amp; method</a><a href="/contact/">Contact</a><a href="/terms/">Terms of Service</a><a href="/privacy/">Privacy Policy</a><a href="/refund-policy/">Refund Policy</a><a href="mailto:{HELLO}">{HELLO}</a></div>
</div></section>"""

def page(path, title, desc, body, priority=0.8, noindex=False, schema=None, scripts=("app",), canonical=None):
    url = canonical or (BASE + path)
    robots = "noindex, follow" if noindex else "index, follow"
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>"
    script_tags = "".join(f'<script src="/assets/{s}.js" defer></script>' for s in scripts)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="manifest" href="/manifest.json">
<link rel="icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="RealZodiacTest">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=20261225b">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4}');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","{CLARITY}");</script>
{ld}
</head>
<body>
<canvas id="stars" aria-hidden="true"></canvas>
<header class="site"><div class="nav">
<a class="logo" href="/">✦ Real<span>ZodiacTest</span></a>
<nav class="main" aria-label="Main">
<a href="/zodiac-compatibility/">Compatibility</a>
<a href="/birth-chart-calculator/">Birth Chart</a>
<a href="/zodiac-city-match/">City Match</a>
</nav>
<div class="nav-right"><a class="pricing" href="/pricing/">Pricing</a><span id="accountSlot"></span></div>
</div></header>
<main class="wrap">
{body}
</main>
{hub()}
<footer class="site"><div class="wrap">
<p>© 2026 RealZodiacTest · <a href="mailto:{HELLO}">{HELLO}</a> · <a href="/terms/">Terms</a> · <a href="/privacy/">Privacy</a> · <a href="/refund-policy/">Refunds</a></p>
<p>RealZodiacTest is for entertainment. Compatibility scores use a traditional element model; birth charts use a real astronomical ephemeris (Astronomy Engine, MIT) with whole-sign houses. Nothing here is medical, financial, or relationship advice, and no prediction is guaranteed.</p>
</div></footer>
{script_tags}
</body>
</html>
"""
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    else:
        out = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    if not noindex:
        PAGES.append((path, priority))
    return doc

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    return f'<section class="faq"><h2>Frequently asked questions</h2>{items}</section>'

def compat_widget(a="leo", b="aries"):
    return f"""<div class="tool" data-compat data-a="{a}" data-b="{b}">
<div class="grid2">
<div><label for="sign-a-{a}-{b}">Your sign</label><select id="sign-a-{a}-{b}" data-sign-a></select></div>
<div><label for="sign-b-{a}-{b}">Their sign</label><select id="sign-b-{a}-{b}" data-sign-b></select></div>
</div>
<p><button class="btn" data-compat-go>Calculate compatibility — free</button></p>
<div class="result" data-compat-out aria-live="polite"></div>
</div>"""

def chart_form(kind, need_time=True, need_place=True, cta="Calculate — free"):
    time_field = f'<div><label>Birth time{" (exact, if you know it)" if kind in ("bigthree","birth") else ""}</label><input type="time" data-birth-time></div>' if need_time else ""
    place_field = """<div><label>Birthplace (start typing, then pick your city)</label>
<input type="text" data-city-input placeholder="e.g. New York, London, Sydney" autocomplete="off">
<p class="small"><a href="#" data-manual-toggle>City not listed? Enter coordinates manually</a></p>
<div data-manual hidden>
<div class="grid2"><div><label>Latitude (-90 to 90)</label><input type="number" step="0.001" data-lat placeholder="40.713"></div>
<div><label>Longitude (-180 to 180)</label><input type="number" step="0.001" data-lon placeholder="-74.006"></div></div>
<label>Time zone (IANA name)</label><input type="text" data-tz placeholder="America/New_York">
</div></div>""" if need_place else ""
    return f"""<div class="tool">
<form data-chart-form="{kind}">
<div class="grid2">
<div><label>Birth date</label><input type="date" data-birth-date required></div>
{time_field}
</div>
{place_field}
<p><button class="btn" type="submit">{cta}</button></p>
<p class="small">Calculated in your browser from a real ephemeris — your birth data is not uploaded.</p>
</form>
<div class="result" data-chart-out aria-live="polite"></div>
</div>"""

def pricing_cards():
    return f"""<div class="cards cards4">
<div class="price-card"><h3>Free</h3><div class="price">$0</div>
<ul><li>Unlimited compatibility scores + brief readings</li><li>Big Three + full birth-chart placements</li><li>City quiz — your #1 match revealed</li><li>Sun-sign daily horoscope</li><li>No sign-up needed</li></ul>
<button class="btn ghost" data-plan="free">Start free</button></div>
<div class="price-card"><h3>Full Report</h3><div class="price">$6.99<small> one-time</small></div>
<ul><li>Compatibility deep reading for your pair</li><li>Birth-chart deep reading</li><li>City Top 5 with six-dimension breakdown</li><li>Permanent report link, no subscription</li><li>Claim into your account after signing in</li></ul>
<button class="btn" data-plan="report">Get the Full Report — $6.99</button></div>
<div class="price-card"><h3>Pro Monthly</h3><div class="price">$9.99<small>/month</small></div>
<ul><li>30 compatibility deep readings/month</li><li>3 birth-chart archives</li><li>3 full city reports/month (Top 5 + breakdown)</li><li>Personalised daily horoscope</li><li>Save 10 reports</li></ul>
<button class="btn" data-plan="monthly">Go Pro Monthly — $9.99</button></div>
<div class="price-card best"><span class="badge">Best value · save 67%</span><h3>Pro Yearly</h3><div class="price">$39<small>/year</small></div>
<ul><li>300 compatibility deep readings/month</li><li>10 birth-chart archives</li><li>Unlimited full city reports (fair use 100/month)</li><li>Personalised daily horoscope + 1 annual outlook report/year</li><li>Save 100 reports · priority support</li></ul>
<button class="btn" data-plan="yearly">Go Pro Yearly — $39</button></div>
</div>
<div data-checkout-msg></div>
<p class="small">{OFFER['cancel']} {OFFER['refund']} Accounts and paid features are 18+. Entertainment only.</p>"""

def method_note():
    return """<div class="notice"><strong>How this works:</strong> compatibility scores come from a transparent element model (element 40% · mode 20% · rulers 20% · polarity 10% · sign angle 10%) — the same pair always gets the same score. Birth charts are computed from a real astronomical ephemeris (Astronomy Engine, MIT) in your browser, with whole-sign houses. Entertainment only; no prediction is guaranteed.</div>"""

# ---------------------------------------------------------------- home/tools
def build_home():
    faqs = [
        ("How does the zodiac compatibility test work?",
         "Pick two signs and we score the pair with a transparent model: element harmony 40%, mode dynamic 20%, ruling planets 20%, yin/yang polarity 10%, and the angle between the signs 10%. You get the total plus love, communication, trust, and long-term sub-scores, free and unlimited. The same pair always gets the same score — nothing is randomised."),
        ("What is my real zodiac sign?",
         "Your Sun sign is decided by the Sun's true position on your birth date and time, not by a fixed date table. If you were born on a cusp day, the table can be wrong by a day. Our <a href=\"/real-zodiac-test/\">real zodiac test</a> computes the Sun's actual longitude, and the <a href=\"/zodiac-sign-calculator/\">zodiac sign calculator</a> shows the exact ingress moment for cusp births."),
        ("What are the Big Three in astrology?",
         "Your Sun sign (identity), Moon sign (emotional needs), and Rising sign or Ascendant (how you come across). Together they describe far more than the Sun sign alone. The <a href=\"/big-three-calculator/\">Big Three calculator</a> needs your birth date, time, and place — the Rising sign changes about every two hours."),
        ("Which city matches my zodiac sign?",
         "Take the <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a>: your sign plus 18 lifestyle questions, matched against 30 US cities across pace, outdoors, career, culture, budget, and values. Your #1 city and match score are free; the full Top 5 is in the Full Report ($6.99 one-time) or Pro."),
        ("Is RealZodiacTest free?",
         OFFER["free"] + " " + OFFER["report"] + " " + OFFER["monthly"] + " " + OFFER["yearly"]),
    ]
    top_pairs = [("leo", "aries"), ("taurus", "pisces"), ("gemini", "libra"), ("cancer", "scorpio"),
                 ("sagittarius", "leo"), ("virgo", "capricorn"), ("aries", "sagittarius"), ("libra", "aquarius")]
    pair_links = "".join(
        f'<li><a href="/compatibility/{pair_slug(a,b)}/">{BY_SLUG[a]["glyph"]} {BY_SLUG[a]["name"]} and {BY_SLUG[b]["glyph"]} {BY_SLUG[b]["name"]} compatibility</a> — {score_pair(a,b)["total"]}/100</li>'
        for a, b in top_pairs)
    sign_cards = "".join(
        f'<div class="card" style="margin:0;text-align:center"><div style="font-size:40px;color:var(--gold2)">{s["glyph"]}</div>'
        f'<div class="serif" style="font-size:24px">{s["name"]}</div><div class="small">{s["dates"]}<br>{s["element"]} · {s["mode"]}</div>'
        f'<p class="small"><a href="/compatibility/{s["slug"]}/">Compatibility</a> · <a href="/{s["slug"]}-city/">Best city</a></p></div>'
        for s in SIGNS)
    body = f"""<h1>Zodiac Compatibility Test — Are You Two Written in the Stars?</h1>
<p class="sub">Pick your sign and theirs. Get an instant compatibility score with love, communication, trust, and long-term breakdowns — free, unlimited, and computed the same way every time.</p>
{compat_widget()}
<h2>More than a Sun sign: your Big Three</h2>
<p>Compatibility between Sun signs is the headline, but your Moon sign decides what you need emotionally and your Rising sign decides how you meet the world. Calculate all three from your real birth moment — true ephemeris, in your browser, nothing uploaded.</p>
<p><a class="btn" href="/big-three-calculator/">Calculate my Big Three — free</a> <a class="btn ghost" href="/birth-chart-calculator/">Full birth chart</a></p>
<h2>Which city was made for your sign?</h2>
<p>Our Cosmic City Match blends your sign's traits with 18 lifestyle questions and ranks 30 American cities for you. Your #1 match is free.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the city quiz — free</a></p>
<h2>Popular compatibility pairings</h2>
<ul>{pair_links}</ul>
<p>Or browse the full <a href="/zodiac-compatibility/">78-pair compatibility matrix</a> — every combination of the twelve signs, scored and explained.</p>
<h2>The twelve signs</h2>
<div class="grid3">{sign_cards}</div>
<h2>Love compatibility, sign by sign</h2>
<p>Asking who your sign actually matches with? Start with <a href="/zodiac-love-compatibility/">zodiac love compatibility</a> for the highest-scoring love pairings, or go sign by sign: {''.join(f'<a href="/what-zodiac-sign-is-{x["slug"]}-compatible-with/">What is {x["name"]} compatible with?</a> · ' for x in SIGNS)}</p>
<p>Prefer the Eastern system? Our <a href="/chinese-zodiac-compatibility/">Chinese zodiac compatibility</a> chart scores all 12 animal signs by trine, secret-friend, clash, and harm relationships.</p>
<h2>Pricing</h2>
{pricing_cards()}
{method_note()}
{faq_html(faqs)}"""
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "RealZodiacTest", "url": BASE + "/"},
        {"@type": "WebApplication", "name": "Zodiac Compatibility Test", "url": BASE + "/",
         "applicationCategory": "EntertainmentApplication", "operatingSystem": "Web",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        faq_schema(faqs)]}
    page("/", "Zodiac Compatibility Test & Birth Chart Calculator | RealZodiacTest",
         "Free zodiac compatibility test with love, communication, trust and long-term scores for all 78 sign pairs, plus a real birth chart calculator, Big Three, and zodiac city match.",
         body, 1.0, schema=schema)

def build_tools():
    tools = [
        ("/zodiac-compatibility/", "Zodiac Compatibility Test", "Score any of the 78 sign pairs — love, communication, trust, long-term."),
        ("/birth-chart-calculator/", "Birth Chart Calculator", "Your full natal chart: planet placements, whole-sign houses, aspects, chart wheel."),
        ("/big-three-calculator/", "Big Three Calculator", "Sun, Moon, and Rising signs from your exact birth moment."),
        ("/rising-sign-calculator/", "Rising Sign Calculator", "Your Ascendant and Midheaven — needs birth time and place."),
        ("/moon-sign-calculator/", "Moon Sign Calculator", "Your Moon sign and degree — the Moon changes sign every 2.5 days."),
        ("/zodiac-sign-calculator/", "Zodiac Sign Calculator", "Your true Sun sign from the Sun's real longitude, cusp days included."),
        ("/real-zodiac-test/", "Real Zodiac Test", "Tropical vs sidereal, Ophiuchus, and what your 'real' sign actually is."),
        ("/daily-horoscope/", "Daily Horoscope", "Today's Sun and Moon read against your sign — personalised edition for Pro."),
        ("/zodiac-city-match/", "Cosmic City Match", "18 questions + your sign = your best-matching American city."),
        ("/zodiac-love-compatibility/", "Zodiac Love Compatibility", "The highest-scoring love pairings, ranked — plus who each sign matches with."),
        ("/chinese-zodiac-compatibility/", "Chinese Zodiac Compatibility", "12 animal signs scored by trine, secret friend, clash, and harm — with calculator."),
    ]
    cards = "".join(f'<div class="card" style="margin:0"><h3><a href="{u}">{t}</a></h3><p>{d}</p></div>' for u, t, d in tools)
    body = f"""<h1>Astrology Calculators &amp; Tools</h1>
<p class="sub">Every tool is free to calculate. Birth charts use a real ephemeris in your browser; compatibility uses a transparent element model.</p>
<div class="grid3">{cards}</div>
{method_note()}"""
    page("/tools/", "Astrology Calculators — Compatibility, Birth Chart, Big Three | RealZodiacTest",
         "Free astrology calculators: zodiac compatibility, birth chart, Big Three, rising sign, moon sign, zodiac sign, daily horoscope, and city match.",
         body, 0.9)

def build_compat_hub():
    head = "".join(f"<th>{s['glyph']}<br>{s['name'][:3]}</th>" for s in SIGNS)
    rows = ""
    for a in SIGNS:
        cells = ""
        for b in SIGNS:
            sc = score_pair(a["slug"], b["slug"])["total"]
            cells += f'<td><a href="/compatibility/{pair_slug(a["slug"], b["slug"])}/" title="{a["name"]} and {b["name"]} compatibility">{sc}</a></td>'
        rows += f'<tr><th><a href="/compatibility/{a["slug"]}/">{a["glyph"]} {a["name"]}</a></th>{cells}</tr>'
    faqs = [
        ("Which zodiac signs are most compatible?",
         "In our element model the highest scores go to same-element and Fire–Air / Earth–Water pairs that also sit in a trine or sextile: Aries–Sagittarius (86), Cancer–Pisces (85), and Leo–Sagittarius (85) top the matrix. The full 78-pair table above links to a detailed guide for every combination."),
        ("How is the compatibility score calculated?",
         "Element harmony 40%, mode dynamic (Cardinal/Fixed/Mutable) 20%, ruling planets 20%, yin/yang polarity 10%, and the angular relationship between the signs 10%. Sub-scores for love, communication, trust, and long-term re-weight the same ingredients. It is deterministic: the same pair always scores the same."),
        ("Can a low-score pair still work?",
         "Yes. The score describes starting friction, not destiny. Low-scoring pairs often report the most growth, because the differences are impossible to ignore and have to be negotiated explicitly. Each pair guide lists the specific friction points and how couples handle them."),
        ("Is the compatibility test free?",
         OFFER["free"] + " Deep readings for a pair are included in Pro and in the one-time Full Report ($6.99)."),
    ]
    body = f"""<h1>Zodiac Compatibility Test — All 78 Sign Pairs Scored</h1>
<p class="sub">Choose two signs for an instant score with love, communication, trust, and long-term breakdowns — then read the full guide for your pair.</p>
{compat_widget()}
<h2>The compatibility matrix</h2>
<p>Every cell is a real page: scores, element and mode dynamics, ruling planets, strengths, friction points, and advice for that exact pair.</p>
<div style="overflow-x:auto"><table class="matrix"><tr><th></th>{head}</tr>{rows}</table></div>
<h2>How the scoring works</h2>
<p>Traditional astrology groups the signs by <strong>element</strong> (Fire, Earth, Air, Water) and <strong>mode</strong> (Cardinal, Fixed, Mutable). Same-element pairs understand each other's basic language; Fire feeds on Air and Earth is nourished by Water; Fire–Water and Fire–Earth pairs feel the most elemental friction. On top of that we weigh the two signs' <strong>ruling planets</strong> (Venus–Mars and Sun–Moon pairings, for example, have an old reputation for attraction), <strong>polarity</strong> balance, and the <strong>angle</strong> between the signs — trines (120°) flow, squares (90°) grind, oppositions (180°) attract and argue in equal measure.</p>
<p>The result is a score from the low 50s to the mid 80s. No pair is hopeless and none is effortless; the number tells you where the work will be. For a personal reading, your Moon and Rising signs matter as much as the Sun — calculate your <a href="/big-three-calculator/">Big Three</a> and compare those too.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/zodiac-compatibility/", "Zodiac Compatibility Test — All 78 Pairs Scored | RealZodiacTest",
         "Free zodiac compatibility test: instant scores for all 78 sign pairs with love, communication, trust and long-term breakdowns, plus a detailed guide for every pair.",
         body, 0.95, schema=faq_schema(faqs))

def build_chart_pages():
    # Birth chart
    faqs = [
        ("What do I need for a birth chart?",
         "Your birth date, birth time, and birthplace. The date fixes the Sun and slower planets; the time and place fix the Moon's exact degree, the Ascendant (Rising sign), and the houses. Without a birth time we still calculate all planet placements and say plainly that the Rising sign cannot be known — we never guess it."),
        ("How accurate is this birth chart calculator?",
         "Positions come from Astronomy Engine (MIT), an ephemeris based on VSOP87 and NOVAS models with accuracy around an arcminute — far finer than the 30° width of a sign. Birth times are converted with your birthplace's real time-zone rules, including historical daylight saving. We use whole-sign houses and the tropical zodiac, and say so on the chart."),
        ("Is my birth data uploaded?",
         "No. The calculation runs in your browser and your birth data stays on your device. It is only stored if you sign in and explicitly save a chart archive (a Pro feature), or buy a Full Report that includes your chart reading."),
        ("What is the difference between a birth chart and a natal chart?",
         "None — they are the same thing. 'Natal chart' is the traditional term; 'birth chart' is the plain-English one. This calculator covers both searches with one tool."),
    ]
    body = f"""<h1>Birth Chart Calculator — Your Natal Chart, Calculated for Real</h1>
<p class="sub">Enter your birth date, time, and place. We compute the true positions of the Sun, Moon, and planets from an astronomical ephemeris — in your browser, nothing uploaded.</p>
{chart_form("birth", cta="Calculate my birth chart — free")}
<h2>What you get, free</h2>
<p>Your Big Three (Sun, Moon, Rising) with degrees and plain-English readings; every planet's sign, degree, element, and whole-sign house; the chart wheel; and your major aspects (conjunction, sextile, square, trine, opposition) with orbs. Calculation is never paywalled — that is the industry standard and ours.</p>
<p>The <strong>deep reading</strong> — planet-by-planet interpretation, Big Three combination, and what to do with it — is included in Pro (Monthly $9.99/month with 3 chart archives, Yearly $39/year with 10) and in the one-time Full Report ($6.99), which also includes your compatibility deep reading and city Top 5.</p>
<h2>Why birth time and place matter</h2>
<p>The Ascendant moves through a whole sign roughly every two hours, and the Moon changes sign every two and a half days. A chart cast for noon in the wrong time zone can put both in the wrong sign — which is why this calculator asks for your birthplace, converts with real historical time-zone rules (daylight saving included), and refuses to invent a Rising sign when the time is unknown.</p>
<h2>Method, honestly stated</h2>
<p>Tropical zodiac, whole-sign houses, geocentric ecliptic longitudes from Astronomy Engine (MIT licence; VSOP87/NOVAS, about ±1 arcminute). Birthplace data covers 3,000+ cities (GeoNames, CC BY) with a manual-coordinates fallback. Astrology itself is a symbolic tradition, not a science — we calculate the astronomy precisely and label the interpretation as entertainment.</p>
{faq_html(faqs)}"""
    page("/birth-chart-calculator/", "Birth Chart Calculator — Free Natal Chart with Big Three | RealZodiacTest",
         "Free birth chart (natal chart) calculator: real ephemeris planet placements, Big Three, chart wheel, whole-sign houses and aspects. Calculated in your browser.",
         body, 0.95, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Big Three
    faqs = [
        ("What are the Big Three signs?",
         "Sun sign: your core identity and vitality. Moon sign: your emotional needs and instincts. Rising sign (Ascendant): how you come across and approach new situations. Most astrologers read these three first because they colour everything else in the chart."),
        ("Why is my Rising sign different from my Sun sign?",
         "The Rising sign is whatever sign was climbing over the eastern horizon at your birth minute, which depends on time and place, not just date. Only people born near sunrise tend to have the same Sun and Rising sign."),
        ("I don't know my birth time. Can I still get my Big Three?",
         "You can get your Sun sign exactly and your Moon sign usually (the Moon changes sign every ~2.5 days, so most birthdays are unambiguous). The Rising sign genuinely cannot be known without a time — anyone who offers it anyway is guessing. Check your birth certificate or ask family; hospital records often have it."),
    ]
    body = f"""<h1>Big Three Calculator — Sun, Moon &amp; Rising Signs</h1>
<p class="sub">Your Sun sign is the headline. Your Moon and Rising signs are the story. Calculate all three from your exact birth moment.</p>
{chart_form("bigthree", cta="Calculate my Big Three — free")}
<h2>Reading your Big Three together</h2>
<p>A Leo Sun with a Capricorn Moon and Virgo Rising is not 'a Leo' in any simple sense: the identity wants the stage, the emotional system wants a plan, and the presentation is precise and understated. The combination — especially whether the three signs share elements or argue across them — is where a chart starts to feel personal. The free result gives you each sign with its degree and a plain-English reading; the deep combination reading is in Pro and the Full Report ($6.99 one-time).</p>
<p>Want the whole picture? The <a href="/birth-chart-calculator/">birth chart calculator</a> adds Mercury through Pluto, houses, and aspects. Curious about one piece at a time? Try the <a href="/rising-sign-calculator/">rising sign calculator</a> or <a href="/moon-sign-calculator/">moon sign calculator</a>.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/big-three-calculator/", "Big Three Calculator — Sun, Moon & Rising Signs | RealZodiacTest",
         "Free Big Three calculator: your Sun, Moon, and Rising signs with exact degrees from a real ephemeris. Birth time and place aware, calculated in your browser.",
         body, 0.9, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Rising
    faqs = [
        ("How is the Rising sign calculated?",
         "From your birth moment and place we compute local sidereal time, then the ecliptic degree rising on the eastern horizon (the Ascendant), using the standard spherical-astronomy formula with the true obliquity of the ecliptic. Your Midheaven comes from the same calculation."),
        ("Does the Rising sign change during the day?",
         "Yes — roughly every two hours, faster for some signs at high latitudes. That is why an approximate birth time ('sometime in the morning') can give the wrong Ascendant, and why we ask for the exact time and place."),
        ("What does my Rising sign say about me?",
         "It is the lens: first impressions, physical presence, and how you start things. It also sets your chart ruler and the whole-sign houses, so astrologers treat it as the chart's front door."),
    ]
    body = f"""<h1>Rising Sign Calculator — Find Your Ascendant</h1>
<p class="sub">What is my rising sign? It depends on the exact minute and place you were born — enter both and we will compute it astronomically.</p>
{chart_form("rising", cta="Calculate my Rising sign — free")}
<h2>Why people ask about the Rising sign</h2>
<p>Friends often guess your Rising sign before your Sun sign, because it governs presentation: style, posture, first moves. A Scorpio Rising with a Gemini Sun reads as intense and private until the conversation starts. Knowing the Ascendant also unlocks your chart ruler and houses in the <a href="/birth-chart-calculator/">full birth chart</a>, and completes the <a href="/big-three-calculator/">Big Three</a>.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/rising-sign-calculator/", "Rising Sign Calculator — Your Ascendant, Computed Exactly | RealZodiacTest",
         "Free rising sign calculator: your Ascendant and Midheaven from birth time and place, using real sidereal-time astronomy. No guessing without a birth time.",
         body, 0.85, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Moon
    faqs = [
        ("How often does the Moon change sign?",
         "About every 2.5 days — the Moon moves roughly 13° a day. That is why two people born on the same date can have different Moon signs, and why birth time matters near a sign change."),
        ("What does my Moon sign mean?",
         "Your emotional operating system: what you need to feel safe, how you self-soothe, and what kind of home and partner actually nourish you. Many people recognise themselves in their Moon sign more than their Sun sign."),
        ("Can I find my Moon sign without a birth time?",
         "Usually, yes — unless you were born within a few hours of the Moon changing sign. Enter your date; if the result is near a boundary we will tell you, and adding a birth time settles it."),
    ]
    body = f"""<h1>Moon Sign Calculator — What Is My Moon Sign?</h1>
<p class="sub">Your Moon sign is your emotional core. The Moon moves fast, so we compute its true position for your birth moment — not a date-table guess.</p>
{chart_form("moon", cta="Calculate my Moon sign — free")}
<h2>Sun sign vs Moon sign</h2>
<p>The Sun is who you are becoming; the Moon is what you need along the way. A Sagittarius Sun with a Taurus Moon wants adventure and a very good mattress. In compatibility, Moon-to-Moon contact is often what makes a relationship feel like home — after the <a href="/zodiac-compatibility/">Sun-sign score</a>, compare Moon signs via the <a href="/big-three-calculator/">Big Three calculator</a>.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/moon-sign-calculator/", "Moon Sign Calculator — Your Moon Sign & Degree | RealZodiacTest",
         "Free moon sign calculator using the Moon's true position at your birth moment. Find your Moon sign and degree, with honest cusp warnings.",
         body, 0.85, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Zodiac sign calculator
    date_rows = "".join(f"<tr><td>{s['glyph']} {s['name']}</td><td>{s['dates']}</td><td>{s['element']}</td><td>{s['mode']}</td><td>{s['ruler']}</td></tr>" for s in SIGNS)
    faqs = [
        ("What is my zodiac sign?",
         "Enter your birth date (and time, if you were born on a cusp day) above. We compute the Sun's true ecliptic longitude for that moment and read the sign directly — more reliable than the fixed date tables printed in magazines, which drift by a day depending on the year."),
        ("What is a cusp sign?",
         "A birth within about a day of the Sun changing sign. You are not 'a bit of both' in the tropical system — the Sun is in exactly one sign at your birth minute — but cusp births do sit at 29° or 0°, which astrologers read as an emphasised, transitional placement."),
        ("Do zodiac sign dates change every year?",
         "Slightly. The Sun enters each sign at a specific moment that shifts by hours from year to year (leap years pull it back). That is why Aries starts on March 19, 20, or 21 depending on the year and your time zone."),
    ]
    body = f"""<h1>Zodiac Sign Calculator — What Is My Sign, Exactly?</h1>
<p class="sub">Date tables guess. We compute the Sun's true position on your birthday — cusp days included.</p>
{chart_form("sign", need_place=False, cta="Find my zodiac sign — free")}
<h2>Zodiac sign dates</h2>
<table><tr><th>Sign</th><th>Typical dates</th><th>Element</th><th>Mode</th><th>Ruler</th></tr>{date_rows}</table>
<p class="small">Typical dates only — the exact ingress moment moves by hours each year and depends on your time zone. The calculator above uses your actual birth date and time.</p>
<p>Your Sun sign is one third of the picture. Add your Moon and Rising signs with the <a href="/big-three-calculator/">Big Three calculator</a>, or check <a href="/zodiac-compatibility/">compatibility</a> with someone else's sign.</p>
{faq_html(faqs)}"""
    page("/zodiac-sign-calculator/", "Zodiac Sign Calculator — Your True Sun Sign & Dates | RealZodiacTest",
         "Free zodiac sign calculator: your true Sun sign from the Sun's real longitude, exact cusp handling, and the full zodiac dates table.",
         body, 0.85, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Real zodiac test
    faqs = [
        ("Did the zodiac signs change? Is Ophiuchus the 13th sign?",
         "No living tradition added a 13th sign. Ophiuchus is a constellation the Sun passes through for about 18 days, but the zodiac — tropical and sidereal alike — is twelve equal 30° signs, not a map of constellation boundaries. NASA itself has clarified it did not change anyone's sign."),
        ("What is the difference between tropical and sidereal zodiac?",
         "Tropical (Western) anchors 0° Aries to the March equinox, so signs track the seasons. Sidereal (Vedic) anchors to the fixed stars; precession has shifted it about 24° since the systems coincided roughly 2,000 years ago. Same sky, different coordinate choice."),
        ("So what is my 'real' sign?",
         "In the Western system this site uses, the sign computed above. If you follow Vedic astrology, your sidereal sign (also shown) is the relevant one. Neither is fake; they answer different questions."),
    ]
    body = f"""<h1>Real Zodiac Test — Your True Sign, and the Ophiuchus Question</h1>
<p class="sub">Every few years a headline claims your sign changed. Here is your sign computed from the Sun's actual position — and an honest explanation of the two zodiacs.</p>
{chart_form("real", need_place=False, cta="Run the real zodiac test — free")}
<h2>The short version</h2>
<p>Western astrology never claimed the signs were the constellations. The tropical zodiac divides the ecliptic into twelve 30° signs starting at the March equinox; precession moves the constellations behind them, which astrologers have known since Hipparchus. Vedic astrology made the other choice and anchors to the stars, which is why its signs now sit about 24° earlier. Ophiuchus, meanwhile, was never a sign in either system — it is a constellation the Sun crosses, like several others the ecliptic touches.</p>
<p>What <em>can</em> genuinely change your sign is a cusp birthday plus a sloppy date table. That is the part worth testing — and the calculator above does it with the Sun's true longitude and the exact ingress moment.</p>
<p>Next steps: your <a href="/big-three-calculator/">Big Three</a>, your <a href="/birth-chart-calculator/">full birth chart</a>, or <a href="/zodiac-compatibility/">compatibility</a> with someone whose sign you now know for certain.</p>
{faq_html(faqs)}"""
    page("/real-zodiac-test/", "Real Zodiac Test — True Sign, Ophiuchus & Sidereal Explained | RealZodiacTest",
         "Real zodiac test: your true Sun sign from the Sun's actual longitude, plus tropical vs sidereal zodiac and the Ophiuchus 13th-sign question explained honestly.",
         body, 0.8, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # Daily horoscope
    faqs = [
        ("How is this daily horoscope generated?",
         "From today's real Sun and Moon positions, computed in your browser with the same ephemeris as our birth charts. The free edition reads the transiting Sun's sector for your sign plus the Moon's sign and phase. It is deterministic — the same day and sign always produce the same text — and it is not written by a human astrologer or an AI chatbot."),
        ("What does the personalised horoscope add?",
         "Pro reads today's transits against your own natal Big Three (Sun, Moon, Rising) instead of your Sun sign alone: which life sector is lit, how today's Moon aspects your natal Moon, and what to lean into. It is included in Pro Monthly ($9.99/month) and Pro Yearly ($39/year)."),
        ("When does the horoscope update?",
         "Continuously — it is calculated from the current date and the Moon's current position whenever you open the page, so it can never be a stale, pre-written page."),
    ]
    body = f"""<h1>Daily Horoscope — Today, From the Real Sky</h1>
<p class="sub">Pick your sign. We read today's actual Sun and Moon positions for you — no pre-written filler, no expired pages.</p>
<div class="tool" data-daily>
<label for="daily-sign">Your Sun sign</label>
<select id="daily-sign" data-daily-sign></select>
<div class="result" data-daily-out aria-live="polite"></div>
</div>
<h2>Free vs personalised</h2>
<p>{OFFER['free']} The personalised edition — today's transits against your natal Sun, Moon, and Rising — is a Pro feature. Calculate your <a href="/big-three-calculator/">Big Three</a> first so the personalised reading knows your chart; it is remembered on this device.</p>
<p><a class="btn ghost" href="/pricing/">See Pro plans</a></p>
{faq_html(faqs)}"""
    page("/daily-horoscope/", "Daily Horoscope — Today's Sun & Moon for Your Sign | RealZodiacTest",
         "Free daily horoscope from today's real Sun and Moon positions. Personalised Pro edition reads transits against your natal Big Three.",
         body, 0.85, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

    # City match
    faqs = [
        ("How does the Cosmic City Match work?",
         "Your sign contributes its trait profile (pace, outdoors, career, culture, budget, values); your 18 answers contribute yours. We blend answers 60% with sign traits 40% and score 30 US cities on the same six dimensions. Your #1 city and match percentage are free."),
        ("What is in the full city report?",
         "Your complete Top 5 ranking, the six-dimension breakdown for each city, and a personalised story for why each city fits you. It is included in the one-time Full Report ($6.99, with compatibility and chart deep readings), Pro Monthly (3 full city reports/month), and Pro Yearly (unlimited, fair use 100/month)."),
        ("Is this relocation advice?",
         "No — it is entertainment and daydream fuel, albeit with real city data underneath. Visit before you move, and check jobs, housing, and climate with your head as well as your chart."),
    ]
    body = f"""<h1>Zodiac City Match — Which City Was Made for Your Sign?</h1>
<p class="sub">Your birthday plus 18 lifestyle questions, matched against 30 American cities. Your #1 city is free.</p>
<div class="tool" data-city-quiz>
<div data-quiz-out aria-live="polite"><p>Loading the quiz…</p></div>
</div>
<h2>Why a city quiz on an astrology site?</h2>
<p>Because 'where should I live?' is the most practical question people bring to their chart. Astrocartography maps planetary lines across the globe; our Cosmic City Match takes the friendlier route — your sign's temperament plus your actual lifestyle answers, scored against real cities on pace, outdoors, career, culture, budget, and values. Browse the <a href="/leo-city/">best city for Leo</a> style guides for each sign, or take the quiz for a ranking that is yours alone.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/zodiac-city-match/", "Zodiac City Match Quiz — Best City for Your Sign | RealZodiacTest",
         "Free zodiac city quiz: your sign plus 18 lifestyle questions matched against 30 US cities. Reveal your #1 cosmic city match instantly.",
         body, 0.9, schema=faq_schema(faqs), scripts=("app", "city"))

def build_pricing():
    faqs = [
        ("What is free, exactly?", OFFER["free"]),
        ("What does the Full Report include?", OFFER["report"]),
        ("How do Pro Monthly and Pro Yearly differ?",
         OFFER["monthly"] + " " + OFFER["yearly"] + " Yearly is not just cheaper per month — the allowances and the annual outlook report are larger."),
        ("How do I cancel?", OFFER["cancel"]),
        ("What is the refund policy?", OFFER["refund"] + f" Email {HELLO} and we will process it to your original payment method."),
        ("Do I need an account for the Full Report?",
         "No. You receive a permanent report link after checkout. If you sign in with Google, you can also claim the report into your account so it is saved alongside your charts."),
    ]
    body = f"""<h1>Pricing — Free Tools, One Report, or Pro</h1>
<p class="sub">Calculation is always free. You pay for depth: deep readings, saved charts, full city rankings, and a horoscope that knows your chart.</p>
{pricing_cards()}
<h2>Which should you choose?</h2>
<p><strong>Just curious about one pair, one chart, one move?</strong> The Full Report ($6.99 one-time) bundles all three deep readings into a single permanent report — no subscription to remember to cancel. <strong>Checking compatibility often, saving charts for family and friends, or wanting the personalised daily horoscope?</strong> Pro Monthly ($9.99/month) pays for itself in two deep readings. <strong>Here for the year?</strong> Pro Yearly ($39/year) is the best value: ten times the deep-reading allowance, unlimited city reports, and the annual outlook.</p>
{faq_html(faqs)}"""
    page("/pricing/", "Pricing — Free, Full Report $6.99, Pro $9.99/mo or $39/yr | RealZodiacTest",
         "RealZodiacTest pricing: free calculators, one-time Full Report $6.99, Pro Monthly $9.99/month, Pro Yearly $39/year best value. 14-day refund, cancel by email.",
         body, 0.9, schema=faq_schema(faqs))

# ---------------------------------------------------------------- pair pages
def element_key(a, b):
    if (a, b) in ELEMENT_PAIRS:
        return (a, b)
    return (b, a)

def build_pairs():
    for i, a in enumerate(SIGNS):
        for b in SIGNS[i:]:
            sc = score_pair(a["slug"], b["slug"])
            same = a["slug"] == b["slug"]
            title_pair = f"{a['name']} and {b['name']}"
            el_text = ELEMENT_PAIRS[element_key(a["element"], b["element"])]
            mode_key = tuple(sorted([a["mode"], b["mode"]], key=lambda m: ["Cardinal", "Fixed", "Mutable"].index(m))) if a["mode"] != b["mode"] else (a["mode"], a["mode"])
            mode_text = MODE_PAIRS[mode_key]
            if same:
                ruler_text = (f"Both partners share the same ruler, {RULER_MEANING[a['ruler']]}. A shared chart ruler gives this pairing an unusual shorthand — you want the same things from life in the same currency — and an equally shared blind spot, because neither of you supplies the missing perspective.")
                strengths = (f"Two {a['name']} partners amplify the sign's gift: {a['gift']}. Recognition is instant, values align without negotiation, and neither person has to explain their basic operating system. {a['name']} is {a['keywords']}, and together that becomes the household culture.")
                friction = (f"The shadow doubles too: {a['shadow']}. With nobody in the relationship naturally playing the opposite role, the pair must consciously import balance — routines, outside friendships, and honest feedback loops that a different-sign partner would have supplied by default.")
            else:
                ruler_text = (f"{a['name']} is ruled by {RULER_MEANING[a['ruler']]}; {b['name']} by {RULER_MEANING[b['ruler']]}. "
                              + ("Sharing a ruler family gives the pair a common underlying language even when the signs look different on the surface." if a["ruler"] == b["ruler"]
                                 else "Different rulers mean different bosses: loyalty and love have to be demonstrated in two currencies, and each partner must learn to recognise payment in the other's."))
                strengths = (f"{a['name']} brings {a['gift']}; {b['name']} brings {b['gift']}. At its best this pairing covers more of life than either sign manages alone — {a['name']} is {a['keywords']}, {b['name']} is {b['keywords']}, and the combination is wider than the sum.")
                friction = (f"The predictable friction: {a['name']}'s {a['shadow']} meets {b['name']}'s {b['shadow']}. Neither is a character flaw; both are the shadow side of genuine gifts. Couples who name these two patterns early — with humour — keep the strengths and defuse most of the cost.")
            related = []
            for other in SIGNS:
                if other["slug"] in (a["slug"], b["slug"]):
                    continue
                related.append((score_pair(a["slug"], other["slug"])["total"], a, other))
                if not same:
                    related.append((score_pair(b["slug"], other["slug"])["total"], b, other))
            related.sort(key=lambda x: -x[0])
            related_links = "".join(
                f'<li><a href="/compatibility/{pair_slug(x["slug"], y["slug"])}/">{x["name"]} and {y["name"]} compatibility</a> — {v}/100</li>'
                for v, x, y in related[:6])
            faqs = [
                (f"Are {a['name']} and {b['name']} compatible?",
                 f"In our element model, {title_pair} score {sc['total']}/100 — {verdict(sc['total']).lower()}. Love {sc['love']}, communication {sc['communication']}, trust {sc['trust']}, long-term {sc['long_term']}. The score describes starting friction, not destiny; the sections above show where this pair flows and where it grinds."),
                (f"What is the biggest challenge for {title_pair}?",
                 f"{a['name']}'s {a['shadow']}" + (f", doubled because both partners share it." if same else f" meeting {b['name']}'s {b['shadow']}.") + " Naming the pattern early, and agreeing how you will flag it in the moment, is the single highest-value habit for this pair."),
                (f"How can {title_pair} make it work long-term?",
                 f"Protect what each sign needs: {a['name']} needs {a['needs']}" + ("." if same else f"; {b['name']} needs {b['needs']}.") + " Add a weekly check-in, explicit agreements about money and home, and respect for two different love languages — " + (f"{a['name']} {a['love']}." if same else f"{a['name']} {a['love']}, while {b['name']} {b['love']}. ")),
            ]
            body = f"""<h1>{title_pair} Compatibility — {sc['total']}/100</h1>
<p class="sub">{a['glyph']} {a['name']} ({a['dates']}, {a['element']}) and {b['glyph']} {b['name']} ({b['dates']}, {b['element']}): {verdict(sc['total']).lower()}. Try the calculator, then read the full breakdown.</p>
{compat_widget(a['slug'], b['slug'])}
<h2>{title_pair} at a glance</h2>
<table>
<tr><th>Overall</th><th>Love</th><th>Communication</th><th>Trust</th><th>Long-term</th></tr>
<tr><td><strong>{sc['total']}/100</strong></td><td>{sc['love']}/100</td><td>{sc['communication']}/100</td><td>{sc['trust']}/100</td><td>{sc['long_term']}/100</td></tr>
</table>
<p>{a['name']} is {a['keywords']} — a {a['mode']} {a['element']} sign ruled by {a['ruler']}, whose gift is {a['gift']}. {b['name']} is {b['keywords']} — a {b['mode']} {b['element']} sign ruled by {b['ruler']}, whose gift is {b['gift']}. {'Same sign, same element, same mode: this is the mirror pairing.' if same else f"Their elements {'match' if a['element']==b['element'] else 'differ'}, their modes {'match' if a['mode']==b['mode'] else 'differ'}, and the score above is how those ingredients combine."}</p>
<h2>Element chemistry: {a['element']} meets {b['element']}</h2>
<p>{el_text}</p>
<h2>Mode dynamic: {a['mode']} with {b['mode']}</h2>
<p>{mode_text}</p>
<h2>Ruling planets: {a['ruler']} and {b['ruler']}</h2>
<p>{ruler_text}</p>
<h2>Love and attraction</h2>
<p>{a['name']} {a['love']}. {'Two partners with the identical love language rarely have to translate — the risk is assuming, rather than asking.' if same else f"{b['name']} {b['love']}. Attraction here works when each partner offers love in the other's language at least some of the time, instead of only their own."} The love sub-score of {sc['love']}/100 reflects element harmony, polarity balance, and the angle between the signs.</p>
<h2>Communication</h2>
<p>{a['name']} communicates {a['comm']}; {b['name']} communicates {b['comm']}. Communication scores {sc['communication']}/100 for this pair. {'Identical styles mean fast understanding and identical blind spots in an argument.' if same else 'The styles differ enough that translation is a learnable skill here — and the couples who learn it report the score rising in practice.'}</p>
<h2>Trust and loyalty</h2>
<p>For {a['name']}, trust is {a['trust']}. For {b['name']}, trust is {b['trust']}. Trust scores {sc['trust']}/100. {'Shared standards make loyalty simple and betrayal, if it comes, feel doubly personal.' if same else 'Different trust currencies are the usual source of "I did everything right" arguments — check what your partner actually counts.'}</p>
<h2>Strengths of this pairing</h2>
<p>{strengths}</p>
<h2>Friction points</h2>
<p>{friction}</p>
<h2>Long-term outlook</h2>
<p>Long-term potential scores {sc['long_term']}/100. What decides it is rarely chemistry — it is whether {a['name']}'s need for {a['needs']}{' is protected' if same else f" and {b['name']}'s need for {b['needs']} are both protected"} as non-negotiables rather than rewards, and whether money, home, and time get explicit agreements instead of assumptions. A personal reading should also compare Moon and Rising signs: calculate both <a href="/big-three-calculator/">Big Threes</a> and see whether the emotional and presentation layers help or complicate the Sun-sign story. The deep reading for this exact pair — love, communication, conflict, and advice chapters — is included in Pro and in the one-time <a href="/pricing/">Full Report ($6.99)</a>.</p>
<h2>Related pairings</h2>
<ul>{related_links}</ul>
<p>Back to the <a href="/zodiac-compatibility/">full compatibility matrix</a> · <a href="/compatibility/{a['slug']}/">{a['name']} compatibility hub</a>{'' if same else f' · <a href="/compatibility/{b["slug"]}/">{b["name"]} compatibility hub</a>'}</p>
{faq_html(faqs)}"""
            page(f"/compatibility/{pair_slug(a['slug'], b['slug'])}/",
                 f"{title_pair} Compatibility — {sc['total']}/100 Love, Trust & Long-Term | RealZodiacTest",
                 f"{title_pair} compatibility score {sc['total']}/100: love {sc['love']}, communication {sc['communication']}, trust {sc['trust']}, long-term {sc['long_term']}. Element, mode, rulers, strengths, friction, and advice.",
                 body, 0.8, schema=faq_schema(faqs))

def build_sign_hubs():
    for s in SIGNS:
        ranked = sorted(((score_pair(s["slug"], o["slug"])["total"], o) for o in SIGNS), key=lambda x: -x[0])
        rows = "".join(
            f'<tr><td><a href="/compatibility/{pair_slug(s["slug"], o["slug"])}/">{s["glyph"]} {s["name"]} and {o["glyph"]} {o["name"]}</a></td>'
            f'<td>{o["element"]}</td><td><strong>{v}/100</strong></td><td>{verdict(v)}</td></tr>'
            for v, o in ranked)
        best, worst = ranked[0], ranked[-1]
        faqs = [
            (f"Who is {s['name']} most compatible with?",
             f"In our element model, {s['name']}'s highest score is with {best[1]['name']} ({best[0]}/100), followed by {ranked[1][1]['name']} ({ranked[1][0]}/100) and {ranked[2][1]['name']} ({ranked[2][0]}/100). Same-element and complementary-element pairs dominate the top of the table."),
            (f"Who is {s['name']} least compatible with?",
             f"{worst[1]['name']} scores lowest with {s['name']} ({worst[0]}/100) in this model — usually an element clash plus a square or quincunx angle. Low scores mean more starting friction, not impossibility; the pair guide explains the specific work."),
            (f"What does {s['name']} need in a relationship?",
             f"{s['name']} needs {s['needs']}. In love, {s['name']} {s['love']}. Trust is {s['trust']}."),
        ]
        body = f"""<h1>{s['glyph']} {s['name']} Compatibility — Best and Worst Matches</h1>
<p class="sub">{s['name']} ({s['dates']}) is a {s['mode']} {s['element']} sign ruled by {s['ruler']}: {s['keywords']}. Here is how {s['name']} pairs with every sign, scored.</p>
{compat_widget(s['slug'], ranked[0][1]['slug'])}
<h2>{s['name']} with every sign, ranked</h2>
<table><tr><th>Pairing</th><th>Their element</th><th>Score</th><th>Verdict</th></tr>{rows}</table>
<h2>How {s['name']} loves</h2>
<p>{s['name']} {s['love']}. Communication is {s['comm']}, and trust is {s['trust']}. The gift {s['name']} brings a partner is {s['gift']}; the shadow to watch is {s['shadow']}.</p>
<p>Sun signs are the headline. For a personal reading, compare Moon and Rising signs too — start with your <a href="/big-three-calculator/">Big Three</a>. Wondering where {s['name']} should live? See the <a href="/{s['slug']}-city/">best city for {s['name']}</a> guide or take the <a href="/zodiac-city-match/">city quiz</a>.</p>
{faq_html(faqs)}"""
        page(f"/compatibility/{s['slug']}/",
             f"{s['name']} Compatibility — Best & Worst Matches Ranked | RealZodiacTest",
             f"{s['name']} compatibility with all 12 signs ranked: best match {best[1]['name']} ({best[0]}/100). Scores, love style, trust, and links to every pair guide.",
             body, 0.85, schema=faq_schema(faqs))

# ---------------------------------------------------------------- city pages
def city_ranking(sign_slug):
    zodiac = next(z for z in CITY["zodiacs"] if z["sign"] == BY_SLUG[sign_slug]["name"])
    keys = ["pace", "outdoor", "career_ambition", "nightlife", "budget_flex", "liberal"]
    scored = []
    for city in CITY["cities"]:
        total = sum(5 - abs(zodiac["traits"][k] - city["scores"][k]) for k in keys)
        scored.append((round(total / (len(keys) * 5) * 100), city))
    scored.sort(key=lambda x: -x[0])
    return scored

def build_city_pages():
    dim_labels = {"pace": "Pace", "outdoor": "Outdoors", "career_ambition": "Career",
                  "nightlife": "Culture", "budget_flex": "Budget", "liberal": "Values"}
    for s in SIGNS:
        ranked = city_ranking(s["slug"])
        top_score, top = ranked[0]
        hook = CITY["hooks"].get(top["name"], {})
        hook_text = hook.get("fast") if s["element"] in ("Fire", "Air") else hook.get("slow")
        locked = "".join(
            f'<div class="card locked" style="margin:12px 0"><div class="blur"><h3>#{i+2} {esc(c["name"])}, {esc(c["state"])} — {v}% match</h3><p>{esc(c["desc"])}</p></div>'
            f'<div class="lock-note">#{i+2} · {esc(c["name"][0])}···· · {v}% — unlock the full Top 5</div></div>'
            for i, (v, c) in enumerate(ranked[1:5]))
        worst_score, worst = ranked[-1]
        zodiac = next(z for z in CITY["zodiacs"] if z["sign"] == s["name"])
        dim_rows = "".join(
            f"<tr><td>{dim_labels[k]}</td><td>{zodiac['traits'][k]}/5</td><td>{top['scores'][k]}/5</td></tr>"
            for k in dim_labels)
        faqs = [
            (f"What is the best city for {s['name']}?",
             f"By sign traits alone, {top['name']}, {top['state']} ranks #1 for {s['name']} at {top_score}% in our six-dimension model. Your personal ranking can differ once your own lifestyle answers count for 60% — take the <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> for a Top 5 that is yours."),
            (f"Where should a {s['name']} live?",
             f"Somewhere that provides {s['needs']}. {s['city']}"),
            (f"Which city should {s['name']} avoid?",
             f"{worst['name']}, {worst['state']} scores lowest for {s['name']} ({worst_score}%) in the generic ranking. More generally: {s['avoid']}"),
        ]
        body = f"""<h1>Best City for {s['glyph']} {s['name']} — Where Should {s['name']} Live?</h1>
<p class="sub">{s['city']}</p>
<div class="card">
<p class="small" style="letter-spacing:.1em;text-transform:uppercase">#{1} generic match for {s['name']}</p>
<h2 style="margin-top:4px">{esc(top['name'])}, {esc(top['state'])} — {top_score}% match</h2>
<p class="small">{esc(' · '.join(top['vibe']))} · Cost: {esc(top['stats']['cost'])} · Climate: {esc(top['stats']['climate'])} · Population: {esc(top['stats']['pop'])}</p>
<p>{esc(top['desc'])}</p>
<p>{esc(hook_text or '')}</p>
<table><tr><th>Dimension</th><th>{s['name']} wants</th><th>{esc(top['name'])} offers</th></tr>{dim_rows}</table>
</div>
<h2>{s['name']}'s Top 5 cities</h2>
<p>The ranking below is the <em>generic</em> {s['name']} ranking — sign traits only. Your personalised ranking blends your own answers (60%) with your sign (40%) and often reorders it. The full Top 5 with breakdowns is in the Full Report ($6.99 one-time) and Pro; your personal #1 from the quiz is always free.</p>
{locked}
<p><a class="btn" href="/zodiac-city-match/">Take the quiz — reveal my personal #1 free</a> <a class="btn ghost" href="/pricing/">Unlock the full Top 5</a></p>
<h2>What {s['name']} needs from a city</h2>
<p>{s['name']} ({s['dates']}, {s['mode']} {s['element']}, ruled by {s['ruler']}) is {s['keywords']}. The gift is {s['gift']}; the shadow is {s['shadow']}. A city works for {s['name']} when it provides {s['needs']} — and quietly fails when it does the opposite, however good it looks in rankings.</p>
<h2>Cities {s['name']} should think twice about</h2>
<p>{s['avoid']} In the generic model, {esc(worst['name'])}, {esc(worst['state'])} scores lowest for {s['name']} ({worst_score}%) — a fine city for other signs, a mismatch for this temperament.</p>
<p>Compare other signs: {''.join(f'<a href="/{o["slug"]}-city/">{o["name"]}</a> · ' for o in SIGNS if o["slug"] != s["slug"])}</p>
{faq_html(faqs)}"""
        page(f"/{s['slug']}-city/",
             f"Best City for {s['name']} — Where Should {s['name']} Live? | RealZodiacTest",
             f"The best city for {s['name']} is {top['name']}, {top['state']} ({top_score}% generic match). {s['name']} city needs, Top 5 ranking, cities to avoid, and the free personalised quiz.",
             body, 0.85, schema=faq_schema(faqs))

# ---------------------------------------------------------------- legal etc.
def build_legal():
    body = f"""<h1>About RealZodiacTest</h1>
<p class="sub">A zodiac compatibility engine, a real birth-chart calculator, and a city-matching quiz — built on transparent models and honest labelling.</p>
<h2>What this site is</h2>
<p>RealZodiacTest started as Cosmic City Match, a quiz that matched your sign to an American city. It has grown into three tools: <a href="/zodiac-compatibility/">compatibility</a> for all 78 sign pairs, a <a href="/birth-chart-calculator/">birth chart calculator</a> using a real astronomical ephemeris, and the <a href="/zodiac-city-match/">Cosmic City Match</a> quiz, which keeps its name as our city product.</p>
<h2>Our method</h2>
<p><strong>Compatibility</strong> uses a deterministic element model: element harmony 40%, mode dynamic 20%, ruling planets 20%, polarity 10%, sign angle 10%. The same pair always scores the same; the model is stated wherever a score appears.</p>
<p><strong>Birth charts</strong> are computed in your browser with Astronomy Engine (MIT licence; VSOP87/NOVAS models, about ±1 arcminute), tropical zodiac, whole-sign houses. Birthplace data covers 3,000+ cities derived from GeoNames (CC BY 4.0) with real IANA time zones and historical daylight-saving rules. Your birth data is not uploaded unless you save a chart to your account.</p>
<p><strong>City matching</strong> blends your 18 lifestyle answers (60%) with your sign's trait profile (40%) across pace, outdoors, career, culture, budget, and values, scored against 30 US cities.</p>
<h2>Entertainment, honestly</h2>
<p>Astrology is a symbolic tradition, not a science. We calculate the astronomy precisely and present the interpretation as entertainment. Nothing here is medical, financial, legal, or relationship advice, and no prediction is guaranteed. We do not sell psychic readings by the minute, and we never promise that a score decides a relationship.</p>
<h2>Pricing in one paragraph</h2>
<p>{OFFER['free']} {OFFER['report']} {OFFER['monthly']} {OFFER['yearly']} {OFFER['cancel']} {OFFER['refund']}</p>
<h2>Contact</h2>
<p>Email <a href="mailto:{HELLO}">{HELLO}</a> — for support, refunds, cancellations, and corrections. We read everything.</p>"""
    page("/about/", "About RealZodiacTest — Method, Ephemeris & Honest Astrology",
         "How RealZodiacTest works: transparent compatibility model, real ephemeris birth charts (Astronomy Engine, MIT), city matching method, pricing, and contact.",
         body, 0.7)

    body = f"""<h1>Contact RealZodiacTest</h1>
<p class="sub">One inbox for everything: <a href="mailto:{HELLO}">{HELLO}</a></p>
<div class="card">
<h2>Email us</h2>
<p><strong>Support &amp; questions:</strong> <a href="mailto:{HELLO}">{HELLO}</a></p>
<p><strong>Cancel Pro:</strong> email <a href="mailto:{HELLO}?subject=Cancel%20Pro">{HELLO}</a> with the subject <strong>Cancel Pro</strong> from your account email, at least 24 hours before renewal. Access continues to the end of the paid period.</p>
<p><strong>Refunds:</strong> {OFFER['refund']} Email us with your order email and we will process it to your original payment method.</p>
<p><strong>Privacy &amp; data deletion:</strong> email us to export or delete your account data (saved charts, reports, entitlement record).</p>
</div>
<h2>Before you write</h2>
<p>Compatibility scores, Big Three and birth-chart placements, your city #1 match, and the Sun-sign daily horoscope are free without an account. If a paid feature did not unlock after checkout, sign in with the same Google account you paid with and open your <a href="/account/">account page</a> — then email us if it still looks wrong, and we will fix or refund it.</p>"""
    page("/contact/", "Contact RealZodiacTest — Support, Cancel Pro, Refunds",
         f"Contact RealZodiacTest at {HELLO} for support, Pro cancellation (subject: Cancel Pro), refunds, and privacy requests.",
         body, 0.7)

    body = f"""<h1>Terms of Service</h1>
<p class="small">Last updated {LASTMOD}. By using RealZodiacTest you agree to these terms.</p>
<h2>1. The service</h2>
<p>RealZodiacTest provides astrology entertainment tools: zodiac compatibility scores and guides, birth-chart and Big Three calculation, a zodiac city-matching quiz, and daily horoscopes. Features described as planned or coming soon are not part of the paid service until they launch. The service is for entertainment only; it is not medical, financial, legal, or relationship advice, and no prediction or outcome is guaranteed.</p>
<h2>2. Accounts and age</h2>
<p>Accounts and paid features are for users aged 18 or older. You sign in with Google; you are responsible for activity under your account. Free tools may be used without an account.</p>
<h2>3. Pricing and plans</h2>
<p>{OFFER['free']}</p>
<p>{OFFER['report']}</p>
<p>{OFFER['monthly']}</p>
<p>{OFFER['yearly']}</p>
<p>Prices are in US dollars. Taxes may apply depending on your location and are shown at checkout where required. Fair-use limits stated above (for example 100 city reports/month on Pro Yearly) are part of the plan.</p>
<h2>4. Auto-renewal and cancellation</h2>
<p>{OFFER['cancel']} The Full Report is a one-time purchase and does not renew.</p>
<h2>5. Refunds</h2>
<p>{OFFER['refund']} See the <a href="/refund-policy/">Refund Policy</a> for details.</p>
<h2>6. Acceptable use</h2>
<p>Do not scrape the site at a rate that degrades it for others, attempt to bypass paid-feature checks or usage limits, resell access, or use the service to harass anyone. We may suspend accounts that abuse the service or its payment systems.</p>
<h2>7. Intellectual property</h2>
<p>Site content, scoring models, and report text belong to RealZodiacTest. Ephemeris calculation uses Astronomy Engine under the MIT licence; birthplace data is derived from GeoNames under CC BY 4.0. You may share your own results and report screenshots for personal use.</p>
<h2>8. Availability and changes</h2>
<p>We aim for high availability but do not guarantee uninterrupted service. We may change features or prices prospectively; paid periods already purchased keep the entitlements described at purchase. Material terms changes will be posted here with a new date.</p>
<h2>9. Liability</h2>
<p>To the maximum extent permitted by law, RealZodiacTest is not liable for indirect or consequential losses arising from use of the service, and total liability is limited to the amount you paid us in the twelve months before the claim. Nothing in these terms limits liability that cannot be limited by law. If you breach these terms, you are responsible for losses your breach causes us, including payment-network penalties from fraudulent chargebacks on delivered digital goods.</p>
<h2>10. Contact</h2>
<p>Questions about these terms: <a href="mailto:{HELLO}">{HELLO}</a>.</p>"""
    page("/terms/", "Terms of Service | RealZodiacTest",
         "RealZodiacTest terms: free tools, Full Report $6.99 one-time, Pro Monthly $9.99, Pro Yearly $39, auto-renewal and cancellation, 14-day refunds, 18+, entertainment only.",
         body, 0.6)

    body = f"""<h1>Privacy Policy</h1>
<p class="small">Last updated {LASTMOD}.</p>
<h2>What we collect</h2>
<p><strong>Birth data</strong> (date, time, place) is processed in your browser to calculate charts and is not uploaded, unless you sign in and explicitly save a chart archive or buy a Full Report containing your chart reading; saved data is stored in your account record until you delete it.</p>
<p><strong>Account data:</strong> if you sign in with Google we store your email, name, profile picture URL, plan/entitlement status, usage counters, saved charts, and claimed reports.</p>
<p><strong>Quiz and report data:</strong> a Full Report snapshot (your compatibility pair, chart placements, and city ranking at purchase) is stored so the report remains viewable by its link or your account. Guest report links act as bearer tokens — treat them like passwords.</p>
<p><strong>Payments</strong> are processed by Waffo. We never see or store your card number; we store order references, plan, amount, and entitlement status.</p>
<p><strong>Analytics:</strong> we use Google Analytics 4 and Microsoft Clarity with cookies to understand aggregate usage. They may collect device, browser, and interaction data under their own policies.</p>
<h2>What we do not do</h2>
<p>We do not sell personal data. We do not use your birth data for advertising. We do not send marketing email without consent; transactional email about your account or orders may be sent as needed.</p>
<h2>Retention</h2>
<p>Account data is kept until you ask us to delete it. Guest report snapshots are kept so purchased reports remain viewable. Legacy quiz unlock tokens expire after 7 days. Webhook and order records are kept for accounting and dispute handling.</p>
<h2>Your rights</h2>
<p>You may request access, correction, export, or deletion of your personal data by emailing <a href="mailto:{HELLO}">{HELLO}</a>. California residents have CCPA rights including knowing, deleting, and opting out of sale (we do not sell data). The service is not directed at children under 18, and accounts and paid features require 18+; we do not knowingly collect data from children.</p>
<h2>Cookies</h2>
<p>Essential cookies keep you signed in. Analytics cookies (GA4, Clarity) measure usage. You can block cookies in your browser; free tools still work, but sign-in will not persist.</p>
<h2>Contact</h2>
<p>Privacy questions: <a href="mailto:{HELLO}">{HELLO}</a>.</p>"""
    page("/privacy/", "Privacy Policy | RealZodiacTest",
         "RealZodiacTest privacy: birth data stays in your browser unless you save it, Google sign-in account data, Waffo payments, GA4/Clarity analytics, your rights.",
         body, 0.6)

    body = f"""<h1>Refund Policy</h1>
<p class="small">Last updated {LASTMOD}.</p>
<h2>The short version</h2>
<p>{OFFER['refund']}</p>
<h2>Full Report ($6.99 one-time)</h2>
<p>If the report has not been viewed, email <a href="mailto:{HELLO}">{HELLO}</a> within 14 days of purchase for a full refund. If a technical failure prevented delivery or viewing, we refund at any time or re-deliver the report — your choice.</p>
<h2>Pro subscriptions ($9.99/month, $39/year)</h2>
<p>Within 14 days of a charge, if you have not used deep-reading features (compatibility deep readings, chart archives, full city reports, personalised horoscope) in that period, email us for a full refund of that charge. {OFFER['cancel']}</p>
<h2>How refunds are paid</h2>
<p>Refunds go to the original payment method via Waffo, typically within 5–10 business days after approval. Email <a href="mailto:{HELLO}">{HELLO}</a> from your account or order email so we can find the order quickly.</p>"""
    page("/refund-policy/", "Refund Policy — 14-Day Refunds | RealZodiacTest",
         "RealZodiacTest refund policy: 14-day refunds on unused Full Reports and subscriptions, technical-failure refunds any time, how to cancel Pro.",
         body, 0.6)

def build_account_report():
    body = f"""<h1>My Account</h1>
<p class="sub">Your plan, usage, saved charts, and reports.</p>
<div data-account-out aria-live="polite"><p>Loading your account…</p></div>
<script>
(function(){{
  var out=document.querySelector("[data-account-out]");
  function esc(x){{return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}}
  Promise.all([
    fetch("/api/auth/me").then(function(r){{return r.ok?r.json():null;}}).catch(function(){{return null;}}),
    fetch("/api/pay/status").then(function(r){{return r.json();}}).catch(function(){{return null;}})
  ]).then(function(res){{
    var me=res[0],status=res[1];
    if(!me||!me.signedIn){{
      out.innerHTML='<div class="card"><h2>Sign in</h2><p>Sign in with Google to see your plan, usage, saved charts, and claimed reports. Free tools never need an account.</p>'+
      (status&&status.sign_in_ready
        ? '<p><a class="btn" href="/api/auth/google/start?returnTo=/account/">Sign in with Google</a></p>'
        : '<p class="notice">Google sign-in is temporarily unavailable — please try again in a moment. Free tools are fully open meanwhile. Questions: {HELLO}</p>')+"</div>";
      return;
    }}
    var tier=me.tier||"free",lim=me.limits||{{}},use=me.usage||{{}};
    var planName=tier==="yearly"?"Pro Yearly — $39/year":tier==="monthly"?"Pro Monthly — $9.99/month":"Free";
    var html='<div class="card"><h2>'+esc(me.name||me.email)+'</h2><p>'+esc(me.email)+'</p>'+
      '<p><strong>Plan:</strong> '+planName+(me.pro_until_iso?' · renews/expires '+esc(me.pro_until_iso.slice(0,10)):"")+"</p>"+
      '<table><tr><th>Feature</th><th>Used</th><th>Allowance</th></tr>'+
      '<tr><td>Compatibility deep readings ('+esc(use.month||"")+')</td><td>'+(use.compat||0)+'</td><td>'+(lim.compat||0)+'/month</td></tr>'+
      '<tr><td>Full city reports ('+esc(use.month||"")+')</td><td>'+(use.city||0)+'</td><td>'+(lim.city||0)+'/month</td></tr>'+
      '<tr><td>Birth-chart archives</td><td>'+(me.chart_archives_used||0)+'</td><td>'+(lim.chart_archives||0)+'</td></tr>'+
      '<tr><td>Saved reports</td><td>'+(me.saved_reports_used||0)+'</td><td>'+(lim.saved_reports||0)+'</td></tr></table>'+
      (tier==="free"?'<p><a class="btn" href="/pricing/">Upgrade to Pro</a></p>'
        :'<p class="small">To cancel auto-renewal, email {HELLO} with subject "Cancel Pro" at least 24 hours before renewal; access continues to the end of the paid period.</p>')+
      '<p><a class="btn ghost" href="/api/auth/logout">Sign out</a></p></div>'+
      '<div class="card"><h2>Saved charts</h2><div data-charts>Loading…</div></div>'+
      '<div class="card"><h2>My reports</h2><div data-reports>Loading…</div>'+
      '<p class="small">Bought a Full Report as a guest? Open its report link and claim it into this account.</p></div>';
    out.innerHTML=html;
    fetch("/api/charts").then(function(r){{return r.json();}}).then(function(j){{
      var el=out.querySelector("[data-charts]");
      if(!j.charts||!j.charts.length){{el.innerHTML='<p>No saved charts yet. Calculate one on the <a href="/birth-chart-calculator/">birth chart calculator</a> and save it (Pro).</p>';return;}}
      el.innerHTML=j.charts.map(function(c){{
        var ch=c.chart||{{}};
        return '<p><strong>'+esc(ch.sun||"?")+' Sun · '+esc(ch.moon||"?")+' Moon'+(ch.rising?' · '+esc(ch.rising)+' Rising':"")+'</strong> <span class="small">saved '+esc((c.saved_at||"").slice(0,10))+'</span> '+
        '<button class="btn ghost" data-del-chart="'+esc(c.id)+'" style="padding:4px 12px;min-height:34px">Delete</button></p>';
      }}).join("");
      el.querySelectorAll("[data-del-chart]").forEach(function(b){{
        b.addEventListener("click",function(){{
          fetch("/api/charts?id="+encodeURIComponent(b.getAttribute("data-del-chart")),{{method:"DELETE"}}).then(function(){{location.reload();}});
        }});
      }});
    }}).catch(function(){{}});
    fetch("/api/report").then(function(r){{return r.json();}}).then(function(j){{
      var el=out.querySelector("[data-reports]");
      if(!j.reports||!j.reports.length){{el.innerHTML='<p>No reports yet. The <a href="/pricing/">Full Report ($6.99 one-time)</a> bundles compatibility, chart, and city deep readings.</p>';return;}}
      el.innerHTML=j.reports.map(function(r){{
        return '<p><a href="/report/?token='+encodeURIComponent(r.token)+'">Full Report</a> <span class="small">'+esc(r.status)+(r.paid_at?' · '+esc(r.paid_at.slice(0,10)):"")+"</span></p>";
      }}).join("");
    }}).catch(function(){{}});
  }});
}})();
</script>"""
    page("/account/", "My Account | RealZodiacTest", "Your RealZodiacTest plan, usage, saved charts, and reports.",
         body, 0, noindex=True)

    body = f"""<h1>Your Full Report</h1>
<p class="sub">Compatibility deep reading · birth-chart deep reading · city Top 5. One purchase, permanently viewable here.</p>
<div data-report-out aria-live="polite"><p>Loading your report…</p></div>
<script>
(function(){{
  var out=document.querySelector("[data-report-out]");
  var token=new URLSearchParams(location.search).get("token")||"";
  function esc(x){{return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}}
  if(!token){{
    out.innerHTML='<div class="card"><h2>No report link</h2><p>Open the report link from your checkout return, or sign in and find claimed reports on your <a href="/account/">account page</a>. New here? The Full Report is $6.99 one-time — see <a href="/pricing/">pricing</a>.</p></div>';
    return;
  }}
  var tries=0;
  function load(){{
    fetch("/api/report?token="+encodeURIComponent(token)).then(function(r){{return r.json().then(function(j){{return{{ok:r.ok,j:j}};}});}})
    .then(function(res){{
      if(res.ok&&res.j.paid){{render(res.j.report,res.j.deep||{{}});return;}}
      if(res.ok&&res.j.paid===false&&tries<10){{
        tries++;
        out.innerHTML='<div class="card"><h2>Confirming your payment…</h2><p>Checkout returns sometimes beat the payment webhook by a few seconds. This page checks again automatically ('+tries+'/10).</p></div>';
        setTimeout(load,3000);return;
      }}
      out.innerHTML='<div class="card"><h2>Report not unlocked yet</h2><p>Status: '+esc(res.j.status||res.j.error||"unknown")+'. If you just paid, wait a minute and refresh. If it stays locked, email {HELLO} with your order email and we will fix or refund it.</p></div>';
    }}).catch(function(){{out.innerHTML='<div class="notice err">Network error — please refresh.</div>';}});
  }}
  function render(report,deep){{
    var snap=report.snapshot||{{}};
    var html='<div class="card"><h2>Full Report — unlocked</h2><p class="small">Paid '+(report.paid_at?esc(report.paid_at.slice(0,10)):"")+' · Keep this link: it is your permanent access. <button class="btn ghost" data-claim style="padding:6px 14px;min-height:38px">Claim into my account</button></p><div data-claim-msg></div></div>';
    if(snap.compat){{
      html+='<div class="card"><h2>Compatibility</h2><div data-compat-deep>Loading deep reading…</div></div>';
    }}else{{
      html+='<div class="card"><h2>Compatibility</h2><p>No pair was selected before purchase. Run the <a href="/zodiac-compatibility/">compatibility test</a> free, any time.</p></div>';
    }}
    if(snap.chart&&snap.chart.placements){{
      html+='<div class="card"><h2>Birth chart</h2><p><strong>'+esc(snap.chart.sun||"")+' Sun · '+esc(snap.chart.moon||"")+' Moon'+(snap.chart.rising?' · '+esc(snap.chart.rising)+' Rising':"")+'</strong></p><div data-chart-deep>Loading deep reading…</div></div>';
    }}else{{
      html+='<div class="card"><h2>Birth chart</h2><p>No chart was calculated before purchase. Use the <a href="/birth-chart-calculator/">birth chart calculator</a> free, any time.</p></div>';
    }}
    if(snap.city&&snap.city.top){{
      html+='<div class="card"><h2>Your city Top 5</h2>'+snap.city.top.map(function(t,i){{
        var bd=t.breakdown?Object.keys(t.breakdown).map(function(k){{return k.replace("_"," ")+" "+t.breakdown[k]+"%";}}).join(" · "):"";
        return '<p><strong>#'+(i+1)+' '+esc(t.name)+', '+esc(t.state)+' — '+esc(t.score)+'% match.</strong> '+esc(t.desc||"")+(bd?'<br><span class="small">'+esc(bd)+"</span>":"")+"</p>";
      }}).join("")+"</div>";
    }}else{{
      html+='<div class="card"><h2>City match</h2><p>No quiz result was saved before purchase. Take the <a href="/zodiac-city-match/">city quiz</a> free — your #1 match is always revealed.</p></div>';
    }}
    html+='<p class="small">For entertainment. Questions: {HELLO}</p>';
    out.innerHTML=html;
    var claimBtn=out.querySelector("[data-claim]");
    if(claimBtn)claimBtn.addEventListener("click",function(){{
      fetch("/api/report",{{method:"POST",headers:{{"content-type":"application/json"}},body:JSON.stringify({{token:token}})}})
      .then(function(r){{return r.json().then(function(j){{return{{ok:r.ok,j:j}};}});}})
      .then(function(res){{
        out.querySelector("[data-claim-msg]").innerHTML=res.ok
          ?'<p class="ok">Claimed — find it on your <a href="/account/">account page</a>.</p>'
          :'<p><a href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname+location.search)+'">Sign in with Google</a> first, then claim.</p>';
      }});
    }});
    /* Deep chapters are re-generated server-side for report holders via
       the same generators Pro uses; the snapshot above is the record. */
    var cd=out.querySelector("[data-compat-deep]");
    if(cd)cd.innerHTML=deep.compat||'<p>Run the <a href="/zodiac-compatibility/">compatibility test</a> free, any time.</p>';
    var chd=out.querySelector("[data-chart-deep]");
    if(chd)chd.innerHTML=deep.chart||'<p>Re-open the <a href="/birth-chart-calculator/">birth chart calculator</a> with the same birth data to see the wheel, houses, and aspects.</p>';
  }}
  load();
}})();
</script>"""
    page("/report/", "Your Full Report | RealZodiacTest", "Your purchased RealZodiacTest Full Report: compatibility, birth chart, and city Top 5.",
         body, 0, noindex=True)

# ---------------------------------------------------------------- main
# ---------------------------------------------------------------- low-KD batch 2026-12-26
ANIMALS = [
    ("rat", "Rat", "🐀", "quick-witted, resourceful, charming", "2020, 2008, 1996, 1984"),
    ("ox", "Ox", "🐂", "patient, dependable, strong-willed", "2021, 2009, 1997, 1985"),
    ("tiger", "Tiger", "🐅", "brave, magnetic, competitive", "2022, 2010, 1998, 1986"),
    ("rabbit", "Rabbit", "🐇", "gentle, diplomatic, artistic", "2023, 2011, 1999, 1987"),
    ("dragon", "Dragon", "🐉", "confident, charismatic, ambitious", "2024, 2012, 2000, 1988"),
    ("snake", "Snake", "🐍", "wise, intuitive, private", "2025, 2013, 2001, 1989"),
    ("horse", "Horse", "🐎", "free-spirited, energetic, warm", "2026, 2014, 2002, 1990"),
    ("goat", "Goat", "🐐", "kind, creative, peace-loving", "2015, 2003, 1991, 1979"),
    ("monkey", "Monkey", "🐒", "clever, playful, inventive", "2016, 2004, 1992, 1980"),
    ("rooster", "Rooster", "🐓", "observant, honest, meticulous", "2017, 2005, 1993, 1981"),
    ("dog", "Dog", "🐕", "loyal, honest, protective", "2018, 2006, 1994, 1982"),
    ("pig", "Pig", "🐖", "generous, sincere, easy-going", "2019, 2007, 1995, 1983"),
]
TRINES = [("rat", "dragon", "monkey"), ("ox", "snake", "rooster"),
          ("tiger", "horse", "dog"), ("rabbit", "goat", "pig")]
SECRET = {"rat": "ox", "ox": "rat", "tiger": "pig", "pig": "tiger", "rabbit": "dog", "dog": "rabbit",
          "dragon": "rooster", "rooster": "dragon", "snake": "monkey", "monkey": "snake",
          "horse": "goat", "goat": "horse"}
CLASH = {"rat": "horse", "horse": "rat", "ox": "goat", "goat": "ox", "tiger": "monkey", "monkey": "tiger",
         "rabbit": "rooster", "rooster": "rabbit", "dragon": "dog", "dog": "dragon",
         "snake": "pig", "pig": "snake"}
HARM = {"rat": "goat", "goat": "rat", "ox": "horse", "horse": "ox", "tiger": "snake", "snake": "tiger",
        "rabbit": "dragon", "dragon": "rabbit", "monkey": "pig", "pig": "monkey",
        "rooster": "dog", "dog": "rooster"}
ABY = {a[0]: a for a in ANIMALS}

def animal_score(a, b):
    if a == b:
        return 78, "Same sign — instant recognition, shared blind spots"
    if any(a in t and b in t for t in TRINES):
        return 92, "Same trine (三合) — the classic best-match group"
    if SECRET[a] == b:
        return 90, "Secret friends (六合) — quiet, deep mutual support"
    if CLASH[a] == b:
        return 52, "Direct clash (相冲) — opposite temperaments, most friction"
    if HARM[a] == b:
        return 60, "Harm pairing (相害) — small misunderstandings that compound"
    return 72, "Neutral — no traditional boost or clash; the people decide"

def build_chinese():
    opts = "".join(f'<option value="{a[0]}">{a[2]} {a[1]}</option>' for a in ANIMALS)
    head = "".join(f"<th>{a[2]}<br>{a[1][:3]}</th>" for a in ANIMALS)
    rows = ""
    for a in ANIMALS:
        cells = "".join(f'<td title="{a[1]} and {b[1]}: {animal_score(a[0], b[0])[1]}">{animal_score(a[0], b[0])[0]}</td>' for b in ANIMALS)
        best = max((animal_score(a[0], b[0])[0], b) for b in ANIMALS if b[0] != a[0])
        rows += f'<tr><th>{a[2]} {a[1]}</th>{cells}</tr>'
    cards = ""
    for a in ANIMALS:
        ranked = sorted(((animal_score(a[0], b[0])[0], b) for b in ANIMALS if b[0] != a[0]), key=lambda x: -x[0])
        cards += (f'<div class="card" style="margin:0"><h3>{a[2]} {a[1]}</h3><p class="small">Years: {a[4]}<br>{a[3]}</p>'
                  f'<p>Best matches: <strong>{ranked[0][1][1]}, {ranked[1][1][1]}, {ranked[2][1][1]}</strong><br>'
                  f'Most friction: {ranked[-1][1][1]} ({ranked[-1][0]}/100)</p></div>')
    faqs = [
        ("Which Chinese zodiac signs are most compatible in love?",
         "Traditional Chinese astrology rates two relationships highest: the four trines (三合) — Rat/Dragon/Monkey, Ox/Snake/Rooster, Tiger/Horse/Dog, Rabbit/Goat/Pig — and the six secret-friend pairs (六合), such as Rat–Ox and Tiger–Pig. In our scoring those pairings get 90–92/100. Direct clashes (相冲), like Rat–Horse, score lowest at 52."),
        ("How does the Chinese zodiac compatibility calculator work?",
         "Pick two animal signs (or find yours from your birth year below the calculator) and we score the pair from the traditional relationship tables: same trine 92, secret friends 90, same sign 78, neutral 72, harm pairing 60, direct clash 52. It is deterministic — the same pair always gets the same score."),
        ("What is my Chinese zodiac sign?",
         "It is set by your birth year in the lunar calendar, not January 1. If you were born in January or early February, check whether your birthday fell before Lunar New Year — if so, you belong to the previous animal. The year lists on this page use the common year label; cusp births should verify against that year's Lunar New Year date."),
        ("Is Chinese zodiac compatibility free here?",
         OFFER["free"] + " For a personal deep reading, the one-time Full Report is $6.99 and Pro starts at $9.99/month."),
    ]
    body = f"""<h1>Chinese Zodiac Love Compatibility — Calculator &amp; Chart</h1>
<p class="sub">The four trines, six secret-friend pairs, and six clashes decide Chinese zodiac love compatibility. Pick two animal signs for an instant score, then read the full chart.</p>
<div class="tool"><div class="grid2">
<div><label for="cz-a">Your animal sign</label><select id="cz-a">{opts}</select></div>
<div><label for="cz-b">Their animal sign</label><select id="cz-b">{opts}</select></div></div>
<p><button class="btn" id="cz-go">Calculate Chinese zodiac compatibility — free</button></p>
<div class="result" id="cz-out" aria-live="polite"></div></div>
<script>
var CZ={json.dumps({a[0]: {b[0]: animal_score(a[0], b[0]) for b in ANIMALS} for a in ANIMALS})};
var CZN={json.dumps({a[0]: a[2] + " " + a[1] for a in ANIMALS})};
document.getElementById('cz-b').selectedIndex=4;
document.getElementById('cz-go').addEventListener('click',function(){{
 var a=document.getElementById('cz-a').value,b=document.getElementById('cz-b').value,r=CZ[a][b];
 document.getElementById('cz-out').innerHTML='<p><strong>'+CZN[a]+' + '+CZN[b]+': '+r[0]+'/100</strong></p><p>'+r[1]+'.</p><p>Want the Western view too? Try the <a href="/zodiac-love-compatibility/">zodiac love compatibility</a> ranking, or get the pair deep reading in the <a href="/pricing/">Full Report ($6.99 one-time)</a>.</p>';
}});
</script>
<h2>Chinese zodiac compatibility chart</h2>
<p>Every score comes from the traditional tables — hover a cell for the relationship type. Trine and secret-friend pairings (90+) are the classic love matches; clashes (52) need the most deliberate communication.</p>
<div style="overflow-x:auto"><table class="matrix"><tr><th></th>{head}</tr>{rows}</table></div>
<h2>Best love match for each animal sign</h2>
<div class="grid3">{cards}</div>
<h2>How the relationships work</h2>
<p><strong>Trines (三合)</strong> group signs four years apart that share an element affinity: Rat, Dragon, and Monkey are the Water trine of ambition and strategy; Ox, Snake, and Rooster the Metal trine of discipline; Tiger, Horse, and Dog the Fire trine of idealism; Rabbit, Goat, and Pig the Wood trine of kindness. Partners inside a trine tend to want the same kind of life at the same speed.</p>
<p><strong>Secret friends (六合)</strong> are complementary pairs — Rat with Ox, Tiger with Pig, Rabbit with Dog, Dragon with Rooster, Snake with Monkey, Horse with Goat. Where trines feel like recognition, secret friends feel like support: each supplies what the other quietly lacks.</p>
<p><strong>Clashes (相冲)</strong> sit six years apart — Rat vs Horse, Ox vs Goat, Tiger vs Monkey, Rabbit vs Rooster, Dragon vs Dog, Snake vs Pig. The temperaments point in opposite directions, so attraction can be strong while daily life grinds. <strong>Harm pairs (相害)</strong> are subtler: no open war, just small repeated misunderstandings. Neither is a verdict; both are a map of where a couple should talk explicitly instead of assuming.</p>
<p>Chinese and Western systems read different layers — animal sign from birth year, Sun sign from birth date. Many couples check both: start with the <a href="/zodiac-compatibility/">Western compatibility matrix</a>, then compare <a href="/big-three-calculator/">Big Three</a> placements for the personal layer.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/chinese-zodiac-compatibility/",
         "Chinese Zodiac Love Compatibility Calculator & Chart | RealZodiacTest",
         "Free Chinese zodiac love compatibility calculator and chart: all 12 animal signs scored by trine, secret friend, clash, and harm. Find your best love match instantly.",
         body, 0.95, schema=faq_schema(faqs))

def build_love_hub():
    pairs = []
    for i, a in enumerate(SIGNS):
        for b in SIGNS[i + 1:]:
            sc = score_pair(a["slug"], b["slug"])
            pairs.append((sc["love"], sc["total"], a, b))
    pairs.sort(key=lambda x: (-x[0], -x[1]))
    top_rows = "".join(
        f'<tr><td><a href="/compatibility/{pair_slug(a["slug"], b["slug"])}/">{a["glyph"]} {a["name"]} + {b["glyph"]} {b["name"]}</a></td>'
        f'<td><strong>{love}/100</strong></td><td>{total}/100</td><td>{a["element"]} + {b["element"]}</td></tr>'
        for love, total, a, b in pairs[:15])
    sign_links = "".join(
        f'<li><a href="/what-zodiac-sign-is-{s["slug"]}-compatible-with/">What zodiac sign is {s["name"]} compatible with?</a></li>'
        for s in SIGNS)
    faqs = [
        ("Which zodiac signs have the best love compatibility?",
         f"In our element model the top love sub-scores are {pairs[0][2]['name']} + {pairs[0][3]['name']} ({pairs[0][0]}/100), {pairs[1][2]['name']} + {pairs[1][3]['name']} ({pairs[1][0]}/100), and {pairs[2][2]['name']} + {pairs[2][3]['name']} ({pairs[2][0]}/100). Same-element and Fire–Air / Earth–Water pairs dominate because love scoring weights element harmony, polarity balance, and the angle between the signs."),
        ("Is love compatibility the same as overall compatibility?",
         "No. Love weights attraction chemistry — element harmony and polarity — while the overall score also counts communication, trust, and long-term stability. A pair can spark at 85 for love and still need work on trust; each pair guide shows all four sub-scores."),
        ("What is my sign most compatible with in love?",
         "Use the sign-by-sign guides linked above: each ranks all twelve partners for that sign with best, good, and challenging matches explained. For a personal answer, compare Moon signs too — the Moon governs emotional needs, and two compatible Moons often matter more day to day than two compatible Suns."),
        ("Is the love compatibility test free?",
         OFFER["free"] + " The pair deep reading is in the one-time Full Report ($6.99) and Pro."),
    ]
    body = f"""<h1>Zodiac Love Compatibility — Best Love Matches Ranked</h1>
<p class="sub">Instant love-compatibility scores for any pair, the fifteen highest-scoring love matches in the zodiac, and a guide for every sign.</p>
{compat_widget()}
<h2>Top 15 love matches</h2>
<table><tr><th>Pairing</th><th>Love</th><th>Overall</th><th>Elements</th></tr>{top_rows}</table>
<h2>Who is your sign compatible with?</h2>
<ul>{sign_links}</ul>
<h2>What makes love compatibility work</h2>
<p>Love chemistry in astrology is mostly element language. Fire signs (Aries, Leo, Sagittarius) love through pursuit and play; Earth signs (Taurus, Virgo, Capricorn) through loyalty and the senses; Air signs (Gemini, Libra, Aquarius) through conversation and shared curiosity; Water signs (Cancer, Scorpio, Pisces) through emotional merging. Same-element pairs speak the same language natively. Fire–Air pairs fan each other; Earth–Water pairs nourish each other. Fire–Water and Fire–Earth pairs feel the most translation work — which is friction, not failure.</p>
<p>The love sub-score also weighs polarity (yin/yang balance between the signs) and the angular relationship: trines flow, sextiles cooperate, squares create the tension some couples call passion and others call exhausting, and oppositions attract precisely because each partner carries what the other lacks. For the full picture, read your pair's guide from the <a href="/zodiac-compatibility/">78-pair matrix</a> — love is only one of four sub-scores.</p>
<p>Prefer the Eastern system? Check <a href="/chinese-zodiac-compatibility/">Chinese zodiac love compatibility</a> — trines and secret-friend pairs scored for all 12 animal signs.</p>
<p><a class="btn" href="/pricing/">Get our pair deep reading — Full Report $6.99</a></p>
{method_note()}
{faq_html(faqs)}"""
    page("/zodiac-love-compatibility/",
         "Zodiac Love Compatibility — Best Love Matches Ranked | RealZodiacTest",
         "Free zodiac love compatibility test: instant love scores for any pair, the top 15 love matches ranked, and who each sign is most compatible with in love.",
         body, 0.95, schema=faq_schema(faqs))

def build_what_pages():
    for s in SIGNS:
        ranked = sorted(((score_pair(s["slug"], o["slug"]), o) for o in SIGNS if o["slug"] != s["slug"]),
                        key=lambda x: -x[0]["total"])
        best, second, third = ranked[0], ranked[1], ranked[2]
        challenge = ranked[-2:]
        rows = "".join(
            f'<tr><td><a href="/compatibility/{pair_slug(s["slug"], o["slug"])}/">{s["glyph"]} {s["name"]} + {o["glyph"]} {o["name"]}</a></td>'
            f'<td>{o["element"]}</td><td><strong>{sc["total"]}/100</strong></td><td>{sc["love"]}</td><td>{verdict(sc["total"])}</td></tr>'
            for sc, o in ranked)
        def why(o):
            if o["element"] == s["element"]:
                return f"same {s['element']} element — you speak the same emotional language without translation"
            if {s["element"], o["element"]} in ({"Fire", "Air"}, {"Earth", "Water"}):
                return f"{s['element']} and {o['element']} are complementary elements that feed rather than fight each other"
            return f"{s['element']} meets {o['element']} — different languages, so the attraction runs on contrast and curiosity"
        faqs = [
            (f"What zodiac sign is {s['name']} most compatible with?",
             f"{best[1]['name']} scores highest with {s['name']} in our element model ({best[0]['total']}/100, love {best[0]['love']}), followed by {second[1]['name']} ({second[0]['total']}/100) and {third[1]['name']} ({third[0]['total']}/100). The reason is {why(best[1])}."),
            (f"Who should {s['name']} avoid dating?",
             f"Nobody is forbidden, but {challenge[1][1]['name']} ({challenge[1][0]['total']}/100) and {challenge[0][1]['name']} ({challenge[0][0]['total']}/100) carry the most starting friction with {s['name']} — usually an element clash plus a hard angle. The pair guides explain exactly where it grinds and how couples handle it."),
            (f"Is {s['name']} compatible with another {s['name']}?",
             f"Two {s['name']} partners score {score_pair(s['slug'], s['slug'])['total']}/100: instant recognition and shared values, with the sign's shadow — {s['shadow']} — doubled. See the <a href=\"/compatibility/{s['slug']}-{s['slug']}/\">full {s['name']} + {s['name']} guide</a>."),
            (f"How can {s['name']} check compatibility with a specific person?",
             "Use the calculator at the top of this page for the Sun-sign score, then compare Moon and Rising signs with the <a href=\"/big-three-calculator/\">Big Three calculator</a> — emotional and presentation layers often decide what the Sun signs only suggest."),
        ]
        body = f"""<h1>What Zodiac Sign Is {s['glyph']} {s['name']} Compatible With?</h1>
<p class="sub"><strong>Short answer:</strong> {s['name']} is most compatible with <strong>{best[1]['name']} ({best[0]['total']}/100)</strong>, then {second[1]['name']} ({second[0]['total']}/100) and {third[1]['name']} ({third[0]['total']}/100). Most challenging: {challenge[1][1]['name']} ({challenge[1][0]['total']}/100). Scores below, calculator first.</p>
{compat_widget(s['slug'], best[1]['slug'])}
<p><a class="btn" href="/pricing/">Get our pair deep reading — Full Report $6.99</a> <a class="btn ghost" href="/compatibility/{s['slug']}/">All {s['name']} pairings</a></p>
<h2>{s['name']} compatibility ranking — all 11 partners</h2>
<table><tr><th>Pairing</th><th>Their element</th><th>Overall</th><th>Love</th><th>Verdict</th></tr>{rows}</table>
<h2>Best matches for {s['name']}, and why</h2>
<p><strong>{best[1]['name']} ({best[0]['total']}/100).</strong> {best[1]['name']} is {best[1]['keywords']}, and the pairing works because of {why(best[1])}. {s['name']} brings {s['gift']}; {best[1]['name']} brings {best[1]['gift']}. Love scores {best[0]['love']}/100, trust {best[0]['trust']}/100. Read the <a href="/compatibility/{pair_slug(s['slug'], best[1]['slug'])}/">full {s['name']} + {best[1]['name']} guide</a>.</p>
<p><strong>{second[1]['name']} ({second[0]['total']}/100)</strong> and <strong>{third[1]['name']} ({third[0]['total']}/100)</strong> follow for the same structural reason: {why(second[1])}. {s['name']} needs {s['needs']} — these partners supply it without being asked twice, which is why the long-term sub-scores stay high ({second[0]['long_term']} and {third[0]['long_term']}).</p>
<h2>Good-but-not-effortless matches</h2>
<p>The middle of the table — {ranked[3][1]['name']}, {ranked[4][1]['name']}, {ranked[5][1]['name']} — is where most real couples live. Chemistry is there; the work is translation. {s['name']} {s['love']} A partner who learns that language, instead of waiting for {s['name']} to speak theirs, moves these scores up in practice.</p>
<h2>Challenging matches for {s['name']}</h2>
<p><strong>{challenge[1][1]['name']} ({challenge[1][0]['total']}/100)</strong> and <strong>{challenge[0][1]['name']} ({challenge[0][0]['total']}/100)</strong> ask the most of {s['name']}: {s['name']}'s {s['shadow']} meets {challenge[1][1]['name']}'s {challenge[1][1]['shadow']}. That is starting friction, not a verdict — low-score couples who name the pattern early often outlast easy pairs who never had to negotiate anything. The <a href="/compatibility/{pair_slug(s['slug'], challenge[1][1]['slug'])}/">{s['name']} + {challenge[1][1]['name']} guide</a> lists the specific friction points.</p>
<h2>Beyond the Sun sign</h2>
<p>{s['name']} ({s['dates']}) is a {s['mode']} {s['element']} sign ruled by {s['ruler']}: {s['keywords']}. But two people are never only their Sun signs. Compare Moon signs for emotional fit and Rising signs for daily-life fit with the <a href="/big-three-calculator/">Big Three calculator</a>, check the <a href="/chinese-zodiac-compatibility/">Chinese zodiac</a> layer, or see where {s['name']} thrives in the <a href="/{s['slug']}-city/">best city for {s['name']}</a> guide. The deep reading for your exact pair — love, communication, conflict, advice — is in the <a href="/pricing/">Full Report ($6.99 one-time)</a> and Pro ($9.99/month, $39/year).</p>
{faq_html(faqs)}"""
        page(f"/what-zodiac-sign-is-{s['slug']}-compatible-with/",
             f"What Zodiac Sign Is {s['name']} Compatible With? Best Matches | RealZodiacTest",
             f"{s['name']} is most compatible with {best[1]['name']} ({best[0]['total']}/100), then {second[1]['name']} and {third[1]['name']}. All 11 partners ranked with love scores, best and challenging matches explained.",
             body, 0.9, schema=faq_schema(faqs))

def build_lowkd_pages():
    build_chinese()
    build_love_hub()
    build_what_pages()

def main():
    build_home()
    build_tools()
    build_compat_hub()
    build_chart_pages()
    build_pricing()
    build_sign_hubs()
    build_pairs()
    build_city_pages()
    build_lowkd_pages()
    build_legal()
    build_account_report()
    # 404 (not in sitemap)
    page("/404", "Page Not Found | RealZodiacTest", "This page drifted out of orbit.",
         """<h1>404 — Lost in Space</h1><p class="sub">This page is not in any constellation we know.</p>
<p><a class="btn" href="/">Home</a> <a class="btn ghost" href="/zodiac-compatibility/">Compatibility test</a> <a class="btn ghost" href="/tools/">All calculators</a></p>""",
         0, noindex=True)
    shutil.copy(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html"))
    shutil.rmtree(os.path.join(ROOT, "404"))
    # Remove legacy files replaced by the new structure.
    for legacy in ("realzodiactest.html", "about.html", "contact.html", "start_server.py"):
        p = os.path.join(ROOT, legacy)
        if os.path.exists(p):
            os.remove(p)
    # sitemap
    urls = "".join(
        f"  <url><loc>{BASE}{path}</loc><lastmod>{LASTMOD}</lastmod><priority>{prio:.2f}</priority></url>\n"
        for path, prio in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("# RealZodiacTest\n\nFree zodiac compatibility scores for all 78 sign pairs, a real birth-chart calculator (Astronomy Engine ephemeris, in-browser), Big Three, Chinese zodiac compatibility, and a zodiac city-match quiz. Full Report $6.99 one-time; Pro Monthly $9.99/month; Pro Yearly $39/year. Entertainment only.\n\n## Key pages\n" + "".join(f"- {BASE}{p}\n" for p, _ in PAGES))
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /account/\nDisallow: /report/\n\nSitemap: {BASE}/sitemap.xml\n")
    # redirects: legacy URLs + reverse compatibility pairs
    lines = ["/about /about/ 301", "/contact /contact/ 301",
             "/realzodiactest.html / 301", "/compatibility /zodiac-compatibility/ 301",
             "/compatibility/ /zodiac-compatibility/ 301"]
    for i, a in enumerate(SIGNS):
        for b in SIGNS[i + 1:]:
            lines.append(f"/compatibility/{b['slug']}-{a['slug']}/ /compatibility/{a['slug']}-{b['slug']}/ 301")
            lines.append(f"/compatibility/{b['slug']}-{a['slug']} /compatibility/{a['slug']}-{b['slug']}/ 301")
    with open(os.path.join(ROOT, "_redirects"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    manifest = {
        "name": "RealZodiacTest — Zodiac Compatibility & Birth Chart",
        "short_name": "RealZodiacTest",
        "description": "Free zodiac compatibility test, birth chart calculator, Big Three, and zodiac city match. Full Report $6.99 one-time; Pro Monthly $9.99/month; Pro Yearly $39/year.",
        "start_url": "/", "display": "standalone",
        "background_color": "#050914", "theme_color": "#050914",
        "icons": [{"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
                  {"src": "/favicon.png", "sizes": "32x32", "type": "image/png"}],
    }
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"generated {len(PAGES)} sitemap pages")

if __name__ == "__main__":
    main()
