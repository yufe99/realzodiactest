#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RealZodiacTest static generator: 134 sitemap pages.
Template + structured data (content.py, score.py, city-quiz-data.json)
-> static HTML in this directory. Never hand-edit generated pages;
edit the template/data and re-run. Deploy from this directory so
functions/ is packaged: wrangler pages deploy . --project-name zodiac-test
"""
import html, json, os, shutil
from content import (SIGNS, BY_SLUG, ELEMENT_PAIRS, MODE_PAIRS, RULER_MEANING,
                    ZODIAC_COMPATIBILITY_BODY)
from score import score_pair, pair_slug, verdict

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://realzodiactest.com"
GA4 = "G-7CVX1D4PLB"
CLARITY = "zk6jgonxhs"
LASTMOD = "2026-12-30"
HELLO = "hello@realzodiactest.com"
CITY = json.load(open(os.path.join(ROOT, "city-quiz-data.json"), encoding="utf-8"))

# Canonical offer — keep byte-identical meaning everywhere (Waffo audit).
OFFER = {
    "free": "Free: unlimited compatibility scores with brief readings, your Big Three and full birth-chart placements, the city quiz with your #3 match revealed free (Top 3 total; #1 best match and #2 locked), and the Sun-sign daily horoscope. No sign-up needed.",
    "report": "Full Report $6.99 one-time: one complete report with the compatibility deep reading, birth-chart deep reading, and your city Top 3 with six-dimension breakdown. No subscription, no auto-renewal; viewable permanently by report link or account.",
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
<div><h3>Compatibility</h3><a href="/zodiac-compatibility/">Zodiac compatibility test</a><a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a><a href="/zodiac-love-compatibility/">Zodiac love compatibility</a><a href="/chinese-zodiac-compatibility/">Chinese zodiac compatibility</a>{compat}</div>
<div><h3>Calculators</h3><a href="/tools/">All astrology calculators</a><a href="/birth-chart-calculator/">Birth chart calculator</a><a href="/big-three-calculator/">Big Three calculator</a><a href="/rising-sign-calculator/">Rising sign calculator</a><a href="/moon-sign-calculator/">Moon sign calculator</a><a href="/zodiac-sign-calculator/">Zodiac sign calculator</a><a href="/real-zodiac-test/">Real zodiac test</a><a href="/daily-horoscope/">Daily horoscope</a><a href="https://humandesignchart.online/2027-arcana-calculator/">2027 arcana calculator (sister site)</a><a href="https://humandesignchart.online/matrix-of-destiny-calculator/">Matrix of Destiny chart</a></div>
<div><h3>City Match</h3><a href="/zodiac-city-match/">Cosmic City Match quiz</a><a href="/best-cities-for-fire-signs/">Best cities for fire signs</a><a href="/best-cities-for-earth-signs/">Best cities for earth signs</a><a href="/best-cities-for-air-signs/">Best cities for air signs</a><a href="/best-cities-for-water-signs/">Best cities for water signs</a><a href="/zodiac-signs-perfect-us-cities-ranked/">Every sign's perfect US city, ranked</a><a href="/zodiac-relocation-guide/">Zodiac relocation guide</a><a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a>{cities}</div>
<div><h3>Signs</h3>{''.join(f'<a href="/compatibility/{s["slug"]}-{s["slug"]}/">{s["glyph"]} {s["name"]} ({s["dates"]})</a>' for s in SIGNS)}</div>
<div><h3>Company</h3><a href="/pricing/">Pricing</a><a href="/about/">About &amp; method</a><a href="/contact/">Contact</a><a href="/terms/">Terms of Service</a><a href="/privacy/">Privacy Policy</a><a href="/refund-policy/">Refund Policy</a><a href="/affiliate-disclosure/">Affiliate Disclosure</a><a href="mailto:{HELLO}">{HELLO}</a></div>
</div></section>"""

LANG_ORDER = ["en", "es", "pt", "de", "fr", "it", "nl", "pl"]
HREFLANG = {"en": "en", "es": "es", "pt": "pt-BR", "de": "de", "fr": "fr", "it": "it", "nl": "nl", "pl": "pl"}
ALT_EN = {"home": "/", "pricing": "/pricing/", "compat": "/zodiac-compatibility/",
          "city": "/zodiac-city-match/", "guide": "/tools/"}
def alt_path(lang, key):
    if lang == "en":
        return ALT_EN[key]
    return f"/{lang}/" if key == "home" else f"/{lang}/{key}/"
def lang_switch(lang, key):
    items = []
    for l in LANG_ORDER:
        href = alt_path(l, key or "home")
        items.append(f"<b>{l.upper()}</b>" if l == lang else f'<a href="{href}">{l.upper()}</a>')
    return '<span class="lang-switch">' + " ".join(items) + "</span>"

PROMO_2027={
 "en":("✦ Free: Your 2027 Arcana — see what the year holds →","Close"),
 "es":("✦ Gratis: Tu arcano de 2027 — descubre qué te depara el año →","Cerrar"),
 "pt":("✦ Grátis: Seu arcano de 2027 — veja o que o ano reserva →","Fechar"),
 "de":("✦ Kostenlos: Dein Arkana für 2027 — sieh, was das Jahr bringt →","Schließen"),
 "fr":("✦ Gratuit : votre arcane 2027 — découvrez ce que l'année vous réserve →","Fermer"),
 "it":("✦ Gratis: il tuo arcano del 2027 — scopri cosa ti riserva l'anno →","Chiudi"),
 "nl":("✦ Gratis: jouw arcana voor 2027 — ontdek wat het jaar brengt →","Sluiten"),
 "pl":("✦ Za darmo: Twoje arkanum na 2027 rok — zobacz, co przyniesie ten rok →","Zamknij"),
}
def promo_bar(path,lang):
    if path not in ("/","/es/","/pt/","/de/","/fr/","/it/","/nl/","/pl/"): return ""
    text,close=PROMO_2027.get(lang,PROMO_2027["en"])
    href={"es":"https://humandesignchart.online/es/calculadora-de-arcanos/",
          "pt":"https://humandesignchart.online/pt/calculadora-de-arcanos/"}.get(lang,"https://humandesignchart.online/2027-arcana-calculator/")
    return (f'<div class="promo-bar" id="promo-2027"><a href="{href}">{text}</a>'
      f'<button type="button" class="promo-close" aria-label="{close}">×</button></div>'
      "<script>(function(){var b=document.getElementById('promo-2027');try{if(localStorage.getItem('promo2027closed')){b.remove();return}}catch(e){}"
      "b.querySelector('.promo-close').onclick=function(){try{localStorage.setItem('promo2027closed','1')}catch(e){}b.remove()}})();</script>")
def page(path, title, desc, body, priority=0.8, noindex=False, schema=None, scripts=("app",), canonical=None,
         lang="en", alt_key=None, nav=None, i18n_js=""):
    url = canonical or (BASE + path)
    robots = "noindex, follow" if noindex else "index, follow"
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>"
    script_tags = "".join(f'<script src="/assets/{s}.js?v=20261230top3" defer></script>' for s in scripts)
    alt_tags = ""
    if alt_key:
        alt_tags = "".join(
            f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{BASE}{alt_path(l, alt_key)}">'
            for l in LANG_ORDER)
        alt_tags += f'<link rel="alternate" hreflang="x-default" href="{BASE}{ALT_EN[alt_key]}">'
    nav = nav or {}
    nav_compat = nav.get("compat", ("Compatibility", "/zodiac-compatibility/"))
    nav_chart = nav.get("chart", ("Birth Chart", "/birth-chart-calculator/"))
    nav_city = nav.get("city", ("City Match", "/zodiac-city-match/"))
    nav_pricing = nav.get("pricing", ("Pricing", "/pricing/"))
    home_href = "/" if lang == "en" else f"/{lang}/"
    doc = f"""<!DOCTYPE html>
<html lang="{HREFLANG[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">{alt_tags}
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
<link rel="stylesheet" href="/assets/style.css?v=20261229promo">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4}');</script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","{CLARITY}");</script>
{ld}
</head>
<body>
<canvas id="stars" aria-hidden="true"></canvas>
{promo_bar(path,lang)}<header class="site"><div class="nav">
<a class="logo" href="{home_href}">✦ Real<span>ZodiacTest</span></a>
<nav class="main" aria-label="Main">
<a href="{nav_compat[1]}">{nav_compat[0]}</a>
<a href="{nav_chart[1]}">{nav_chart[0]}</a>
<a href="{nav_city[1]}">{nav_city[0]}</a>
</nav>
<div class="nav-right">{lang_switch(lang, alt_key)}<a class="pricing" href="{nav_pricing[1]}">{nav_pricing[0]}</a><span id="accountSlot"></span></div>
</div></header>
<main class="wrap">
{body}
</main>
{hub()}
<footer class="site"><div class="wrap">
<p>© 2026 RealZodiacTest · <a href="mailto:{HELLO}">{HELLO}</a> · <a href="/terms/">Terms</a> · <a href="/privacy/">Privacy</a> · <a href="/refund-policy/">Refunds</a> · <a href="/affiliate-disclosure/">Affiliate Disclosure</a></p>
<p>RealZodiacTest is for entertainment. Compatibility scores use a traditional element model; birth charts use a real astronomical ephemeris (Astronomy Engine, MIT) with whole-sign houses. Nothing here is medical, financial, or relationship advice, and no prediction is guaranteed.</p>
</div></footer>
{i18n_js}{script_tags}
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

def graph_schema(*items):
    return {"@context":"https://schema.org","@graph":list(items)}
def howto_schema(name,desc,steps,url):
    return {"@type":"HowTo","name":name,"description":desc,"url":BASE+url,
      "step":[{"@type":"HowToStep","position":i+1,"name":s[0],"text":s[1]} for i,s in enumerate(steps)]}
def article_schema(title,desc,url):
    return {"@type":"Article","headline":title,"description":desc,"url":BASE+url,
      "dateModified":LASTMOD,"author":{"@type":"Organization","name":"RealZodiacTest"},
      "publisher":{"@type":"Organization","name":"RealZodiacTest","url":BASE+"/"}}
def itemlist_schema(name,items,url):
    return {"@type":"ItemList","name":name,"url":BASE+url,"itemListElement":[
      {"@type":"ListItem","position":i+1,"name":n} for i,n in enumerate(items)]}

def faq_html(faqs, heading="Frequently asked questions"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    return f'<section class="faq"><h2>{esc(heading)}</h2>{items}</section>'

def compat_widget(a="leo", b="aries", labels=None):
    labels = labels or {}
    return f"""<div class="tool" data-compat data-a="{a}" data-b="{b}">
<div class="grid2">
<div><label for="sign-a-{a}-{b}">{labels.get("your_sign", "Your sign")}</label><select id="sign-a-{a}-{b}" data-sign-a></select></div>
<div><label for="sign-b-{a}-{b}">{labels.get("their_sign", "Their sign")}</label><select id="sign-b-{a}-{b}" data-sign-b></select></div>
</div>
<p><button class="btn" data-compat-go>{labels.get("calc_btn", "Calculate compatibility — free")}</button></p>
<div class="result" data-compat-out aria-live="polite"></div>
</div>"""

def chart_form(kind, need_time=True, need_place=True, cta="Calculate — free"):
    time_field = f'<div><label>Birth time{" (exact, if you know it)" if kind in ("bigthree","birth","sunmoonrising") else ""}</label><input type="time" data-birth-time></div>' if need_time else ""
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
<ul><li>Unlimited compatibility scores + brief readings</li><li>Big Three + full birth-chart placements</li><li>City quiz — your #3 match revealed free (#1/#2 locked)</li><li>Sun-sign daily horoscope</li><li>No sign-up needed</li></ul>
<button class="btn ghost" data-plan="free">Start free</button></div>
<div class="price-card"><h3>Full Report</h3><div class="price">$6.99<small> one-time</small></div>
<ul><li>Compatibility deep reading for your pair</li><li>Birth-chart deep reading</li><li>City Top 3 with six-dimension breakdown</li><li>Permanent report link, no subscription</li><li>Claim into your account after signing in</li></ul>
<button class="btn" data-plan="report">Get the Full Report — $6.99</button></div>
<div class="price-card"><h3>Pro Monthly</h3><div class="price">$9.99<small>/month</small></div>
<ul><li>30 compatibility deep readings/month</li><li>3 birth-chart archives</li><li>3 full city reports/month (Top 3 + breakdown)</li><li>Personalised daily horoscope</li><li>Save 10 reports</li></ul>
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
         "Take the <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a>: your sign plus 18 lifestyle questions, matched against 30 US cities across pace, outdoors, career, culture, budget, and values. Your #3 city and match score are free; your #1 best match and #2 runner-up are in the Full Report ($6.99 one-time) or Pro."),
        ("Is RealZodiacTest free?",
         OFFER["free"] + " " + OFFER["report"] + " " + OFFER["monthly"] + " " + OFFER["yearly"]),
    ]
    top_pairs = [("leo", "aries"), ("taurus", "pisces"), ("gemini", "libra"), ("cancer", "scorpio"),
                 ("sagittarius", "leo"), ("virgo", "capricorn"), ("aries", "sagittarius"), ("libra", "aquarius")]
    pair_links = "".join(
        f'<li><a href="/compatibility/{pair_slug(a,b)}/">{BY_SLUG[a]["glyph"]} {BY_SLUG[a]["name"]} and {BY_SLUG[b]["glyph"]} {BY_SLUG[b]["name"]} compatibility</a> — {score_pair(a,b)["total"]}/100</li>'
        for a, b in top_pairs)
    sign_cards = "".join(
        f'<div class="card" style="margin:0;text-align:center"><div style="font-size:40px;color:var(--wine2)">{s["glyph"]}</div>'
        f'<div class="serif" style="font-size:24px">{s["name"]}</div><div class="small">{s["dates"]}<br>{s["element"]} · {s["mode"]}</div>'
        f'<p class="small"><a href="/compatibility/{s["slug"]}/">Compatibility</a> · <a href="/{s["slug"]}-city/">Best city</a></p></div>'
        for s in SIGNS)
    body = f"""<section class="hero"><div><h1>Which US City Matches Your Zodiac?</h1>
<p class="sub">Your sign plus 18 lifestyle questions, matched against 30 American cities — then stay for the compatibility test: pick your sign and theirs for an instant score with love, communication, trust, and long-term breakdowns, computed the same way every time.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the free city match quiz →</a></p>
<p class="sub" style="font-size:16px">Free city match quiz · No sign-up · Instant results</p>
<ul class="hero-points"><li>Your #3 city free — #1 best match locked</li><li>All 78 sign pairs</li><li>Real ephemeris birth charts</li></ul></div>
<div>{compat_widget()}</div></section>
<h2>More than a Sun sign: your Big Three</h2>
<p>Compatibility between Sun signs is the headline, but your Moon sign decides what you need emotionally and your Rising sign decides how you meet the world. Calculate all three from your real birth moment — true ephemeris, in your browser, nothing uploaded. New to the trio? Start with the <a href="/sun-moon-rising-calculator/">Sun Moon Rising calculator</a>, which explains what each of the three actually does; the Big Three page adds the chart wheel, placements, and aspects.</p>
<p><a class="btn" href="/big-three-calculator/">Calculate my Big Three — free</a> <a class="btn ghost" href="/birth-chart-calculator/">Full birth chart</a></p>
<h2>Which city was made for your sign?</h2>
<p>Our Cosmic City Match blends your sign's traits with 18 lifestyle questions and ranks 30 American cities for you into a Top 3. Your #3 match is free; #1 and #2 stay locked.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the city quiz — free</a></p>
<p>Browse by element: <a href="/best-cities-for-fire-signs/">best cities for fire signs</a> · <a href="/best-cities-for-earth-signs/">earth signs</a> · <a href="/best-cities-for-air-signs/">air signs</a> · <a href="/best-cities-for-water-signs/">water signs</a> — or see <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city, ranked</a> and our <a href="/zodiac-relocation-guide/">zodiac relocation guide</a>.</p>
<h2>Popular compatibility pairings</h2>
<ul>{pair_links}</ul>
<p>Or browse the full <a href="/zodiac-compatibility/">78-pair compatibility matrix</a> — every combination of the twelve signs, scored and explained.</p>
<h2>The twelve signs</h2>
<div class="grid3">{sign_cards}</div>
<h2>Love compatibility, sign by sign</h2>
<p>Asking who your sign actually matches with? Start with <a href="/zodiac-love-compatibility/">zodiac love compatibility</a> for the highest-scoring love pairings, or go sign by sign: {''.join(f'<a href="/what-zodiac-sign-is-{x["slug"]}-compatible-with/">What is {x["name"]} compatible with?</a> · ' for x in SIGNS)}</p>
<p>Prefer the Eastern system? Our <a href="/chinese-zodiac-compatibility/">Chinese zodiac compatibility</a> chart scores all 12 animal signs by trine, secret-friend, clash, and harm relationships.</p>
<h2>Your 2027 arcana: the year ahead, by birth date</h2>
<p>Signs describe who you are; your year arcana describes what 2027 asks of you. On our sister site, the free <a href="https://humandesignchart.online/2027-arcana-calculator/">2027 arcana calculator</a> turns your birth date into your personal 2027 theme (2027 is an 11, Strength, year for everyone) with a month-by-month preview — free, no sign-up, same as our calculators. Want the whole map? The <a href="https://humandesignchart.online/matrix-of-destiny-calculator/">Matrix of Destiny chart</a> adds heart, money line and karmic tail, and the <a href="https://humandesignchart.online/arcana-calculator/">arcana calculator</a> shows your personal, talent and center arcanas. Calculations there are free too; only the deep written reports cost.</p>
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
         body, 1.0, schema=schema, alt_key="home")

def build_tools():
    tools = [
        ("/zodiac-compatibility/", "Zodiac Compatibility Test", "Score any of the 78 sign pairs — love, communication, trust, long-term."),
        ("/ascendant-compatibility-calculator/", "Ascendant Compatibility Calculator", "Score two Rising signs for first-impression, daily-rhythm, and social fit."),
        ("/birth-chart-calculator/", "Birth Chart Calculator", "Your full natal chart: planet placements, whole-sign houses, aspects, chart wheel."),
        ("/big-three-calculator/", "Big Three Calculator", "Sun, Moon, and Rising signs from your exact birth moment."),
        ("/sun-moon-rising-calculator/", "Sun Moon Rising Calculator", "Your Sun, Moon, and Rising signs — and what each one actually does, with all 12 Rising signs described as people meet them."),
        ("/rising-sign-calculator/", "Rising Sign Calculator", "Your Ascendant and Midheaven — needs birth time and place."),
        ("/moon-sign-calculator/", "Moon Sign Calculator", "Your Moon sign and degree — the Moon changes sign every 2.5 days."),
        ("/zodiac-sign-calculator/", "Zodiac Sign Calculator", "Your true Sun sign from the Sun's real longitude, cusp days included."),
        ("/real-zodiac-test/", "Real Zodiac Test", "Tropical vs sidereal, Ophiuchus, and what your 'real' sign actually is."),
        ("/daily-horoscope/", "Daily Horoscope", "Today's Sun and Moon read against your sign — personalised edition for Pro."),
        ("/zodiac-city-match/", "Cosmic City Match", "18 questions + your sign = your best-matching American city."),
        ("/zodiac-love-compatibility/", "Zodiac Love Compatibility", "The highest-scoring love pairings, ranked — plus who each sign matches with."),
        ("/chinese-zodiac-compatibility/", "Chinese Zodiac Compatibility", "12 animal signs scored by trine, secret friend, clash, and harm — with calculator."),
        ("https://humandesignchart.online/2027-arcana-calculator/", "2027 Arcana Calculator", "Your personal 2027 year arcana from your birth date — free on our sister site, with month-by-month preview."),
        ("https://humandesignchart.online/matrix-of-destiny-calculator/", "Matrix of Destiny Chart", "Full free matrix chart: center, heart, money line and karmic tail from your birth date."),
    ]
    cards = "".join(f'<div class="card" style="margin:0"><h3><a href="{u}">{t}</a></h3><p>{d}</p></div>' for u, t, d in tools)
    body = f"""<h1>Astrology Calculators &amp; Tools</h1>
<p class="sub">Every tool is free to calculate. Birth charts use a real ephemeris in your browser; compatibility uses a transparent element model.</p>
<div class="grid3">{cards}</div>
{method_note()}"""
    schema = {"@context": "https://schema.org", "@type": "ItemList",
              "name": "Astrology Calculators & Tools",
              "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t,
                                   "url": u if u.startswith("http") else BASE + u}
                                  for i, (u, t, d) in enumerate(tools)]}
    page("/tools/", "Astrology Calculators — Compatibility, Birth Chart, Big Three | RealZodiacTest",
         "Free astrology calculators: zodiac compatibility, birth chart, Big Three, rising sign, moon sign, zodiac sign, daily horoscope, and city match.",
         body, 0.9, schema=schema, alt_key="guide")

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
    body = f"""{ZODIAC_COMPATIBILITY_BODY}
{compat_widget()}
<h2>The compatibility matrix</h2>
<p>Every cell is a real page: scores, element and mode dynamics, ruling planets, strengths, friction points, and advice for that exact pair.</p>
<div style="overflow-x:auto"><table class="matrix"><tr><th></th>{head}</tr>{rows}</table></div>
<h2>How the scoring works</h2>
<p>Traditional astrology groups the signs by <strong>element</strong> (Fire, Earth, Air, Water) and <strong>mode</strong> (Cardinal, Fixed, Mutable). Same-element pairs understand each other's basic language; Fire feeds on Air and Earth is nourished by Water; Fire–Water and Fire–Earth pairs feel the most elemental friction. On top of that we weigh the two signs' <strong>ruling planets</strong> (Venus–Mars and Sun–Moon pairings, for example, have an old reputation for attraction), <strong>polarity</strong> balance, and the <strong>angle</strong> between the signs — trines (120°) flow, squares (90°) grind, oppositions (180°) attract and argue in equal measure.</p>
<p>The result is a score from the low 50s to the mid 80s. No pair is hopeless and none is effortless; the number tells you where the work will be. For a personal reading, your Moon and Rising signs matter as much as the Sun — calculate your <a href="/big-three-calculator/">Big Three</a>, then compare Rising signs with the <a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a>.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/zodiac-compatibility/", "Zodiac Compatibility Test — All 78 Pairs Scored | RealZodiacTest",
         "Free zodiac compatibility test: instant scores for all 78 sign pairs with love, communication, trust and long-term breakdowns, plus a detailed guide for every pair.",
         body, 0.95, schema=faq_schema(faqs), alt_key="compat")

    body = f"""<h1>Zodiac Compatibility Test — All 78 Sign Pairs Scored</h1>
<p class="sub">Choose two signs for an instant score with love, communication, trust, and long-term breakdowns — then read the full guide for your pair.</p>
<p class="small">Use the editable <a href="/zodiac-compatibility/">zodiac compatibility test</a> below: select two signs, calculate, and read the four breakdowns below the tool.</p>
{compat_widget()}
<h2>How to run a compatibility test: pick two signs, get a score</h2>
<p>The quickest way to use this <strong>compatibility test zodiac</strong> guide is to start with the editable tool above. Choose one sign in the first menu and the other sign in the second menu, then press <em>Calculate compatibility — free</em>. The result is deterministic: the same two signs always receive the same overall score and the same love, communication, trust, and long-term breakdowns. There is no random result to interpret and no birth date is required for this Sun-sign test.</p>
<p>Before you calculate, decide which signs you are testing. If you know both people's Sun signs, enter those directly. If you are unsure of one date-range boundary, use the <a href="/zodiac-sign-calculator/">zodiac sign calculator</a> first; it computes the Sun's true position rather than relying on a fixed date table. It is also useful to write down what you hope the result will show. A compatibility reading is more informative when you can compare the tool's output with what you already know about the relationship instead of treating a number as a surprise verdict.</p>
<p>Two common mistakes are easy to avoid. First, do not confuse the Sun-sign result with a full natal-chart reading. This tool compares the symbolic traits of two Sun signs; it does not calculate your Moon, Rising sign, Venus, Mars, houses, or aspects. Second, do not reverse the order and expect a different total. Aries plus Leo and Leo plus Aries describe the same pairing in this model. Once you have a result, use the score bands and the Aries + Leo example below to understand what the total actually says.</p>
<h2>Worked example: Aries + Leo = 83</h2>
<p>Take a real worked example from the tool: enter <strong>Aries</strong> and <strong>Leo</strong>, calculate, and the overall result is <strong>83/100</strong>. This is a strong score, but the number is only the first layer of understanding. The transparent model weighs element harmony at 40%, mode at 20%, ruling planets at 20%, yin/yang polarity at 10%, and the angle between the signs at 10%. Here is the complete arithmetic rather than a vague description.</p>
<p><strong>Element: 92/100, contributing 36.8 points.</strong> Aries and Leo are both Fire signs. Their element score is 92, and 92 multiplied by 40% gives 36.8. They understand the same basic emotional language: initiative, vitality, courage, and a preference for direct experience. The shared risk is that two Fire signs can burn the same oxygen. Competition may feel like flirting, but unresolved rivalry becomes conflict, and shared enthusiasm can outrun practical follow-through.</p>
<p><strong>Mode: 50/100, contributing 10 points.</strong> Aries is Cardinal, so it starts; Leo is Fixed, so it sustains. Cardinal plus Fixed has a score of 50, and 50 multiplied by 20% gives 10. This is the most important constructive tension in the example. Aries moves first and may expect Leo to follow. Leo can hold its ground, make the plan durable, and insist that Aries stay involved after the initial spark. Aries must make room for consolidation; Leo must make room for initiative. If neither partner asks, both will interpret the other's tempo as resistance.</p>
<p><strong>Ruling planets: 88/100, contributing 17.6 points.</strong> Aries is ruled by Mars, the planet of drive and desire; Leo is ruled by the Sun, the planet of identity and vitality. This Mars–Sun ruler pairing scores 88, and 88 multiplied by 20% gives 17.6. Mars and Sun support direct action, courage, self-belief, and visible initiative. They can admire each other's confidence and sexual energy, although Leo wants the spotlight to remain warm and reciprocal while Aries can be more focused on the next challenge than on ceremonial appreciation.</p>
<p><strong>Polarity: 84/100, contributing 8.4 points.</strong> Fire is yang and Aries is the first Fire sign, while Leo is the second; the model gives this pair opposite polarity balance and a score of 84. Eighty-four multiplied by 10% gives 8.4. This supports attraction and complementary initiative: one partner starts and the other can shine, lead, nurture, or celebrate. Polarity is a model value, not a claim that one gender suits another sign.</p>
<p><strong>Sign angle: 70/100, contributing 7 points.</strong> Aries and Leo are three sign positions apart, or 90° around the zodiac wheel: a square. The square is the friction-and-growth angle, and this model assigns it 70. Seventy multiplied by 10% gives 7. The square explains why 83 does not mean effortless compatibility. These signs can prod each other into action, but they can also compete, interrupt, or mistake persistence for rigidity. The useful response is explicit agreements about pace, attention, and who takes the lead.</p>
<p>Adding the five contributions gives <strong>36.8 + 10 + 17.6 + 8.4 + 7 = 83</strong>. The tool also re-weights the same ingredients into love, communication, trust, and long-term scores, so the answer appears directly beneath the controls. Use the <a href="/compatibility/aries-leo/">full Aries and Leo compatibility guide</a> for the relationship's strengths, friction points, and advice, and repeat the editable <a href="/zodiac-compatibility/">zodiac sign compatibility test</a> with your own pair.</p>
<h2>Reading the score: what 75+, 60–75 and under 60 mean</h2>
<p>A <strong>75+ score</strong> describes a strong match with real staying power in this model. It does not mean there is no work; it means the baseline ingredients are favorable enough that most differences can become complementary rather than destructive. Aries + Leo at 83 illustrates this band: same-element Fire energy, complementary rulers, and supportive polarity outweigh the slower mode and square-angle friction. Couples in this range still need ordinary relationship skills — listening, repair, shared plans, and attention — but the signs usually supply energy, attraction, or values in more than one area.</p>
<p>A score from <strong>60–75</strong> describes a workable match that rewards effort. It may include clear chemistry, but one or two dimensions ask for repeated translation. A Cardinal and Mutable pairing, for example, can be pleasant and flexible while leaving important decisions unstated; an Air and Earth pairing can balance vision and execution while disagreeing about pace. Read the four sub-scores before treating the total as the whole story. A high love score with a lower trust score points toward attraction that needs consistent follow-through. A lower communication score calls for plain language and fewer assumptions. The overall band says “capacity for a good relationship,” not “automatic success.”</p>
<p>A score <strong>under 60</strong> means the pair faces more starting friction in this sign-based model. It may involve a difficult element combination, mismatched modes, competing polarities, or a demanding sign angle. Treat this as a map of where translation work will be required, not as a prophecy of breakup. Strong relationships can form across any sign combination when both people understand the pattern, negotiate expectations, and repeatedly repair small breaches. Lower scores may even force useful conversations that easy matches postpone. The useful question is never only “Can this work?” but “What specific habit must each person bring, and are both willing to practise it?”</p>
<p>For a complete personal reading, do not stop at the Sun-sign headline. Compare Moon signs for emotional needs and Rising signs for daily presentation and routine. The <a href="/big-three-calculator/">Big Three calculator</a> provides all three from your exact birth date, time, and place, while the <a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a> compares two Rising signs. Use the pair guide to turn a number into specific behaviours: who starts, who follows through, how conflict is triggered, and what makes each partner feel safe.</p>
<h2>Why the Sun sign is only the headline: add Moon and Rising</h2>
<p>A Sun sign describes identity, confidence, and the role you are trying to embody. It is the familiar headline because it changes only about once a month, but it is too broad to explain why two people with the same sign can behave so differently. The <strong>Moon sign</strong> describes emotional needs, instinctive reactions, and what helps you feel safe at home. A Leo Sun might seek admiration while a Taurus Moon needs calm and physical security; a Leo Sun with a Gemini Moon may need to talk out feelings, while a Leo Sun with a Scorpio Moon may need privacy and emotional truth. Moon compatibility often shows up in whether ordinary evenings feel restorative or demanding.</p>
<p>The <strong>Rising sign</strong>, or Ascendant, is the sign on the eastern horizon at your birth. It describes your default approach, appearance, first impressions, and how you begin situations. It also sets the chart's houses, so it changes the context in which the rest of the chart is read. Two Leos may share ambition and warmth, yet a Taurus Rising may meet the world calmly while a Aquarius Rising meets it experimentally. Their Sun signs may match, but their daily rhythms can still differ.</p>
<p>This is why a <strong>zodiac sign compatibility test</strong> is a starting point rather than a final verdict. A Sun-sign score answers “What do these two public identities bring to the same table?” Moon signs answer “What do these people need in order to feel emotionally safe?” Rising signs answer “How do these people enter rooms, handle first impressions, and structure daily life?” For a more exact comparison, calculate both people's Big Three with the <a href="/big-three-calculator/">Big Three calculator</a>, then compare their Moon and Rising placements. A full natal chart also brings in Venus for love, Mars for desire and conflict, Mercury for communication, and planetary aspects. None of those layers invalidates the Sun result; they explain why real chemistry can be richer or more complicated than any sign pair alone.</p>
<h2>Frequently asked questions about the test</h2>
<p>Can a compatibility test zodiac result predict whether two people will stay together? No. The score is a deterministic interpretation of sign traits in an entertainment model, not a forecast of another person's choices. It can give you a shared vocabulary for expected friction and strengths, but communication, habits, circumstances, and mutual effort determine the relationship.</p>
<p>Do I need birth dates for the zodiac compatibility test? You need each person's Sun sign, which you can usually identify from a birth date. Use the <a href="/zodiac-sign-calculator/">zodiac sign calculator</a> if you were born near a cusp. The Moon and Rising require more precise birth information and should be checked with the <a href="/big-three-calculator/">Big Three calculator</a>.</p>
<p>Why is Aries + Leo exactly 83 rather than simply “good”? The result is reproducible because every input has a stated weight and value. For Aries + Leo, element 92 contributes 36.8, mode 50 contributes 10, rulers 88 contributes 17.6, polarity 84 contributes 8.4, and the square sign angle 70 contributes 7. Those contributions total 83. Change a sign or the model and the result changes; enter the same pair again and it does not.</p>
<p>Is a 60–75 score bad for marriage or a long-term relationship? No. It indicates a workable but effortful dynamic. A high total does not guarantee compatibility, and a lower total does not rule out a lasting relationship. What matters is whether both partners understand the score's strengths, name its blind spots, and translate differences into agreements.</p>
<p>Should I use the tool on mobile or desktop? Yes. The editable controls are designed to remain visible and usable on a small screen as well as a desktop, and the answer appears below the controls. Select the two signs, calculate, and read the love, communication, trust, and long-term results without navigating away.</p>
<p>Can I compare a pair other than Aries and Leo? Absolutely. The <a href="/zodiac-compatibility/">zodiac compatibility test</a> supports all twelve signs, including every same-sign and mixed-sign pairing. The matrix below also links to a detailed guide for each pair.</p>
<h2>The compatibility matrix</h2>
<p>Every cell is a real page: scores, element and mode dynamics, ruling planets, strengths, friction points, and advice for that exact pair.</p>
<div style="overflow-x:auto"><table class="matrix"><tr><th></th>{head}</tr>{rows}</table></div>
<h2>How the scoring works</h2>
<p>Traditional astrology groups the signs by <strong>element</strong> (Fire, Earth, Air, Water) and <strong>mode</strong> (Cardinal, Fixed, Mutable). Same-element pairs understand each other's basic language; Fire feeds on Air and Earth is nourished by Water; Fire–Water and Fire–Earth pairs feel the most elemental friction. On top of that we weigh the two signs' <strong>ruling planets</strong> (Venus–Mars and Sun–Moon pairings, for example, have an old reputation for attraction), <strong>polarity</strong> balance, and the <strong>angle</strong> between the signs — trines (120°) flow, squares (90°) grind, oppositions (180°) attract and argue in equal measure.</p>
<p>The result is a score from the low 50s to the mid 80s. No pair is hopeless and none is effortless; the number tells you where the work will be. For a personal reading, your Moon and Rising signs matter as much as the Sun — calculate your <a href="/big-three-calculator/">Big Three</a>, then compare Rising signs with the <a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a>.</p>
{method_note()}
{faq_html(faqs)}"""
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
<p>Your Big Three (Sun, Moon, Rising) with degrees and plain-English readings; every planet's sign, degree, element, and whole-sign house; the chart wheel; and your major aspects (conjunction, sextile, square, trine, opposition) with orbs. Calculation is never paywalled — that is the industry standard and ours. If you only want the trio itself and what each sign is for, the <a href="/sun-moon-rising-calculator/">Sun Moon Rising calculator</a> is the lighter page; come back here when you want the rest of the chart.</p>
<p>The <strong>deep reading</strong> — planet-by-planet interpretation, Big Three combination, and what to do with it — is included in Pro (Monthly $9.99/month with 3 chart archives, Yearly $39/year with 10) and in the one-time Full Report ($6.99), which also includes your compatibility deep reading and city Top 3.</p>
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
<p>Want the whole picture? The <a href="/birth-chart-calculator/">birth chart calculator</a> adds Mercury through Pluto, houses, and aspects. Curious about one piece at a time? Try the <a href="/rising-sign-calculator/">rising sign calculator</a> or <a href="/moon-sign-calculator/">moon sign calculator</a>. And if the three signs themselves are still fuzzy — what the Sun does versus the Moon versus the Rising — the <a href="/sun-moon-rising-calculator/">Sun Moon Rising calculator</a> walks through each role with real-life examples and all twelve Rising signs described the way strangers actually meet them.</p>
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
         "Your sign contributes its trait profile (pace, outdoors, career, culture, budget, values); your 18 answers contribute yours. We blend answers 60% with sign traits 40% and score 30 US cities on the same six dimensions. Your #3 city and match percentage are free; #1 and #2 are locked."),
        ("What is in the full city report?",
         "Your #1 best match and #2 runner-up (your #3 is free), the six-dimension breakdown for each Top 3 city, and a personalised story for why each city fits you. It is included in the one-time Full Report ($6.99, with compatibility and chart deep readings), Pro Monthly (3 full city reports/month), and Pro Yearly (unlimited, fair use 100/month)."),
        ("Is this relocation advice?",
         "No — it is entertainment and daydream fuel, albeit with real city data underneath. Visit before you move, and check jobs, housing, and climate with your head as well as your chart."),
    ]
    body = f"""<h1>Zodiac City Match — Which City Was Made for Your Sign?</h1>
<p class="sub">Your birthday plus 18 lifestyle questions, matched against 30 American cities. Your #3 city is free — #1 best match locked.</p>
<div class="tool" data-city-quiz>
<div data-quiz-out aria-live="polite"><p>Loading the quiz…</p></div>
</div>
<h2>Why a city quiz on an astrology site?</h2>
<p>Because 'where should I live?' is the most practical question people bring to their chart. Astrocartography maps planetary lines across the globe; our Cosmic City Match takes the friendlier route — your sign's temperament plus your actual lifestyle answers, scored against real cities on pace, outdoors, career, culture, budget, and values. Browse the <a href="/leo-city/">best city for Leo</a> style guides for each sign, the element guides — <a href="/best-cities-for-fire-signs/">fire</a>, <a href="/best-cities-for-earth-signs/">earth</a>, <a href="/best-cities-for-air-signs/">air</a>, <a href="/best-cities-for-water-signs/">water</a> — <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city ranked</a>, and the <a href="/zodiac-relocation-guide/">zodiac relocation guide</a>, or take the quiz for a ranking that is yours alone.</p>
<h2>How to take the Cosmic City Match quiz</h2><ol><li><strong>Enter your birthday</strong> so we can place your Sun sign (cusp births use the real Sun position).</li><li><strong>Answer 18 lifestyle questions</strong> on pace, outdoors, career, culture, budget and values — answer for the life you want, not the one you have.</li><li><strong>Reveal your #3 city free</strong>, with its match score.</li><li><strong>Share your result card</strong>, save it by email, or unlock #1 and #2 in the full Top 3 in the Full Report ($6.99 one-time) or Pro.</li></ol>
<p>Planning a move next year? Read the <a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> for every sign, then take the quiz for a ranking that is yours.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/zodiac-city-match/", "Zodiac City Match Quiz — Best City for Your Sign | RealZodiacTest",
         "Free zodiac city quiz: your sign plus 18 lifestyle questions matched against 30 US cities. Reveal your #3 cosmic city match free — #1 best match locked.",
         body, 0.9, schema=graph_schema(faq_schema(faqs), howto_schema("How to take the Cosmic City Match quiz","Find your best-matching US city from your zodiac sign plus 18 lifestyle answers; your #3 city is free, #1 and #2 locked.",[("Enter your birthday","We place your Sun sign from your birth date."),("Answer 18 lifestyle questions","Pace, outdoors, career, culture, budget and values."),("Reveal your #3 city free","See your #3 city and match score; #1 and #2 stay locked."),("Share or unlock the Top 3","Share the result card, or unlock #1 and #2 in the Full Report or Pro.")],"/zodiac-city-match/")), scripts=("app", "city"), alt_key="city")

def build_sun_moon_rising():
    # Sun / Moon / Rising cluster page. Hand-written, deliberately not
    # generated from sign data: the trio explained through behaviour, all
    # twelve Rising signs described as strangers meet them, and an honest
    # no-birth-time section. Distinct intent from /big-three-calculator/
    # (that page carries the wheel, placements and aspects; this one is
    # about what each of the three signs does). They cross-link.
    faqs = [
        ("Is a Sun Moon Rising calculator the same thing as a Big Three calculator?",
         "The three placements are identical — Sun sign, Moon sign, and Rising sign (Ascendant) are exactly what astrologers nicknamed the Big Three. The difference is emphasis. This page is about reading the trio: what each sign governs, how they argue with each other, and what the twelve Rising signs look like in real life. Our <a href=\"/big-three-calculator/\">Big Three calculator</a> runs the same calculation and adds the chart wheel, every planet placement, and your major aspects. Use whichever question you actually came with."),
        ("Can I calculate my Sun, Moon, and Rising without a birth time?",
         "Two of the three, usually. The Sun sign comes from your birth date alone (add the time only if you were born on a cusp day, when the Sun changes sign). The Moon changes sign every two and a half days, so on most birthdays the date settles it — the exception is a day when the Moon crosses into a new sign, when a morning birth and an evening birth get different Moon signs. The Rising sign is the one that truly needs the clock: it rolls through a new sign roughly every two hours, so without a birth time and place anyone who names your Rising sign is guessing. This calculator says so instead of inventing one."),
        ("Why do different websites give me a different Rising sign?",
         "Four usual culprits, in order. First, AM/PM: a 7:40 birth recorded as evening instead of morning moves the Ascendant about six signs — the single most common error. Second, daylight saving: sites that ignore historical DST rules put summer births an hour off, which is half a Rising sign. Third, birthplace: using where you live now, or a capital city instead of your actual town, shifts the horizon. Fourth, zodiac system: sidereal (Vedic) charts sit about 24 degrees earlier than tropical (Western) ones, so the Rising sign often differs by one. This calculator uses your birthplace coordinates and its real historical time-zone rules, tropical zodiac, and shows the exact degree so you can see how close to a boundary you sit."),
        ("My Rising sign does not sound like me. Is the calculation wrong?",
         "Check the boring things first: AM/PM, daylight saving, and whether the time came from memory rather than a document. If the data is right, remember the Rising sign describes how you land on other people, not how you feel inside — plenty of Scorpio Risings feel like open books to themselves while everyone else reads them as private. It also gets coloured by its ruler: a Libra Rising whose Venus sits in Scorpio comes across warmer and more intense than the textbook Libra. And if your Sun or Moon is conjunct the Ascendant, that sign can shout over the Rising sign entirely."),
        ("What does it mean if my Sun sign and Rising sign are the same?",
         "You were probably born within a couple of hours of sunrise, when the sign climbing over the eastern horizon is the one the Sun is sitting in. People tend to read you accurately at first meeting — what they see is close to what they get — and astrologers treat the doubled sign as a life theme rather than a coincidence. The Moon then becomes the interesting plot twist, since it is the one member of the trio not singing the same note."),
        ("Does the birthplace matter if I moved away as a baby?",
         "Only the birthplace counts, and only for the Rising sign and houses. The Ascendant is the sign on the eastern horizon of the place and minute you were born; moving afterwards changes your life, not your chart. Your Sun and Moon signs barely care about location at all — they are set by the date and time, which is why two babies born the same morning on different continents share a Sun and Moon but usually not a Rising sign."),
        ("I was a scheduled C-section. Does my Rising sign still count?",
         "In astrological tradition, yes: the chart is cast for the moment of first breath, however that moment was chosen. Astrologers have argued about induced and surgical births for a century, but the working convention is simply to use the recorded birth time. If anything, a scheduled birth often comes with a more accurate time than a chaotic natural delivery at 3 a.m."),
        ("Is this Sun Moon Rising calculator free?",
         OFFER["free"] + " The deep reading of your full chart — how the trio combines with your planets, houses, and aspects — is in the Full Report ($6.99 one-time) and Pro ($9.99/month or $39/year)."),
    ]
    body = f"""<h1>Sun Moon Rising Calculator — Free Online</h1>
<p class="sub">Your Sun sign is the one in the horoscope column. Your Moon and Rising signs are why that column so often misses. Enter your birth date, time, and place and get all three, with exact degrees.</p>
{chart_form("sunmoonrising", cta="Calculate my Sun, Moon &amp; Rising — free")}
<h2>Three signs, three different jobs</h2>
<p>Take two Leos. Both like being the warm centre of a room; both wilt when nobody notices the effort. Now put them in an argument. The Leo with a Capricorn Moon goes quiet, tidies something, and comes back two hours later with a numbered list of what needs to change. The Leo with a Sagittarius Moon says the unforgivable thing at full volume, storms out, and is texting jokes by dinner. Same Sun sign, completely different emotional machinery. That gap is the whole reason astrologers ask for three signs instead of one.</p>
<p><strong>The Sun sign is the engine.</strong> It is what you are trying to become and what makes you feel like yourself on a good day — the Leo need to be seen, the Virgo need to be useful, the Scorpio need to get to the bottom of things. It changes once a month, so it is the sign you share with everyone born in the same few weeks, which is exactly why it describes you only in outline.</p>
<p><strong>The Moon sign is what you need at 11 p.m. after a bad day.</strong> Not your ambitions — your refuelling. A Taurus Moon needs food, a blanket, and nobody asking questions. A Gemini Moon needs to talk the day into a story before it will settle. A Cancer Moon needs home and one trusted person; an Aquarius Moon needs to be left alone with a weird documentary until the feelings sort themselves out. The Moon moves fast, changing sign every two and a half days, so it is far more personal than the Sun — and in relationships it is often the sign that decides whether living together feels like rest or like work.</p>
<p><strong>The Rising sign (the Ascendant) is what strangers meet.</strong> It is the sign that was climbing over the eastern horizon in your birth minute, and it colours your first ten minutes with anyone: how you walk into a party, whether you look approachable or intimidating, whether people assume you are the organised one. Friends routinely guess a Rising sign before a Sun sign, because presentation is what they actually see. It also sets the layout of the whole birth chart — which sign falls in which house — so astrologers treat it as the front door everything else is read through.</p>
<div style="overflow-x:auto"><table>
<tr><th></th><th>Sun sign</th><th>Moon sign</th><th>Rising sign</th></tr>
<tr><td><strong>Question it answers</strong></td><td>What am I here to do and become?</td><td>What do I need to feel okay?</td><td>How do people meet me, and how do I start things?</td></tr>
<tr><td><strong>Where it shows</strong></td><td>Your direction, pride, and vitality</td><td>Your home life, moods, and comfort habits</td><td>First impressions, style, body language</td></tr>
<tr><td><strong>What decides it</strong></td><td>Birth date (time only on cusp days)</td><td>Birth date, plus time near a sign change</td><td>Exact birth time <em>and</em> birthplace</td></tr>
<tr><td><strong>How fast it moves</strong></td><td>One sign a month</td><td>One sign every ~2.5 days</td><td>One sign roughly every 2 hours</td></tr>
</table></div>
<h2>Reading the three together, not one at a time</h2>
<p>The interesting part is rarely a single sign; it is the negotiation between them. A Gemini Sun with a Scorpio Moon and Leo Rising is the friend who works the room brilliantly, remembers everything you said, and tells you almost nothing real until year three. A Capricorn Sun with a Pisces Moon builds the spreadsheet, then cries at a song in the car on the way home and would deny both halves to different audiences. Neither person is being fake. The Sun is doing its job, the Moon is doing its job, and the Rising sign is handling the introductions.</p>
<p>A few patterns worth looking for in your own result. <strong>Same element three times</strong> (say, Fire Sun, Fire Moon, Fire Rising) makes for a person who is all one weather system — vivid, consistent, and genuinely puzzled by people who need what they never need. <strong>A missing element</strong> is often louder: no Earth anywhere in the trio and practical follow-through has to be learned like a foreign language; no Water and feelings get processed as problems to solve. <strong>Sun opposite Moon</strong> means you were born near a full moon, and the tug between what you want (Sun) and what you need (Moon) tends to run through your relationships until you stop outsourcing one side of it. And when the Rising sign matches the Sun sign, you were likely born near sunrise, and people usually read you right the first time.</p>
<p>None of this needs the rest of the chart to be useful, but the trio is still a summary. Mercury explains how you think and argue, Venus what you actually enjoy, Mars how you fight and pursue. When you want those, the <a href="/birth-chart-calculator/">birth chart calculator</a> casts the full chart from the same birth moment, and the <a href="/big-three-calculator/">Big Three calculator</a> shows the trio with the chart wheel, placements, and aspects. Think of this page as the close reading and those as the wide shot.</p>
<h2>The twelve Rising signs, as people actually meet them</h2>
<p>Descriptions of Rising signs usually fail by listing adjectives. Below is the behavioural version — what each Ascendant tends to do in the first ten minutes, before the Sun and Moon get a say. Find yours after you calculate, and check it against what new acquaintances assume about you.</p>
<h3>♈ Aries Rising</h3>
<p>Walks fast, answers before the question is finished, and treats a queue as a personal insult. Aries Rising people often have a direct, slightly impatient energy that others read as confidence even when they feel anything but. They start conversations, volunteer first, and get visibly bored during small talk that is not going anywhere. Mars rules this Ascendant, so where Mars sits in the chart shows where that charge gets spent.</p>
<h3>♉ Taurus Rising</h3>
<p>Unhurried in a way that calms a room down. Taurus Rising tends to have a steady gaze, a good voice, and strong opinions about food, fabric, and whether a chair is actually comfortable. They do not rush introductions and they do not perform enthusiasm they do not feel, which some people misread as aloofness until the warmth shows up — usually with snacks. Venus rules this Ascendant, and it shows in the attention to how things look and feel.</p>
<h3>♊ Gemini Rising</h3>
<p>Hands moving, questions queued up, already halfway into a second conversation. Gemini Rising often looks younger than their age and gets mistaken for flakier than they are, because the curiosity is real but so is the follow-through once something holds their attention. They collect people the way others collect books. Mercury rules this Ascendant, so their chart's Mercury sign flavours whether the talk runs witty, anxious, or encyclopaedic.</p>
<h3>♋ Cancer Rising</h3>
<p>Watchful first, warm second. Cancer Rising people clock the exits, the seating, and who looks uncomfortable, often before they have said hello. They remember how you take your coffee after one meeting and ask about your mother by name. The guardedness is real but it is a door, not a wall — once you are inside the circle, the loyalty is total. The Moon rules this Ascendant, which makes the Moon sign doubly important in the chart.</p>
<h3>♌ Leo Rising</h3>
<p>Enters like the room was expecting them, usually with the hair to match. Leo Rising is generous with compliments and attention, and people gravitate to that warmth without quite noticing they are doing it. The flip side: being overlooked in a group genuinely stings, even when they hide it well. The Sun rules this Ascendant, so the Sun sign and its house carry extra weight in how they shine.</p>
<h3>♍ Virgo Rising</h3>
<p>Neat, observant, and quietly fixing things nobody asked them to fix. Virgo Rising notices the typo in the menu, the wobbling table, and that you seem tired — then offers help so precisely it can feel like criticism until you realise it is care. They often look younger and more put-together than they feel. Mercury rules this Ascendant, but a Virgo-flavoured Mercury: analytical where Gemini Rising is chatty.</p>
<h3>♎ Libra Rising</h3>
<p>Gracious, well-presented, and tuned to the emotional temperature of whoever they are talking to. Libra Rising people mirror — your energy, your humour, sometimes your opinions — which makes them delightful company and occasionally hard to pin down. Ask where they want to eat and watch the diplomatic machinery engage. Venus rules this Ascendant, and the aesthetic sense is usually obvious within one outfit.</p>
<h3>♏ Scorpio Rising</h3>
<p>Still where others fidget. Scorpio Rising gives very little away for free: measured answers, steady eye contact, a sense that they have already decided what they think of you. Strangers confess things to them in taxis. They are not necessarily secretive people inside — that is the Moon's department — but the presentation is private, and small talk feels like a tax. Pluto rules this Ascendant in modern astrology, Mars traditionally; either way, intensity is the through-line.</p>
<h3>♐ Sagittarius Rising</h3>
<p>Big laugh, blunt honesty, restless legs. Sagittarius Rising tends to look like they just got back from somewhere and are already planning the next trip. They say the thing everyone else was politely not saying, usually with enough good humour to get away with it. Formal settings make them itch. Jupiter rules this Ascendant, which is why the optimism reads as physical, not just verbal.</p>
<h3>♑ Capricorn Rising</h3>
<p>Composed, dry-humoured, and somehow already three steps into a plan. Capricorn Rising people often seem older than they are when young — the serious kid, the reliable one — and then age in reverse, loosening up as the decades pass. Others hand them responsibility on sight. Saturn rules this Ascendant, so early life often involved being the adult in the room before it was fair.</p>
<h3>♒ Aquarius Rising</h3>
<p>Friendly, but at a slight angle to everyone else. Aquarius Rising usually has one unexpected detail — the shoes, the haircut, the opinion nobody saw coming — and a habit of observing the group while appearing to be in it. They collect unusual friends and are loyal to ideas as much as to people. Uranus rules this Ascendant in modern astrology, Saturn traditionally, which explains the mix of rebel and systems-thinker.</p>
<h3>♓ Pisces Rising</h3>
<p>Soft edges. Pisces Rising absorbs the mood of a room the way a sponge takes water, and can seem like a different person depending on the company — not from dishonesty, but from genuine permeability. People find them soothing and artistic, and sometimes frustratingly hard to schedule. Neptune rules this Ascendant, so boundaries are a lifelong practice rather than a default setting.</p>
<h2>No birth time? Here is what you can and cannot know</h2>
<p>This is where most calculators quietly cheat, so let us be specific. The Rising sign changes roughly every two hours — but not evenly. Because of the tilt of the ecliptic, some signs climb over the horizon much faster than others, and the effect grows with latitude. In New York, an Aries Ascendant can be gone in little over an hour while Libra Rising lingers for close to two and a half. Near the equator the signs take turns more evenly; in London or Toronto the fast signs get faster still. The practical meaning: "born sometime in the morning" narrows you to three or four possible Rising signs, not one, and twins born forty minutes apart can genuinely have different Ascendants if a boundary fell between them.</p>
<p>The Moon is kinder. It moves about 13 degrees a day and spends roughly two and a half days in each sign, so for most birthdays the date alone gives the right Moon sign. The trap is the ingress day, when the Moon crosses into a new sign: a baby born at 2 a.m. and another at 10 p.m. on that date have different Moon signs. If you run this calculator without a birth time, we compute the Moon for midday and warn you when your result sits close enough to a boundary that the time of day could flip it. The Sun is kinder still — only cusp-day births need the clock, and the <a href="/zodiac-sign-calculator/">zodiac sign calculator</a> shows the exact ingress moment for those.</p>
<p>Where do people actually find a birth time? The long-form birth certificate in many US states and countries records it, even when the short wallet version does not. Hospital medical records usually have it, and parents can request them. Baby books, baptism records, and the family story about "just after the evening news" are worth more than nothing — a two-hour window often leaves only one or two candidate Rising signs, and reading the twelve descriptions above against how strangers treat you is a reasonable tiebreaker, with the honest caveat that we all recognise ourselves in flattering text. What does not work is a calculator that asks only for your birthday and then announces a Rising sign. The astronomy does not allow it, and neither do we.</p>
<h2>How this calculator works</h2>
<p>Your birth date, time, and birthplace are converted to a single UTC moment using the birthplace's real time-zone rules, historical daylight saving included — a July birth in Chicago in 1990 is not treated like a January one. From that moment we compute the Sun's and Moon's true ecliptic longitudes with Astronomy Engine, an open-source ephemeris accurate to about an arcminute, and the Ascendant from local sidereal time and your birthplace latitude and longitude using the standard spherical-astronomy formula. Tropical zodiac, whole-sign houses, degrees shown to the minute. Everything runs in your browser; your birth data is not uploaded unless you sign in and save a chart.</p>
<p>That precision matters at boundaries. If your Rising sign comes out at 29 degrees, you were minutes from the next sign, and a birth time rounded by a busy midwife could flip it — worth knowing before you build an identity on it. The same goes for a Moon at 0 degrees. We show the degree precisely so you can judge for yourself how solid each placement is.</p>
<p>Once you have the trio, the natural next steps: compare Moon and Rising signs with a partner using the <a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a> and the <a href="/zodiac-compatibility/">Sun-sign compatibility test</a>, look at one placement at a time with the <a href="/moon-sign-calculator/">Moon sign calculator</a> and <a href="/rising-sign-calculator/">rising sign calculator</a>, or cast the <a href="/birth-chart-calculator/">full birth chart</a> and see where Mercury, Venus, and Mars landed. The trio is the summary; the chart is the book.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/sun-moon-rising-calculator/",
         "Sun Moon Rising Calculator — Free Sun, Moon & Rising Sign | RealZodiacTest",
         "Free online sun moon and rising sign calculator: your Sun, Moon, and Rising signs with exact degrees from a real ephemeris, what each sign actually does, all 12 Rising signs described, and honest answers if you do not know your birth time.",
         body, 0.9, schema=faq_schema(faqs), scripts=("app", "astronomy.browser.min", "astro"))

def build_ascendant_compat():
    # Ascendant (Rising sign) compatibility + natal chart compatibility layer.
    rising_style = {
        "aries": "comes in fast and direct — first to speak, first to move, visibly impatient with small talk",
        "taurus": "comes in calm and unhurried — grounded presence, good taste, and a pace that refuses to be rushed",
        "gemini": "comes in curious and talkative — quick eyes, quicker questions, and an easy, youthful energy",
        "cancer": "comes in soft and watchful — warm once comfortable, guarded until the room feels safe",
        "leo": "comes in warm and noticeable — generous presence, expressive style, and natural stage light",
        "virgo": "comes in precise and understated — observant, helpful, and quietly assessing the details",
        "libra": "comes in gracious and polished — diplomatic, aesthetic, and tuned to everyone else in the room",
        "scorpio": "comes in intense and private — still water, direct gaze, and very little given away for free",
        "sagittarius": "comes in open and blunt — big laugh, bigger plans, and zero interest in pretending",
        "capricorn": "comes in composed and capable — reserved, dry-humoured, and already three steps into a plan",
        "aquarius": "comes in original and slightly detached — friendly but unconventional, watching the group as much as joining it",
        "pisces": "comes in gentle and dreamy — soft edges, artistic style, and a mood that shifts with the room",
    }
    element_text = {
        "Fire": "Two Fire Ascendants recognise each other's tempo instantly: direct, warm, and allergic to boredom. First impressions spark easily and daily life stays in motion; the work is pacing — two accelerators and no brake.",
        "Earth": "Two Earth Ascendants present the same way: steady, practical, and hard to ruffle. Routines mesh, money and home decisions come naturally, and trust builds through consistency. The work is novelty — comfort can quietly become a rut.",
        "Air": "Two Air Ascendants meet in conversation first: curious, social, and quick. You will rarely run out of things to say or people to see; the work is follow-through, because two ideas people can talk a plan to death instead of living it.",
        "Water": "Two Water Ascendants read each other's moods before a word is spoken. The presentation layer is soft, intuitive, and protective; home feels like a refuge. The work is boundaries — two sponges can amplify each other's weather.",
        "Air|Fire": "Fire presentation meets Air presentation and both light up: one brings the spark, the other brings the oxygen and the audience. Socially effortless and rarely dull; the work is depth — keep feeding the fire something real.",
        "Earth|Water": "Earth steadiness and Water softness make the classic nourishing pairing: one builds the container, the other fills it with feeling. Daily life tends to feel safe and well-run; the work is change, which both of you would rather postpone.",
        "Earth|Fire": "Fire wants to move now; Earth wants to check the ground first. The friction is mostly about pace and risk, not affection — Fire reads Earth as slow, Earth reads Fire as reckless. Explicit agreements about money and plans dissolve most of it.",
        "Fire|Water": "The steam pairing: Fire presentation is direct and hot, Water presentation is indirect and cool. Each can feel scalded or extinguished by the other's default style. It works when Fire learns softness is not weakness and Water says needs out loud.",
        "Air|Earth": "Air presents through ideas, Earth through results. Air can read Earth as unimaginative, Earth can read Air as all talk. In practice the pairing is complementary — vision plus execution — once each stops grading the other by their own rubric.",
        "Air|Water": "Air wants to talk it through, Water wants to feel it through. The mismatch is in processing style, not care: logic can land as coldness, and hints can land as confusion. Naming feelings in plain words is the whole fix.",
    }
    mode_text = {
        "Cardinal": "Both Cardinal: two initiators. Starting things together is easy; deciding whose direction wins is the recurring negotiation.",
        "Fixed": "Both Fixed: two anchors. Loyalty and staying power are exceptional; so is the standoff when you disagree. Pick your hills carefully.",
        "Mutable": "Both Mutable: two adapters. You flex around each other and around life easily; someone has to occasionally be the one who decides and finishes.",
        "Cardinal|Fixed": "Cardinal starts, Fixed sustains. A workable engine — as long as the starter respects the sustainer's pace and the sustainer lets new things begin.",
        "Cardinal|Mutable": "Cardinal leads, Mutable adjusts. Generally smooth daily rhythm, with the Mutable partner needing a real vote, not just a supporting role.",
        "Fixed|Mutable": "Fixed holds the shape, Mutable keeps it livable. Comfortable once the Fixed partner stops reading flexibility as flakiness.",
    }
    angle_text = {
        0: "Same Rising sign (conjunction): you present to the world almost identically — same first moves, same style signals, same blind spots. Instant recognition, and a shared chart ruler setting the tone for both of you.",
        1: "Semi-sextile (30° apart): neighbouring styles that need small translations. Nothing dramatic — just different defaults about pace and presentation that reward a little curiosity.",
        2: "Sextile (60° apart): an easy, friendly angle. Your presentation styles actively help each other — introductions, social settings, and first impressions tend to go well together.",
        3: "Square (90° apart): the friction angle. You approach new situations in ways that can genuinely irritate each other, especially under stress. It is also the angle of growth: each of you is practising what the other does naturally.",
        4: "Trine (120° apart): the flow angle. Same element, natural understanding — being together in public and in daily routines feels unforced.",
        5: "Quincunx (150° apart): styles with almost nothing in common, which can feel oddly compelling. Daily-life logistics need explicit negotiation because your defaults simply do not overlap.",
        6: "Opposite Rising signs (180° apart): each of you has the other's Descendant sign rising — the classic attraction signature. You present as exactly what the other looks for in a partner, which is magnetic and, on bad days, a mirror argument.",
    }
    sign_data = [dict(slug=s["slug"], name=s["name"], glyph=s["glyph"], element=s["element"],
                      mode=s["mode"], ruler=s["ruler"], keywords=s["keywords"],
                      rising=rising_style[s["slug"]]) for s in SIGNS]
    options = "".join(f'<option value="{s["slug"]}">{s["glyph"]} {s["name"]} Rising ({s["element"]})</option>' for s in SIGNS)
    data_json = json.dumps({"signs": sign_data, "element": element_text, "mode": mode_text,
                            "angle": {str(k): v for k, v in angle_text.items()}}, ensure_ascii=False)
    tool = f"""<div class="tool" data-asc-compat>
<div class="grid2">
<div><label for="asc-a">Your Rising sign (Ascendant)</label><select id="asc-a">{options}</select></div>
<div><label for="asc-b">Their Rising sign (Ascendant)</label><select id="asc-b">{options}</select></div>
</div>
<p><button class="btn" id="asc-go" type="button">Calculate Ascendant compatibility — free</button></p>
<p class="small">Don't know a Rising sign? It needs an exact birth time and place — use the <a href="/rising-sign-calculator/">rising sign calculator</a> or get the full picture with the <a href="/big-three-calculator/">Big Three calculator</a>, then come back.</p>
<div class="result" id="asc-out" aria-live="polite"></div>
</div>
<script>
(function(){{
var D={data_json};
var EL={{"Fire":92,"Earth":90,"Air":88,"Water":91,"Air|Fire":88,"Earth|Water":90,"Earth|Fire":58,"Fire|Water":52,"Air|Earth":60,"Air|Water":64}};
var MD={{"Cardinal":55,"Fixed":50,"Mutable":78,"Cardinal|Fixed":62,"Cardinal|Mutable":74,"Fixed|Mutable":70}};
var ANG={{0:70,1:62,2:88,3:48,4:95,5:58,6:66}};
var RULER_EL={{"Mars":"Fire","Venus":"Earth","Mercury":"Air","the Moon":"Water","the Sun":"Fire","Pluto":"Water","Jupiter":"Fire","Saturn":"Earth","Uranus":"Air","Neptune":"Water"}};
var RULER_BONUS={{"Mars|Venus":92,"the Moon|the Sun":90,"Jupiter|Mercury":80,"the Moon|Venus":86,"Mars|Pluto":78,"Mercury|Saturn":72,"Jupiter|Neptune":84,"Neptune|Venus":88,"Jupiter|the Sun":88,"Pluto|Saturn":60,"Mars|Saturn":55,"Mercury|Neptune":62}};
function pk(x,y){{return x===y?x:[x,y].sort().join("|");}}
function clamp(x){{return Math.max(35,Math.min(98,Math.round(x)));}}
function esc(x){{return String(x).replace(/&/g,"&amp;").replace(/</g,"&lt;");}}
function bar(label,v){{return '<div class="bar-row"><span>'+label+'</span><span class="bar"><i style="width:'+v+'%"></i></span><b>'+v+'</b></div>';}}
var selA=document.getElementById("asc-a"),selB=document.getElementById("asc-b"),out=document.getElementById("asc-out");
selA.value="leo";selB.value="libra";
function render(){{
  var a=null,b=null;
  D.signs.forEach(function(s,i){{s.i=i;if(s.slug===selA.value)a=s;if(s.slug===selB.value)b=s;}});
  var element=EL[pk(a.element,b.element)],mode=MD[pk(a.mode,b.mode)];
  var ruler=a.ruler===b.ruler?85:(RULER_BONUS[pk(a.ruler,b.ruler)]!=null?RULER_BONUS[pk(a.ruler,b.ruler)]:EL[pk(RULER_EL[a.ruler],RULER_EL[b.ruler])]-6);
  var yang=function(e){{return e==="Fire"||e==="Air";}};
  var polarity=yang(a.element)===yang(b.element)?72:84;
  var d=Math.min(Math.abs(a.i-b.i),12-Math.abs(a.i-b.i)),angle=ANG[d];
  var total=clamp(element*.40+mode*.20+ruler*.20+polarity*.10+angle*.10);
  var verdict=total>=85?"A naturally harmonious presentation match":total>=75?"A strong match in daily life and first impressions":total>=65?"A workable match that rewards small translations":total>=55?"A challenging match with genuine growth in it":"A difficult match — chemistry must do heavy lifting";
  out.innerHTML='<div class="score-ring"><b>'+total+'</b><span>/ 100 match</span></div>'
    +'<p style="text-align:center" class="serif"><strong style="font-size:24px">'+a.glyph+" "+a.name+" Rising + "+b.glyph+" "+b.name+' Rising</strong><br>'+verdict+'</p>'
    +bar("First impression",clamp(element*.55+angle*.45))
    +bar("Daily rhythm",clamp(mode*.50+element*.50))
    +bar("Social ease",clamp(polarity*.50+ruler*.50))
    +bar("Long-term ease",clamp(element*.40+mode*.30+angle*.30))
    +"<p><strong>"+a.name+" Rising</strong> "+esc(a.rising)+". <strong>"+b.name+" Rising</strong> "+esc(b.rising)+".</p>"
    +"<p>"+esc(D.element[pk(a.element,b.element)])+"</p>"
    +"<p>"+esc(D.mode[pk(a.mode,b.mode)])+" "+esc(D.angle[String(d)])+"</p>"
    +'<p class="small">Free score from the same transparent element model as our <a href="/zodiac-compatibility/">zodiac compatibility test</a>: element 40% · mode 20% · chart rulers 20% · polarity 10% · sign angle 10%. Same pair, same score, every time. For entertainment.</p>';
}}
document.getElementById("asc-go").addEventListener("click",render);
selA.addEventListener("change",render);selB.addEventListener("change",render);
render();
}})();
</script>"""
    element_rows = "".join(
        f"<tr><td>{k.replace('|', ' + ')}</td><td>{v}</td></tr>"
        for k, v in element_text.items())
    faqs = [
        ("What is Ascendant compatibility?",
         "It compares the two Rising signs (Ascendants) in a pair of natal charts: how each person comes across, starts things, and moves through daily life. Because the Ascendant sets the chart's houses and ruler, astrologers treat Ascendant-to-Ascendant contact as the presentation and lifestyle layer of compatibility — the part friends see, and the part that decides whether ordinary Tuesdays feel easy."),
        ("Is this a natal chart compatibility calculator?",
         "It is one layer of one. Full natal chart compatibility (synastry) compares both complete charts: Sun, Moon, Venus, Mars, the Ascendant/Descendant axis, and the aspects between them. This calculator scores the Ascendant layer instantly; cast both charts free in the birth chart calculator and compare Big Threes for the personal layers, then use the zodiac compatibility test for the Sun-sign score."),
        ("I don't know my Rising sign. Can I still use this?",
         "You need it first — the Ascendant changes roughly every two hours, so it cannot be derived from a birth date alone, and we never guess it. With your birth date, time, and place, the rising sign calculator computes it astronomically in seconds; the Big Three calculator gives Sun, Moon, and Rising together."),
        ("Is having the same Rising sign good for compatibility?",
         "It usually feels like instant recognition: same presentation style, same first moves, same chart ruler. The shared blind spots are the trade-off — neither of you naturally supplies what the sign lacks, so the relationship does well to import that quality deliberately."),
        ("What if our Rising signs are opposite each other?",
         "That is the classic attraction signature: each person has the other's Descendant sign rising, so you present as what the other instinctively looks for in a partner. It is magnetic and complementary, with mirror-style arguments as the known cost. Many long marriages have it."),
        ("Is the Ascendant compatibility calculator free?",
         OFFER["free"] + " Deep readings are included in Pro and in the one-time Full Report ($6.99)."),
    ]
    body = f"""<h1>Ascendant Compatibility Calculator — Rising Sign Match</h1>
<p class="sub">Pick two Rising signs for an instant Ascendant compatibility score — the presentation and daily-life layer of natal chart compatibility.</p>
{tool}
<h2>What Ascendant compatibility actually measures</h2>
<p>Your Sun sign is identity, your Moon sign is emotional need, and your <strong>Ascendant (Rising sign)</strong> is the interface: first impressions, physical presence, style, and how you approach anything new. Two people can have harmonious Sun signs and still grate daily because their Ascendants run at different speeds — one charges in, the other watches from the doorway. That is the layer this calculator scores: whether your ways of showing up in the world help or hinder each other, at parties, at home, and under stress.</p>
<p>It is also the layer other people notice. Friends routinely guess Rising signs before Sun signs, and couples often describe Ascendant harmony as 'we just move through life the same way' — or its absence as 'we want the same things, but getting anywhere together is exhausting.'</p>
<h2>Natal chart compatibility: where the Ascendant fits</h2>
<p>A full <strong>natal chart compatibility</strong> reading — synastry — overlays two complete birth charts and reads several layers at once: Sun-to-Sun for identity fit, Moon-to-Moon for emotional fit, Venus and Mars for attraction and desire, and the Ascendant/Descendant axis for presentation and partnership style. No single layer decides a relationship; each answers a different question.</p>
<p>This page covers the Ascendant layer with the same transparent element model as our <a href="/zodiac-compatibility/">zodiac compatibility test</a>. For the rest of the picture, cast both charts in the <a href="/birth-chart-calculator/">birth chart calculator</a>, compare Sun, Moon, and Rising together with the <a href="/big-three-calculator/">Big Three calculator</a>, and read the pair guide from the <a href="/zodiac-compatibility/">compatibility matrix</a>. If the Ascendant score is low but the Moon and Venus contacts are strong, the relationship usually feels deep but logistically bumpy; the reverse feels smooth and social but can lack emotional glue.</p>
<h2>How the score is calculated</h2>
<p>Element harmony 40% (same element, Fire–Air, and Earth–Water pairings score highest), mode dynamic 20% (Cardinal/Fixed/Mutable — who starts, who sustains, who adapts), chart rulers 20% (the planets ruling each Ascendant, e.g. Venus-ruled Libra Rising meeting Mars-ruled Aries Rising), yin/yang polarity 10%, and the angle between the signs 10% (trines flow, squares grind, oppositions attract). Sub-scores re-weight the same ingredients for first impression, daily rhythm, social ease, and long-term ease. It is deterministic: the same pair always gets the same score, and no pair is hopeless — a low number tells you where the translation work will be, not whether to bother.</p>
<h2>Element combinations at a glance</h2>
<div style="overflow-x:auto"><table><tr><th>Ascendant elements</th><th>What it feels like</th></tr>{element_rows}</table></div>
<h2>Don't know your Rising sign?</h2>
<p>The Ascendant is whatever sign was rising on the eastern horizon at your birth minute, so it needs an exact birth time and place — a date alone cannot produce it, and anyone offering it from a date is guessing. Use the <a href="/rising-sign-calculator/">rising sign calculator</a> for the Ascendant and Midheaven, or the <a href="/big-three-calculator/">Big Three calculator</a> for Sun, Moon, and Rising in one pass. Both compute from a real ephemeris in your browser; your birth data is not uploaded. No birth time at all? Check a birth certificate or hospital record — and meanwhile the <a href="/zodiac-compatibility/">Sun-sign compatibility test</a> and Moon-sign comparison still give you two of the three main layers.</p>
{method_note()}
{faq_html(faqs)}"""
    page("/ascendant-compatibility-calculator/",
         "Ascendant Compatibility Calculator — Rising Sign & Natal Chart Match | RealZodiacTest",
         "Free Ascendant compatibility calculator: score two Rising signs for first-impression, daily-rhythm and social fit — the presentation layer of natal chart compatibility.",
         body, 0.85, schema=faq_schema(faqs))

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
<h2>Free vs paid, side by side</h2>
<table>
<tr><th>What you get</th><th>Free ($0)</th><th>Full Report ($6.99 one-time)</th><th>Pro Monthly ($9.99/mo)</th><th>Pro Yearly ($39/yr)</th></tr>
<tr><td>Compatibility scores + brief readings (all 78 pairs)</td><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td></tr>
<tr><td>Compatibility deep readings</td><td>—</td><td>1 pair, in your report</td><td>30/month</td><td>300/month</td></tr>
<tr><td>Big Three + full birth-chart placements</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Birth-chart deep reading / archives</td><td>—</td><td>1 chart, in your report</td><td>3 archives</td><td>10 archives</td></tr>
<tr><td>City quiz — your #3 match + score (#1/#2 locked)</td><td>Free</td><td>Free</td><td>Free</td><td>Free</td></tr>
<tr><td>Full city Top 3 + six-dimension breakdown</td><td>—</td><td>1 full city report</td><td>3/month</td><td>Unlimited (fair use 100/month)</td></tr>
<tr><td>Daily horoscope</td><td>Sun-sign edition</td><td>Sun-sign edition</td><td>Personalised</td><td>Personalised + 1 annual outlook/year</td></tr>
<tr><td>Saved reports</td><td>—</td><td>Permanent report link</td><td>Save 10</td><td>Save 100</td></tr>
<tr><td>Subscription / auto-renewal</td><td>None</td><td>None — one-time</td><td>Auto-renews; cancel by email</td><td>Auto-renews; cancel by email</td></tr>
</table>
<p class="small">Free means free: no sign-up for the calculators, compatibility scores, or your city #3. Paid plans buy depth — deep readings, your #1 best match and #2 runner-up, saved charts and reports.</p>
<h2>Refunds, in short</h2>
<p>{OFFER['refund']} Full details are in our <a href="/refund-policy/">Refund Policy</a><a href="/affiliate-disclosure/">Affiliate Disclosure</a>; to claim one, email <a href="mailto:{HELLO}">{HELLO}</a> from your order email and we will process it to your original payment method via Waffo.</p>
<h2>Secure checkout via Waffo</h2>
<p>Payments are processed by <strong>Waffo</strong>, our payment provider. When you choose a plan, you are taken to Waffo's hosted checkout to enter your payment details there — RealZodiacTest never sees or stores your card number. We store only the order reference, plan, amount and entitlement status needed to unlock what you bought. Prices are in US dollars; any taxes that apply are shown at checkout where required. Questions about a charge: <a href="mailto:{HELLO}">{HELLO}</a>.</p>
<h2>Which should you choose?</h2>
<p><strong>Just curious about one pair, one chart, one move?</strong> The Full Report ($6.99 one-time) bundles all three deep readings into a single permanent report — no subscription to remember to cancel. <strong>Checking compatibility often, saving charts for family and friends, or wanting the personalised daily horoscope?</strong> Pro Monthly ($9.99/month) pays for itself in two deep readings. <strong>Here for the year?</strong> Pro Yearly ($39/year) is the best value: ten times the deep-reading allowance, unlimited city reports, and the annual outlook.</p>
{faq_html(faqs)}"""
    page("/pricing/", "Pricing — Free, Full Report $6.99, Pro $9.99/mo or $39/yr | RealZodiacTest",
         "RealZodiacTest pricing: free calculators, one-time Full Report $6.99, Pro Monthly $9.99/month, Pro Yearly $39/year best value. 14-day refund, cancel by email.",
         body, 0.9, schema=faq_schema(faqs), alt_key="pricing")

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
        # Locked generic cards carry NO city name/score in the DOM.
        locked = "".join(
            f'<div class="card locked" style="margin:12px 0"><div class="lock-note" style="position:static;transform:none">'
            f'🔒 #{i+2} generic match — locked<br><span class="small">Your personal Top 3 (free #3, locked #1/#2) comes from the quiz; full breakdowns are in the Full Report ($6.99) or Pro.</span></div></div>'
            for i in range(2))
        worst_score, worst = ranked[-1]
        zodiac = next(z for z in CITY["zodiacs"] if z["sign"] == s["name"])
        dim_rows = "".join(
            f"<tr><td>{dim_labels[k]}</td><td>{zodiac['traits'][k]}/5</td><td>{top['scores'][k]}/5</td></tr>"
            for k in dim_labels)
        faqs = [
            (f"What is the best city for {s['name']}?",
             f"By sign traits alone, {top['name']}, {top['state']} ranks #1 for {s['name']} at {top_score}% in our six-dimension model. Your personal ranking can differ once your own lifestyle answers count for 60% — take the <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> for a Top 3 that is yours."),
            (f"Where should a {s['name']} live?",
             f"Somewhere that provides {s['needs']}. {s['city']}"),
            (f"Which city should {s['name']} avoid?",
             f"{worst['name']}, {worst['state']} scores lowest for {s['name']} ({worst_score}%) in the generic ranking. More generally: {s['avoid']}"),
        ]
        el_slug = s["element"].lower()
        body = f"""<h1>Best City for {s['glyph']} {s['name']} — Where Should {s['name']} Live?</h1>
<p class="sub">The best city for {s['name']} in our six-dimension model is {esc(top['name'])}, {esc(top['state'])}, at a {top_score}% generic match. {s['city']}</p>
<p>That ranking is sign-only — pace, outdoors, career, culture, budget and values scored from {s['name']}'s trait profile against 30 US cities. Your personal best city for {s['name']} can differ once your own answers count for 60%: take the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> to reveal your #3 free, compare <a href="/best-cities-for-{el_slug}-signs/">best cities for {el_slug} signs</a>, or see <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city ranked</a>. Moving for real? Read the <a href="/zodiac-relocation-guide/">zodiac relocation guide</a> first. And if a partner is moving with you, check <a href="/compatibility/{s['slug']}/">{s['name']} compatibility</a> and <a href="/what-zodiac-sign-is-{s['slug']}-compatible-with/">what sign {s['name']} is compatible with</a> before you compare leases.</p>
<div class="card">
<p class="small" style="letter-spacing:.1em;text-transform:uppercase">#{1} generic match for {s['name']}</p>
<h2 style="margin-top:4px">{esc(top['name'])}, {esc(top['state'])} — {top_score}% match</h2>
<p class="small">{esc(' · '.join(top['vibe']))} · Cost: {esc(top['stats']['cost'])} · Climate: {esc(top['stats']['climate'])} · Population: {esc(top['stats']['pop'])}</p>
<p>{esc(top['desc'])}</p>
<p>{esc(hook_text or '')}</p>
<table><tr><th>Dimension</th><th>{s['name']} wants</th><th>{esc(top['name'])} offers</th></tr>{dim_rows}</table>
</div>
<h2>Why {esc(top['name'])} ranks #1 for {s['name']}</h2>
<p>The table above is the reasoning, dimension by dimension: where {esc(top['name'])}'s scores sit closest to what {s['name']} wants, the match climbs; where they pull apart, it falls. {s['name']} is {s['keywords']} — a {s['mode']} {s['element']} sign ruled by {s['ruler']} — and a city works for this sign when it provides {s['needs']}. {esc(top['name'])} ({esc(' · '.join(top['vibe']))}; cost {esc(top['stats']['cost']).lower()}, climate {esc(top['stats']['climate']).lower()}) comes closest of our 30 cities on that combined profile, which is why it leads the generic list even though a different city may lead yours. The locked cards below are the rest of the generic Top 3; names and breakdowns are not shown here, while your personal #3 from the quiz is free (#1/#2 locked).</p>
<h2>{s['name']}'s Top 3 cities</h2>
<p>The ranking below is the <em>generic</em> {s['name']} ranking — sign traits only. Your personalised ranking blends your own answers (60%) with your sign (40%) and often reorders it. The full Top 3 with breakdowns is in the Full Report ($6.99 one-time) and Pro; your personal #3 from the quiz is always free (#1/#2 locked).</p>
{locked}
<p><a class="btn" href="/zodiac-city-match/">Take the quiz — reveal my personal #3 free</a> <a class="btn ghost" href="/pricing/">Unlock the full Top 3</a></p>
<h2>What {s['name']} needs from a city</h2>
<p>{s['name']} ({s['dates']}, {s['mode']} {s['element']}, ruled by {s['ruler']}) is {s['keywords']}. The gift is {s['gift']}; the shadow is {s['shadow']}. A city works for {s['name']} when it provides {s['needs']} — and quietly fails when it does the opposite, however good it looks in rankings.</p>
<h2>Cities {s['name']} should think twice about</h2>
<p>{s['avoid']} In the generic model, {esc(worst['name'])}, {esc(worst['state'])} scores lowest for {s['name']} ({worst_score}%) — a fine city for other signs, a mismatch for this temperament.</p>
<p>Compare other signs: {''.join(f'<a href="/{o["slug"]}-city/">{o["name"]}</a> · ' for o in SIGNS if o["slug"] != s["slug"])}</p>
{faq_html(faqs)}"""
        page(f"/{s['slug']}-city/",
             f"Best City for {s['name']} — Where Should {s['name']} Live? | RealZodiacTest",
             f"The best city for {s['name']} is {top['name']}, {top['state']} ({top_score}% generic match). {s['name']} city needs, Top 3 ranking, cities to avoid, and the free personalised quiz.",
             body, 0.85, schema=graph_schema(faq_schema(faqs), article_schema(f"Best City for {s['name']}",f"Where {s['name']} should live: generic #1 city, needs, and cities to avoid.",f"/{s['slug']}-city/"), itemlist_schema(f"Best city for {s['name']} — generic #1",[f"{top['name']}, {top['state']} — {top_score}% generic match"],f"/{s['slug']}-city/")))

# ---------------------------------------------------------------- legal etc.

def build_2027_and_disclosure():
    rows=""
    for s in SIGNS:
        ranked=city_ranking(s["slug"]); top_score,top=ranked[0]
        rows+=f'<div class="card" style="margin:12px 0"><h3>{s["glyph"]} {s["name"]} in 2027 — start from {esc(top["name"])}, {esc(top["state"])}</h3><p>{s["name"]} ({s["mode"]} {s["element"]}, ruled by {s["ruler"]}) is {s["keywords"]}. For a 2027 move, test any shortlist against what this sign actually needs: {s["needs"]}. Our generic model puts <a href="/{s["slug"]}-city/">{esc(top["name"])}</a> first for {s["name"]} ({top_score}%), but your own answers count for 60% in the quiz — a 2027 relocation is exactly when pace, budget and values answers change, so retake it before you sign a lease. Compare the <a href="/best-cities-for-{s["element"].lower()}-signs/">best cities for {s["element"].lower()} signs</a> and check <a href="/compatibility/{s["slug"]}/">{s["name"]} compatibility</a> if someone is moving with you.</p></div>'
    faqs=[("What is the best city for my zodiac sign in 2027?","Start from your sign's generic #1 above, then take the free Cosmic City Match quiz: your #3 city is free (#1/#2 locked), and your 2027 answers on pace, budget and values count for 60% of the ranking. The full Top 3 is in the Full Report ($6.99 one-time) or Pro."),
          ("Is the 2027 zodiac city outlook a prediction?","No. It is entertainment built on our transparent six-dimension city model, not a forecast and not relocation advice. Visit before you move and check jobs, housing and climate directly."),
          ("How is this different from the best-city guides?","The guides rank cities by sign traits alone. This outlook frames the same model as a 2027 move checklist per sign, and the quiz personalises it with your own lifestyle answers.")]
    body=f"""<h1>2027 Zodiac City Outlook — Where Each Sign Should Live Next Year</h1>
<p class="sub">A 2027 move, sign by sign: each sign's generic #1 city, what to test a shortlist against, and the free quiz that makes the ranking yours. Your personal #3 is free; #1 and #2 in the full Top 3 are in the Full Report ($6.99 one-time) or Pro.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the free city quiz — reveal my #3</a> <a class="btn ghost" href="/zodiac-relocation-guide/">Read the relocation guide</a></p>
{rows}
<h2>Before a 2027 move</h2>
<p>Use this outlook as daydream fuel with real data underneath: visit your top city in the season you would actually live there, price the neighbourhoods you would really rent in, and read our <a href="/zodiac-relocation-guide/">zodiac relocation guide</a> and <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city, ranked</a>. For the year's personal timing, our sister site's <a href="https://humandesignchart.online/2027-arcana-calculator/">2027 arcana calculator</a> is free.</p>
{faq_html(faqs)}"""
    page("/2027-zodiac-city-outlook/","2027 Zodiac City Outlook — Best City for Every Sign in 2027 | RealZodiacTest",
         "2027 zodiac city outlook: every sign's best city for a 2027 move, what to test a shortlist against, and the free Cosmic City Match quiz (your #3 free, #1 locked).",
         body,0.85,schema=graph_schema(faq_schema(faqs),article_schema("2027 Zodiac City Outlook","Where each zodiac sign should live in 2027, by our six-dimension city model.","/2027-zodiac-city-outlook/"),
         itemlist_schema("2027 generic #1 city by sign",[f"{s['name']}: {city_ranking(s['slug'])[0][1]['name']}, {city_ranking(s['slug'])[0][1]['state']}" for s in SIGNS],"/2027-zodiac-city-outlook/")))
    body=f"""<h1>Affiliate Disclosure</h1>
<p class="sub">How RealZodiacTest makes money, in plain language.</p>
<h2>Our own products first</h2>
<p>{OFFER['free']} {OFFER['report']} {OFFER['monthly']} {OFFER['yearly']}</p>
<h2>Affiliate links</h2>
<p>As of {LASTMOD}, RealZodiacTest does <strong>not</strong> currently run affiliate links or display advertising: no link on this site earns us a commission, and no ranking, score or city result is influenced by any advertiser or partner. If we add affiliate links in future (for example relocation, travel or astrology products we genuinely use), they will be labelled where they appear, this page will name the programmes, and clicking them will never change your price or your results.</p>
<h2>Editorial independence</h2>
<p>Compatibility scores and city rankings come from the transparent models described on our <a href="/about/">about &amp; method</a> page. They are entertainment, not advice, and they are never sold or adjusted for sponsors. Questions: <a href="mailto:{HELLO}">{HELLO}</a>.</p>"""
    page("/affiliate-disclosure/","Affiliate Disclosure | RealZodiacTest",
         "RealZodiacTest affiliate disclosure: no affiliate links or advertising as of 2026-12-30; revenue is our own Full Report and Pro plans. Rankings are never sponsored.",
         body,0.5)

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
<p>Compatibility scores, Big Three and birth-chart placements, your city #3 match, and the Sun-sign daily horoscope are free without an account. If a paid feature did not unlock after checkout, sign in with the same Google account you paid with and open your <a href="/account/">account page</a> — then email us if it still looks wrong, and we will fix or refund it.</p>"""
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
<p>{OFFER['refund']} See the <a href="/refund-policy/">Refund Policy</a><a href="/affiliate-disclosure/">Affiliate Disclosure</a> for details.</p>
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
<p><strong>Saved city results:</strong> if you use \u201cSave your results\u201d after the city quiz, we store the email you enter with a summary of your result (sign, #3 city and match score) so we can retrieve it for you and, only if you tick the separate opt-in box, send occasional astrology emails. We do not sell this data; email us to delete it.</p>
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
<p class="sub">Compatibility deep reading · birth-chart deep reading · city Top 3. One purchase, permanently viewable here.</p>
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
      html+='<div class="card"><h2>Your city Top 3</h2>'+snap.city.top.slice(0,3).map(function(t,i){{
        var bd=t.breakdown?Object.keys(t.breakdown).map(function(k){{return k.replace("_"," ")+" "+t.breakdown[k]+"%";}}).join(" · "):"";
        return '<p><strong>#'+(i+1)+' '+esc(t.name)+', '+esc(t.state)+' — '+esc(t.score)+'% match.</strong> '+esc(t.desc||"")+(bd?'<br><span class="small">'+esc(bd)+"</span>":"")+"</p>";
      }}).join("")+"</div>";
    }}else{{
      html+='<div class="card"><h2>City match</h2><p>No quiz result was saved before purchase. Take the <a href="/zodiac-city-match/">city quiz</a> free — your #3 match is always revealed free.</p></div>';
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
    page("/report/", "Your Full Report | RealZodiacTest", "Your purchased RealZodiacTest Full Report: compatibility, birth chart, and city Top 3.",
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
    build_sun_moon_rising()
    build_ascendant_compat()
    build_pricing()
    build_sign_hubs()
    build_pairs()
    build_city_pages()
    build_2027_and_disclosure()
    from city_guides import build_city_guides
    build_city_guides(page, faq_html, faq_schema)
    build_lowkd_pages()
    build_legal()
    build_account_report()
    from i18n_pages import build_i18n
    build_i18n(page, compat_widget, faq_html, faq_schema, esc)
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
        "background_color": "#fdfbfe", "theme_color": "#4a2266",
        "icons": [{"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
                  {"src": "/favicon.png", "sizes": "32x32", "type": "image/png"}],
    }
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"generated {len(PAGES)} sitemap pages")

if __name__ == "__main__":
    main()
