#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RealZodiacTest static generator: 134 sitemap pages.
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
LASTMOD = "2027-01-01"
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
<div><h3>Calculators</h3><a href="/tools/">All astrology calculators</a><a href="/birth-chart-calculator/">Birth chart calculator</a><a href="/big-three-calculator/">Big Three calculator</a><a href="/rising-sign-calculator/">Rising sign calculator</a><a href="/moon-sign-calculator/">Moon sign calculator</a><a href="/zodiac-sign-calculator/">Zodiac sign calculator</a><a href="/real-zodiac-test/">Real zodiac test</a><a href="/daily-horoscope/">Daily horoscope</a><a href="/luckiest-zodiac-signs-2027/">Luckiest zodiac signs in 2027</a><a href="/january-2027-horoscope/">January 2027 horoscope</a><a href="/tarot-horoscope-2027/">Tarot horoscope 2027</a><a href="/capricorn-new-moon-january-2027/">Capricorn New Moon January 2027</a><a href="/mars-retrograde-january-2027/">Mars retrograde January 2027</a><a href="https://humandesignchart.online/2027-arcana-calculator/">2027 arcana calculator (sister site)</a><a href="https://humandesignchart.online/matrix-of-destiny-calculator/">Matrix of Destiny chart</a></div>
<div><h3>City Match</h3><a href="/zodiac-city-match/">Cosmic City Match quiz</a><a href="/best-cities-for-fire-signs/">Best cities for fire signs</a><a href="/best-cities-for-earth-signs/">Best cities for earth signs</a><a href="/best-cities-for-air-signs/">Best cities for air signs</a><a href="/best-cities-for-water-signs/">Best cities for water signs</a><a href="/zodiac-signs-perfect-us-cities-ranked/">Every sign's perfect US city, ranked</a><a href="/zodiac-relocation-guide/">Zodiac relocation guide</a><a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a><a href="/where-should-i-live-astrology/">Where should I live? Astrology guide</a><a href="/best-place-to-live-by-zodiac-sign/">Best place to live by zodiac sign</a><a href="/astrocartography-best-place-to-live/">Astrocartography: best place to live</a><a href="/best-state-to-live-by-zodiac-sign/">Best state to live in by zodiac sign</a>{cities}</div>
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
<p class="sub">Your sign plus 18 lifestyle questions, matched against 30 American cities — then stay for the zodiac compatibility test: pick your sign and theirs for an instant score with love, communication, trust, and long-term breakdowns, computed the same way every time.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the free city match quiz →</a></p>
<p class="sub" style="font-size:16px">Free city match quiz · No sign-up · Instant results</p>
<ul class="hero-points"><li>Your #3 city free — #1 best match locked</li><li>All 78 sign pairs</li><li>Real ephemeris birth charts</li></ul></div>
<div>{compat_widget()}</div></section>
<h2>More than a Sun sign: your Big Three</h2>
<p>The zodiac compatibility test between Sun signs is the headline, but your Moon sign decides what you need emotionally and your Rising sign decides how you meet the world. Calculate all three from your real birth moment — true ephemeris, in your browser, nothing uploaded. New to the trio? Start with the <a href="/sun-moon-rising-calculator/">Sun Moon Rising calculator</a>, which explains what each of the three actually does; the Big Three page adds the chart wheel, placements, and aspects.</p>
<p><a class="btn" href="/big-three-calculator/">Calculate my Big Three — free</a> <a class="btn ghost" href="/birth-chart-calculator/">Full birth chart</a></p>
<h2>Which city was made for your sign?</h2>
<p>Our Cosmic City Match blends your sign's traits with 18 lifestyle questions and ranks 30 American cities for you into a Top 3. Your #3 match is free; #1 and #2 stay locked.</p>
<p><a class="btn" href="/zodiac-city-match/">Take the city quiz — free</a></p>
<p>Browse by element: <a href="/best-cities-for-fire-signs/">best cities for fire signs</a> · <a href="/best-cities-for-earth-signs/">earth signs</a> · <a href="/best-cities-for-air-signs/">air signs</a> · <a href="/best-cities-for-water-signs/">water signs</a> — or see <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city, ranked</a> and our <a href="/zodiac-relocation-guide/">zodiac relocation guide</a>.</p>
<h2>Popular compatibility pairings</h2>
<ul>{pair_links}</ul>
<p>Or browse the full <a href="/zodiac-compatibility/">78-pair compatibility matrix</a> — every combination of the twelve signs, scored and explained. The zodiac compatibility test is free and unlimited: run your own pair first, then check the pairings friends keep asking about.</p>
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
    body = f"""<h1>Zodiac Compatibility Test — All 78 Sign Pairs Scored</h1>
<p class="sub">Choose two signs for an instant score with love, communication, trust, and long-term breakdowns — then read the full guide for your pair.</p>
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
<h2>More ways to ask where you should live</h2><p>Not ready for the quiz? Start with the guides: <a href="/where-should-i-live-astrology/">where should I live, by astrology</a> (Sun, Moon and Rising), the <a href="/best-place-to-live-by-zodiac-sign/">best place to live for every zodiac sign</a>, <a href="/astrocartography-best-place-to-live/">astrocartography and the best place to live</a> on your birth map, and the <a href="/best-state-to-live-by-zodiac-sign/">best state to live in by zodiac sign</a>. Each one leads back here, where your #3 city is free.</p>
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
<p>One honest caveat: {esc(top['name'])} can be perfect for {s['name']} and still be wrong for your bank account. Before it goes on a real shortlist, <a href="https://citycost.app/relocation-cost-calculator">run the moving numbers on CityCost</a> — deposits, lease overlap, and what your salary needs to be once you land. Stars first, spreadsheet second, lease last.</p>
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

# ---------------------------------------------------------------- low-KD city intent pages
def build_low_kd_city_pages():
    """Four hand-written city-intent guides (2027-01-01). Generic #1 cities
    come from city_ranking() so they can never drift from the sign pages;
    personal #1/#2 stay locked behind the quiz / Full Report as everywhere."""
    tops = {}
    for s in SIGNS:
        score, city = city_ranking(s["slug"])[0]
        tops[s["slug"]] = (score, city)

    def sign_table(state_col=False):
        rows = ""
        for s in SIGNS:
            score, city = tops[s["slug"]]
            place = esc(city["state"]) if state_col else f"{esc(city['name'])}, {esc(city['state'])}"
            rows += (f'<tr><td>{s["glyph"]} <a href="/{s["slug"]}-city/">{s["name"]}</a></td>'
                     f'<td>{s["element"]}</td><td>{place}</td><td>{score}%</td></tr>')
        head = "Best state (generic)" if state_col else "Best place (generic #1)"
        return (f'<div style="overflow-x:auto"><table><tr><th>Zodiac sign</th><th>Element</th>'
                f'<th>{head}</th><th>Match</th></tr>{rows}</table></div>')

    cta = ('<p><a class="btn" href="/zodiac-city-match/">Take the free quiz — reveal my #3 city free</a> '
           '<a class="btn ghost" href="/pricing/">Full Report $6.99 — unlock #1 &amp; #2</a></p>')
    sign_links = " · ".join(f'<a href="/{s["slug"]}-city/">{s["name"]}</a>' for s in SIGNS)
    cross = ('<p>Keep exploring: <a href="/where-should-i-live-astrology/">where should I live, by astrology</a> · '
             '<a href="/best-place-to-live-by-zodiac-sign/">best place to live by zodiac sign</a> · '
             '<a href="/astrocartography-best-place-to-live/">astrocartography and the best place to live</a> · '
             '<a href="/best-state-to-live-by-zodiac-sign/">best state to live in by zodiac sign</a> · '
             '<a href="/zodiac-relocation-guide/">zodiac relocation guide</a> · '
             '<a href="/zodiac-signs-perfect-us-cities-ranked/">every sign\'s perfect US city, ranked</a></p>')

    # ---- 1. where should I live astrology
    faqs = [
        ("Where should I live according to astrology?",
         "Start with temperament, not a map pin. Your Sun sign describes the life you are trying to build, your Moon sign what home has to feel like at 11 p.m. after a bad day, and your Rising sign how a place meets you socially. Then test real cities against pace, outdoors, career, culture, budget and values. Our <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> does exactly that scoring against 30 US cities: your #3 city is free, and #1 and #2 are in the Full Report ($6.99 one-time) or Pro."),
        ("Can astrology tell me which city to move to?",
         "It can give you a shortlist and a vocabulary for what you need; it cannot check the job market, the rent, or whether you will like February there. Treat any astrological answer — ours included — as entertainment and a starting hypothesis, then visit in the season you would actually live there and price the neighbourhoods you would really rent in."),
        ("Is my Sun sign enough to pick a city?",
         "No. Two people with the same Sun sign routinely need opposite cities, because the Moon sign governs home and refuelling while the Rising sign governs first impressions and social ease. That is why our model weights your own lifestyle answers at 60% and your sign's trait profile at 40%, instead of reading a city straight off your birthday."),
        ("What is the difference between astrocartography and a zodiac city quiz?",
         "Astrocartography maps planetary lines from your exact birth moment across a world map and reads the places those lines cross. A zodiac city quiz like ours scores cities against your sign's temperament plus your stated lifestyle. They answer different questions; our <a href=\"/astrocartography-best-place-to-live/\">astrocartography guide</a> explains how to combine them without pretending one is the other."),
    ]
    body = f"""<h1>Where Should I Live? Astrology's Answer, Without the Guesswork</h1>
<p class="sub">"Where should I live?" is the most practical question people bring to a birth chart — and the one most often answered with a single city name and no reasoning. This guide shows the reasoning: which parts of your chart speak to place, which six things a city has to get right, and how to turn a vague restlessness into a shortlist you can actually visit.</p>
{cta}
<h2>Three signs, three different questions about place</h2>
<p>Most "best city for your sign" lists read one sign and stop. That is like choosing a house from a photograph of the front door. In practice, three placements answer three different relocation questions, and they frequently disagree — which is useful information, not a contradiction.</p>
<p><strong>Your Sun sign is the direction.</strong> It describes what you are trying to become and the kind of life that makes you feel like yourself: the Aries need for momentum and open horizons, the Virgo need to be useful inside a system that works, the Sagittarius need for room to roam. A city that starves the Sun sign can be perfectly pleasant and still feel like a waiting room. When people say "this place is fine, I just can't grow here," it is usually the Sun sign talking.</p>
<p><strong>Your Moon sign is the refuelling.</strong> It governs home, mood and what you need after a bad day: a Taurus Moon wants food, texture and nobody asking questions; a Gemini Moon wants to talk the day into a story; a Cancer Moon wants one trusted person and a door that closes. Relocation advice that ignores the Moon sign produces the classic mistake — the exciting city you loved for a long weekend and cannot sleep in by month three. If you do not know yours, the <a href="/moon-sign-calculator/">Moon sign calculator</a> takes ten seconds, and the <a href="/big-three-calculator/">Big Three calculator</a> gives you all three placements at once.</p>
<p><strong>Your Rising sign is the handshake.</strong> It colours how strangers meet you and how easily a new place lets you in. A Leo Rising tends to find the room quickly anywhere; a Scorpio Rising may need a smaller, denser community where trust can compound. Neither is better — they just point at different sizes of city and different speeds of social life.</p>
<h2>The six things a city has to get right</h2>
<p>Temperament only becomes a decision when it meets measurable city traits. Our Cosmic City Match scores 30 US cities on six dimensions, and you can run the same test mentally on any shortlist, astrology or not. <strong>Pace</strong>: does the city's default speed energise you or grind you down by Thursday? <strong>Outdoors</strong>: is nature a daily walk or a two-hour drive you will make twice a year? <strong>Career</strong>: does the local economy reward the work you actually do, at the ambition level you actually have? <strong>Culture</strong>: nightlife, food, art and weirdness, at the dosage you will use rather than admire. <strong>Budget</strong>: not "is it cheap" but "does the cost leave room for the life you moved there to live." <strong>Values</strong>: whether the local default settings — politics, family norms, openness to newcomers — let you relax or keep you braced.</p>
<p>The honest astrological move is to let your chart set the weights and let the cities supply the facts. A Capricorn with a Pisces Moon, for example, may weight career like a Capricorn and still need water, quiet and a soft landing at home; a ranking that only reads "Capricorn" will send them to a concrete capital and wonder why they are miserable. That is why the <a href="/zodiac-city-match/">free city quiz</a> blends your 18 lifestyle answers (60%) with your sign's trait profile (40%) and reveals your #3 match free — the personal ranking regularly reorders the generic one, and that reordering is the point.</p>
<h2>A worked way to use this</h2>
<p>First, read your sign's generic guide — {sign_links} — and note what it says your sign needs, not just which city won. Second, check the element guides (<a href="/best-cities-for-fire-signs/">fire</a>, <a href="/best-cities-for-earth-signs/">earth</a>, <a href="/best-cities-for-air-signs/">air</a>, <a href="/best-cities-for-water-signs/">water</a>) to see whether your Moon sign's element pulls toward a different kind of place. Third, take the quiz answering for the life you want, not the one you have; aspirational answers are data about direction. Fourth, take the resulting shortlist seriously enough to test it: visit in the worst season, ride the commute, price real rentals, and read our <a href="/zodiac-relocation-guide/">zodiac relocation guide</a> before signing anything. If you want the full picture — your #1 best match and #2 runner-up with the six-dimension breakdown for each — that is the Full Report at $6.99 one-time, or Pro if you are comparing cities for two people.</p>
<h2>Three mistakes that make astrology look useless</h2>
<p><strong>Moving to your holiday.</strong> The city that restores you for four days is often the opposite of the city that sustains you for four years; the Moon sign usually knows the difference even when the itinerary does not. <strong>Copying a celebrity's chart.</strong> A famous person's "power city" reflects their birth moment and their resources, not yours. <strong>Asking the chart to overrule arithmetic.</strong> If the rent eats the life, no planetary line fixes it. Astrology is at its best here as a structured way to ask what you need — and at its worst as a permission slip to skip the spreadsheet.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/where-should-i-live-astrology/",
         "Where Should I Live? Astrology Guide to Your Best City | RealZodiacTest",
         "Where should you live, according to astrology? Sun, Moon and Rising signs, the six city dimensions that matter, and the free quiz that reveals your #3 city match.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Where Should I Live? Astrology Guide", "How Sun, Moon and Rising signs plus six city dimensions point to where you should live.", "/where-should-i-live-astrology/")))

    # ---- 2. best place to live by zodiac sign
    faqs = [
        ("What is the best place to live for each zodiac sign?",
         "In our six-dimension model the generic #1 places are: " + "; ".join(f"{s['name']} — {tops[s['slug']][1]['name']}, {tops[s['slug']][1]['state']}" for s in SIGNS) + ". These are sign-only rankings; your personal ranking blends your lifestyle answers (60%) with your sign (40%) in the <a href=\"/zodiac-city-match/\">free Cosmic City Match quiz</a>, where your #3 city is free and #1/#2 are in the Full Report ($6.99 one-time) or Pro."),
        ("Why do several signs share the same best place?",
         "Because cities score on six dimensions at once, and different temperaments can arrive at the same city for different reasons — Nashville, for instance, leads for Taurus, Cancer and Libra in our model, but on different strengths each time. The per-sign guides linked in the table show the dimension-by-dimension reasoning."),
        ("Is the best place for my sign the best place for me?",
         "Not necessarily. The table reads your Sun sign only. Your Moon sign, Rising sign, budget, job and family all move the answer, which is why the quiz weights your own answers at 60%. Treat the generic #1 as a starting hypothesis, then test it against your real shortlist."),
        ("What if my best place is outside the United States?",
         "Our model currently scores 30 US cities, so the table cannot name a winner in Lisbon or Melbourne. The underlying needs still travel: read your sign's guide for the pace, outdoors, culture and values profile, then look for the city abroad that matches that profile — and use the <a href=\"/astrocartography-best-place-to-live/\">astrocartography guide</a> for the planetary-line view of the wider map."),
    ]
    body = f"""<h1>Best Place to Live by Zodiac Sign — All 12 Signs</h1>
<p class="sub">Every sign has a place where its temperament stops fighting the environment. Below is the best place to live for each zodiac sign in our six-dimension model — pace, outdoors, career, culture, budget and values scored from each sign's trait profile against 30 US cities — with the reasoning one click away in each sign's guide.</p>
{cta}
<h2>The table: best place for every sign</h2>
{sign_table()}
<p>Read the match percentages as closeness of fit, not as a grade for the city. Gemini and Virgo each have a city that matches their generic profile on essentially every dimension (Chicago and Charlotte respectively, both 100%), while Taurus's best generic fit, Nashville at 83%, simply means no city in our thirty is a perfect Taurus shape — the personal ranking, which counts your own answers, is where Taurus usually finds a closer match. A lower percentage is an invitation to personalise, not a verdict on the sign.</p>
<h2>Why the same city wins for different signs</h2>
<p>Nashville leads for Taurus, Cancer and Libra; Chicago for Gemini and Scorpio; Washington, D.C. for Leo and Capricorn. That looks like a bug until you look at the dimensions. Nashville wins for Taurus on comfort, food and a pace that does not hurry anyone; for Cancer on warmth, music-as-home and neighbourhood-scale belonging; for Libra on social ease, beauty and a scene that rewards showing up well-dressed. Same pin on the map, three different cities depending on who is living there. Chicago does the same trick at higher speed — Gemini gets density, transit and endless conversation, Scorpio gets depth, seriousness and a city that does not perform friendliness it does not mean. This is also why copying another sign's winner rarely works: you would be importing their reasons along with their address.</p>
<h2>Reading your row properly</h2>
<p>Your row is a hypothesis about your Sun sign, and the guide behind it — start from {sign_links} — explains what your sign needs, which city leads, and which kind of place quietly drains it. But a birth chart is not one sign. If your Moon sign sits in a different element, home may pull toward a different row entirely: the Aries Sun with a Cancer Moon who "should" love Austin may in fact need Nashville's softness at night and Austin's momentum by day, and the right answer might be a third city that splits the difference. The element guides — <a href="/best-cities-for-fire-signs/">fire</a>, <a href="/best-cities-for-earth-signs/">earth</a>, <a href="/best-cities-for-air-signs/">air</a>, <a href="/best-cities-for-water-signs/">water</a> — are the quickest way to feel that pull, and <a href="/zodiac-signs-perfect-us-cities-ranked/">every sign's perfect US city, ranked</a> puts the twelve winners side by side with more context.</p>
<p>Then make it personal. The <a href="/zodiac-city-match/">Cosmic City Match quiz</a> asks 18 lifestyle questions, blends your answers (60%) with your sign (40%), and reveals your #3 city free with its match score. Your #1 best match and #2 runner-up, with the six-dimension breakdown showing exactly why each city fits you, are in the Full Report ($6.99 one-time, no subscription) or Pro. If a partner is part of the move, run the quiz twice and compare shortlists before comparing leases — two Top 3s that share a city are worth more than either person's perfect score alone, and our <a href="/zodiac-compatibility/">compatibility test</a> covers the other half of that conversation.</p>
<h2>What this table cannot do</h2>
<p>It cannot see your job, your family, your visa, your health, or the fact that you hate humidity with a passion no chart predicted. It scores 30 US cities, so it is silent about everywhere else on Earth. And it is entertainment built on a transparent model, not relocation advice. Use it the way you would use a good friend who knows your temperament: let it nominate, then go and check. Visit in the season you would actually live there, price the streets you would actually rent on, and read the <a href="/zodiac-relocation-guide/">relocation guide</a> before the deposit.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/best-place-to-live-by-zodiac-sign/",
         "Best Place to Live by Zodiac Sign — All 12 Signs | RealZodiacTest",
         "The best place to live for each zodiac sign, scored on pace, outdoors, career, culture, budget and values — plus the free quiz that personalises your ranking (#3 free).",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Best Place to Live by Zodiac Sign", "Generic #1 city for all 12 zodiac signs in a six-dimension model.", "/best-place-to-live-by-zodiac-sign/"),
             itemlist_schema("Best place to live by zodiac sign", [f"{s['name']}: {tops[s['slug']][1]['name']}, {tops[s['slug']][1]['state']}" for s in SIGNS], "/best-place-to-live-by-zodiac-sign/")))

    # ---- 3. astrocartography best place to live
    faqs = [
        ("What is astrocartography?",
         "Astrocartography is a branch of astrology that projects your birth chart onto a world map. For the exact moment and place you were born, it draws lines where each planet was rising, setting, culminating or anti-culminating, and reads the places those lines pass through as zones where that planet's themes run stronger for you."),
        ("Which astrocartography line is best for living somewhere?",
         "There is no single best line; it depends what you want more of. Venus and Jupiter lines are traditionally read as ease, pleasure and opportunity, Moon lines as home and belonging, Sun lines as visibility and vitality, and Saturn lines as discipline, work and lessons — rewarding for some people, heavy for others. Astrologers usually look at lines within a few hundred miles of a place, not only exact crossings."),
        ("Do I need my birth time for astrocartography?",
         "Yes. The lines are calculated from the exact birth moment and birthplace, so an unknown or rounded birth time moves them. If you do not know your birth time, a temperament-based approach — your Sun sign plus your lifestyle, as in our <a href=\"/zodiac-city-match/\">city quiz</a> — is more honest than a map built on a guessed hour."),
        ("Is the Cosmic City Match quiz astrocartography?",
         "No, and we would rather say so plainly. The quiz scores 30 US cities against your sign's temperament and your 18 lifestyle answers (your #3 city free; #1 and #2 in the Full Report, $6.99 one-time). It draws no planetary lines. Many people use both: astrocartography for the wide map, the quiz for which real city fits their daily life."),
    ]
    body = f"""<h1>Astrocartography: Finding the Best Place to Live on Your Birth Map</h1>
<p class="sub">Astrocartography promises the most seductive answer in astrology: a map of the world with your name on the good parts. Used well, it is a genuinely interesting lens on place. Used carelessly, it sends people to a line on a map with no job, no community and a winter they never checked. Here is how it works, which lines people actually look for, and how to combine it with the practical question of where you would enjoy Tuesday.</p>
{cta}
<h2>What an astrocartography map actually shows</h2>
<p>Cast a birth chart and you get the sky from one spot: which planets were rising in the east, setting in the west, overhead, or underfoot at your birth minute. Astrocartography asks the obvious follow-up — where else on Earth would that same sky have looked like that? For each planet it draws four lines across a world map: the Ascendant line, where the planet was rising; the Descendant line, where it was setting; the Midheaven (MC) line, where it culminated overhead; and the Imum Coeli (IC) line, where it sat at the bottom of the sky. Stand near a line, the theory goes, and that planet's themes get louder in your life there — not because the place changes, but because you meet it through that part of your chart.</p>
<p>Two consequences follow. First, the map is only as good as the birth data: it needs your birth date, exact time and birthplace, the same inputs as a <a href="/birth-chart-calculator/">birth chart</a>, and a guessed birth hour quietly redraws every line. Second, lines are zones, not laser beams. Practitioners typically read an orb of a few hundred miles either side, wider for the slower planets, which means most countries contain several influences at once and "my Jupiter line runs through it" is the beginning of a reading, not the end of one.</p>
<h2>The lines people look for when choosing where to live</h2>
<p><strong>Venus lines</strong> are the classic "love and ease" lines — traditionally read as places where relationships, pleasure, beauty and being liked come more naturally. <strong>Jupiter lines</strong> carry the reputation for opportunity, growth and lucky breaks, and are the ones people chase for career moves. <strong>Moon lines</strong> speak to home, family and emotional belonging; many people who feel inexplicably settled in a place they had no reason to love find a Moon line nearby. <strong>Sun lines</strong> are read as visibility and vitality — good for being seen, less obviously good for resting. <strong>Saturn lines</strong> are the honest ones: discipline, structure, work that counts, and lessons that do not let you wriggle. Some people build their best years on a Saturn line; nobody describes it as effortless. Mars lines get read as drive and friction in equal measure, Mercury lines as study, writing and commerce, and the outer planets — Uranus, Neptune, Pluto — as the slower, stranger weather of reinvention, dissolution and power.</p>
<p>The angle matters as much as the planet. An MC line is read through career and public life, an IC line through home and roots, an Ascendant line through identity and how you come across, a Descendant line through partners and the people a place sends you. A Venus Descendant line and a Venus MC line are both "Venus", but one is about who you meet and the other about what you make.</p>
<h2>What astrocartography cannot tell you</h2>
<p>It cannot tell you whether you can afford the place, whether your work exists there, whether the climate suits your body, or whether you will like the daily texture — the pace, the food, the way strangers behave. A Jupiter line through a city whose cost of living eats your income is not an opportunity; it is an expensive anecdote. This is the gap our own tool is built to fill, and we would rather be explicit about the boundary: the <a href="/zodiac-city-match/">Cosmic City Match quiz</a> is <em>not</em> astrocartography. It draws no planetary lines. It scores 30 US cities on pace, outdoors, career, culture, budget and values against your sign's temperament and your own lifestyle answers, reveals your #3 city free, and puts #1 and #2 with full breakdowns in the Full Report ($6.99 one-time) or Pro.</p>
<h2>Combining the map with the temperament</h2>
<p>The strongest relocation shortlists usually come from running both lenses and keeping only the overlap. Use astrocartography for the wide map: which regions carry the themes you want more of in the next chapter — belonging (Moon), opportunity (Jupiter), ease (Venus), serious work (Saturn)? Then use temperament for the shortlist: of the real cities in those regions, which match your sign's needs and your actual life? Our per-sign guides — {sign_links} — give the temperament profile, the <a href="/best-place-to-live-by-zodiac-sign/">best place by zodiac sign</a> table gives the generic winners, and <a href="/where-should-i-live-astrology/">where should I live, by astrology</a> walks through the Sun/Moon/Rising side of the decision. Where the map and the temperament agree, visit. Where they disagree, believe the visit.</p>
<p>And keep the hierarchy straight: chart first for direction, spreadsheet second for feasibility, aeroplane third for truth. No line on any map outranks a month spent living somewhere in its worst season. Astrocartography is entertainment with a long tradition and a real internal logic; it is not a relocation guarantee, and anyone who sells it as one is selling the map, not the territory.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/astrocartography-best-place-to-live/",
         "Astrocartography — Best Place to Live by Your Birth Map | RealZodiacTest",
         "How astrocartography finds the best place to live: Venus, Jupiter, Moon and Saturn lines explained, what the map cannot tell you, and the free city quiz that fills the gap.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Astrocartography and the Best Place to Live", "Planetary lines, birth-time requirements, and combining astrocartography with temperament.", "/astrocartography-best-place-to-live/")))

    # ---- 4. best state to live by zodiac sign
    state_rows = {}
    for s in SIGNS:
        score, city = tops[s["slug"]]
        state_rows.setdefault(city["state"], []).append((s, score, city))
    faqs = [
        ("What is the best state to live in for each zodiac sign?",
         "Reading the generic #1 city for each sign up to state level: " + "; ".join(f"{s['name']} — {tops[s['slug']][1]['state']} ({tops[s['slug']][1]['name']})" for s in SIGNS) + ". Your personal ranking can land in a different state once your lifestyle answers count for 60% — the <a href=\"/zodiac-city-match/\">free quiz</a> reveals your #3 city free, with #1 and #2 in the Full Report ($6.99 one-time) or Pro."),
        ("Which state suits the most zodiac signs?",
         "Tennessee, in our model: Nashville is the generic #1 for Taurus, Cancer and Libra, three different temperaments arriving at the same city for different reasons. Illinois (Chicago for Gemini and Scorpio) and Washington, D.C. (Leo and Capricorn — a district, not a state) follow with two signs each."),
        ("Is choosing a state by zodiac sign enough?",
         "No — a state is a container, not a lifestyle. Two cities in the same state can differ more than two cities across a state line, and taxes, climate, healthcare and family do not read horoscopes. Use the sign-to-state match as a shortlist, then choose the city, then the neighbourhood, with real numbers."),
        ("Why is Washington, D.C. in a list of states?",
         "Because it is the generic #1 city for Leo and Capricorn in our 30-city model, and leaving it out would misreport the ranking. We label it as the district it is; if you need a state proper, the per-sign guides and the personalised quiz will surface the next-best fits."),
    ]
    body = f"""<h1>Best State to Live in by Zodiac Sign</h1>
<p class="sub">Sometimes the question is not which city but which state — for the taxes, the climate, the family gravity, or simply because "somewhere in Tennessee" is as specific as the daydream has got. Here is the best state to live in for each zodiac sign, read honestly from our city model, with the city that earned it named every time.</p>
{cta}
<h2>The table: best state for every sign</h2>
{sign_table(state_col=True)}
<p>A note on method, because it matters: we score cities, not states. The state above is simply where each sign's generic #1 city sits — Nashville puts Tennessee at the top for Taurus, Cancer and Libra; Chicago does the same for Illinois with Gemini and Scorpio; Washington, D.C., which is a district and not a state, leads for Leo and Capricorn and is labelled as itself rather than quietly reassigned to Maryland or Virginia. If your heart is set on a state that appears nowhere in the table, that does not make it wrong for you; it means none of our 30 scored cities there is any sign's generic winner, which is a statement about the model as much as about the state.</p>
<h2>Why Tennessee keeps winning</h2>
<p>Three signs, three different Tennessees. Taurus gets Nashville's comfort economy — food, music, unhurried pace, a cost of living that still leaves room for pleasure. Cancer gets the belonging: neighbourhood scale, warmth as a default setting, a city that feels like being taken in rather than processed. Libra gets the social surface — a scene that rewards showing up, looking well and knowing people, without New York's price of admission. The lesson generalises: a state "suits" a sign through a specific city and a specific set of dimensions, and the per-sign guides ({sign_links}) show the dimension-by-dimension reasoning so you can tell whether the reasons are your reasons.</p>
<h2>A state is a container, not a lifestyle</h2>
<p>Here is the trap in every "best state for your sign" list, including this one: nobody lives in a state. You live in a neighbourhood, a commute, a climate zone and a rent. Austin and a small West Texas town share a state and almost nothing else; the same is true of Chicago and downstate Illinois, or Seattle and Spokane. So use the table in the right order. First the sign-to-state match nominates a region. Then the city decides the daily texture — pace, outdoors, career, culture — which is exactly what our six-dimension model scores. Then the unglamorous state-level facts get their vote: income and property taxes, healthcare access, weather you can actually tolerate in February and August, distance from the people you would fly home to. Astrology that refuses to share the decision with arithmetic is not guidance; it is decoration.</p>
<p>The personalised version of this page is the <a href="/zodiac-city-match/">Cosmic City Match quiz</a>: 18 lifestyle questions, your answers weighted at 60% against your sign's 40%, 30 US cities scored, your #3 city revealed free. Plenty of people discover their personal #1 sits in a state their sign's generic table never mentioned — usually because their Moon sign, budget or career answers pull harder than their Sun sign does. The full Top 3 with six-dimension breakdowns is in the Full Report ($6.99 one-time, no subscription) or Pro, and if two of you are choosing a state together, comparing two Top 3 lists beats arguing from two horoscopes.</p>
<h2>Choosing between two states your chart likes</h2>
<p>When the shortlist narrows to two, stop asking which state is "better for your sign" and ask which life each state makes easy. Write the ordinary week in both places: the work, the weather, the people within an hour, the money left at month's end. Read the <a href="/best-place-to-live-by-zodiac-sign/">best place by zodiac sign</a> guide for the city-level view, <a href="/where-should-i-live-astrology/">where should I live, by astrology</a> for the Sun/Moon/Rising framework, and the <a href="/zodiac-relocation-guide/">relocation guide</a> for the practical sequence. Then visit both in their worst season. The chart nominates; the visit decides.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/best-state-to-live-by-zodiac-sign/",
         "Best State to Live in by Zodiac Sign — All 12 Signs | RealZodiacTest",
         "The best state to live in for each zodiac sign, from each sign's generic #1 city — Tennessee leads for three signs. Plus the free quiz that personalises your ranking.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Best State to Live in by Zodiac Sign", "State-level reading of each sign's generic #1 city, with method and caveats.", "/best-state-to-live-by-zodiac-sign/"),
             itemlist_schema("Best state to live in by zodiac sign", [f"{s['name']}: {tops[s['slug']][1]['state']}" for s in SIGNS], "/best-state-to-live-by-zodiac-sign/")))


def build_2027_horoscope_pages():
    """Three hand-written 2027 horoscope/tarot guides (2027-01-01).
    Entertainment/reflection only; no outcome promises. Personal city
    #1/#2 stay locked; only Full Report $6.99 one-time is quoted."""
    cta = ('<p><a class="btn" href="/zodiac-city-match/">Take the free quiz — reveal my #3 city free</a> '
           '<a class="btn ghost" href="/pricing/">Full Report $6.99 one-time — unlock #1 &amp; #2</a></p>')
    cross = ('<p>Keep exploring: <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a> · '
             '<a href="/january-2027-horoscope/">January 2027 horoscope</a> · '
             '<a href="/capricorn-new-moon-january-2027/">Capricorn New Moon January 2027</a> · '
             '<a href="/mars-retrograde-january-2027/">Mars retrograde January 2027</a> · '
             '<a href="/tarot-horoscope-2027/">tarot horoscope 2027</a> · '
             '<a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> · '
             '<a href="/daily-horoscope/">daily horoscope</a> · '
             '<a href="/zodiac-relocation-guide/">zodiac relocation guide</a></p>')

    # ---- 1. luckiest zodiac signs 2027
    faqs = [
        ("Which zodiac sign is the luckiest in 2027?",
         "In the Jupiter-based reading used on this page, Leo has the loudest first half of 2027 and Virgo the strongest second half, because Jupiter — the planet astrologers associate with expansion and opportunity — spends the first part of the year in Leo and moves into Virgo around 26 July 2027. That is an entertainment ranking, not a guarantee: no sign is promised money, love or an easy year."),
        ("Why does the luckiest sign change halfway through 2027?",
         "Because the headline transit changes address. While Jupiter is in Leo, fire and air signs get the easier angles; once it enters Virgo, earth and water signs do. A single annual winner hides that handover, which is why this page ranks all twelve signs but also tells you which half of the year is yours to use."),
        ("Does a lucky year mean I should move city in 2027?",
         "It can be a good prompt to ask the question, never a reason on its own. If a move is already on your mind, test real cities against pace, outdoors, career, culture, budget and values. Our <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> reveals your #3 city free; your #1 best match and #2 runner-up are in the Full Report ($6.99 one-time)."),
        ("What if my sign ranks near the bottom?",
         "Read it as 'quieter spotlight', not 'bad year'. The signs at the bottom of this list mostly face Jupiter from across the wheel, which astrologers read as growth through negotiation and other people rather than solo expansion. Plenty of good years are built that way, and none of this overrides your actual choices, health or finances."),
    ]
    body = f"""<h1>Luckiest Zodiac Signs in 2027: All 12 Ranked — and Where to Live</h1>
<p class="sub">Every January the internet crowns one luckiest sign and quietly forgets the other eleven. 2027 does not cooperate with that format. Jupiter, the planet astrologers link with growth, confidence and doors opening, spends the first half of the year in Leo and then — around 26 July — moves into Virgo. So 2027 has two luck seasons, two different casts of winners, and a handover in midsummer that matters more than any single ranking. Here is all twelve signs ranked, which half of the year belongs to you, and what to do with a lucky streak besides wait for it.</p>
{cta}
<h2>How this ranking works (and what it cannot do)</h2>
<p>The logic is simple and openly traditional. A sign hosting Jupiter is read as getting the headline year: more visibility, more appetite, more chances to say yes to bigger things. Signs in the same element get the friendly trine angle; signs one element over get the helpful sextile; signs opposite get the friction angle, where growth arrives through partners, rivals and negotiation rather than applause. While Jupiter is in Leo, that favours fire first and air second. Once Jupiter enters Virgo, the same geometry favours earth first and water second. The table below blends both halves into one order, but the column that really matters is <em>when</em> — a sign ranked fifth with its season in spring should move in spring, not wait politely for December.</p>
<p>What this cannot do is promise outcomes. Astrology here is entertainment and a reflection tool, not a forecast of income, health or romance, and a 'lucky' transit has never paid anyone's rent. Read your ranking as a suggestion about where effort might meet less resistance, then let budgets, contracts and common sense make the actual decisions.</p>
<h2>The full ranking: all 12 signs</h2>
<div style="overflow-x:auto"><table><tr><th>Rank</th><th>Sign</th><th>Your luck window</th><th>Why, in one line</th></tr>
<tr><td>1</td><td>♌ <a href="/leo-city/">Leo</a></td><td>Jan–late Jul</td><td>Jupiter in your sign: visibility, confidence, creative appetite.</td></tr>
<tr><td>2</td><td>♍ <a href="/virgo-city/">Virgo</a></td><td>Late Jul onwards</td><td>Jupiter arrives in your sign: systems, health routines and work that finally scales.</td></tr>
<tr><td>3</td><td>♐ <a href="/sagittarius-city/">Sagittarius</a></td><td>Jan–late Jul</td><td>Fire trine plus Jupiter is your traditional ruler: travel, study, bigger horizons.</td></tr>
<tr><td>4</td><td>♉ <a href="/taurus-city/">Taurus</a></td><td>Late Jul onwards</td><td>Earth trine to Virgo: steady gains, better routines, pleasure with a plan.</td></tr>
<tr><td>5</td><td>♈ <a href="/aries-city/">Aries</a></td><td>Jan–late Jul</td><td>Fire trine to Leo: momentum, sport, romance and projects that need a starter.</td></tr>
<tr><td>6</td><td>♑ <a href="/capricorn-city/">Capricorn</a></td><td>Late Jul onwards</td><td>Earth trine to Virgo: career structure, credentials, long games paying off.</td></tr>
<tr><td>7</td><td>♊ <a href="/gemini-city/">Gemini</a></td><td>Jan–late Jul</td><td>Sextile from Leo: audiences, ideas and a social calendar that feeds work.</td></tr>
<tr><td>8</td><td>♋ <a href="/cancer-city/">Cancer</a></td><td>Late Jul onwards</td><td>Sextile from Virgo: home improvements, family logistics, gentler daily life.</td></tr>
<tr><td>9</td><td>♎ <a href="/libra-city/">Libra</a></td><td>Jan–late Jul</td><td>Sextile from Leo: partnerships, parties and being seen in the right rooms.</td></tr>
<tr><td>10</td><td>♏ <a href="/scorpio-city/">Scorpio</a></td><td>Late Jul onwards</td><td>Sextile from Virgo: research, recovery and quiet financial housekeeping.</td></tr>
<tr><td>11</td><td>♒ <a href="/aquarius-city/">Aquarius</a></td><td>Jan–late Jul, with friction</td><td>Opposite Jupiter in Leo: growth through collaborators and honest negotiation.</td></tr>
<tr><td>12</td><td>♓ <a href="/pisces-city/">Pisces</a></td><td>Late Jul onwards, with friction</td><td>Opposite Jupiter in Virgo: growth through boundaries, rest and saying no kindly.</td></tr>
</table></div>
<h2>First half: the fire-and-air season (January to late July)</h2>
<p><strong>Leo</strong> gets the marquee. Jupiter in your sign is traditionally the year of being noticed without having to shout — but Leos rarely need encouragement to shout, so the useful version of this transit is editing: one big creative bet, one public role, one room where you actually want the spotlight. The risk is classic Jupiter excess, spending confidence (and money) faster than the year replenishes it. <strong>Sagittarius</strong>, ruled by Jupiter in the traditional scheme, gets the trine and the temperament to use it: courses, publishing, long journeys and any plan that makes your world physically larger. <strong>Aries</strong> gets the same fire trine in a more physical key — competition, desire, launching the thing instead of perfecting the pitch deck. If you are Aries and have been waiting for permission, the first half of 2027 is as close as astrology gets to a green light, which still does not replace checking the numbers.</p>
<p>The air signs get the sextile, the 'helpful friend' angle. <strong>Gemini</strong> benefits through audiences: writing, teaching, broadcasting, any work where being interesting in public compounds. <strong>Libra</strong> benefits through people: introductions, partnerships and social proof, with the caveat that every yes to a room is a no to a quiet evening you may need. <strong>Aquarius</strong> sits opposite Jupiter, which is not the punishment it sounds like. Opposition years tend to grow you through other people — a partner, a rival, a client who demands more than you planned to give. Aquarians who negotiate honestly instead of performing detachment usually come out of this transit with a bigger life and better contracts.</p>
<h2>Second half: the earth-and-water season (late July onwards)</h2>
<p>When Jupiter enters <strong>Virgo</strong> around 26 July, the year's luck changes texture from applause to improvement. Virgo's headline season is about systems that finally work: the routine, the workflow, the health habit, the skill practised daily until it looks like talent. It is less photogenic than Leo's season and often more durable, because what Virgo builds in late 2027 is still standing in 2028. <strong>Taurus</strong> gets the earth trine and with it a steadier kind of expansion — income from craft, a home that works better, pleasure budgeted rather than binged. <strong>Capricorn</strong> gets the same trine pointed at career: credentials, structures, a reputation that starts compounding. Capricorns should treat the autumn as application season for anything with a long payoff.</p>
<p><strong>Cancer</strong> and <strong>Scorpio</strong> receive the sextile from Virgo, and for water signs that is a genuinely kind angle: practical help arriving in emotional territory. Cancer's version is domestic — a move, a renovation, family logistics that finally resolve. Scorpio's is quieter: research, therapy, debt and paperwork handled behind the scenes, the kind of luck nobody applauds and everybody benefits from. <strong>Pisces</strong>, opposite Jupiter in Virgo, gets the friction seat for the second half. The traditional reading is growth through boundaries: rest defended, commitments audited, compassion with a calendar attached. Pisceans who protect their energy in late 2027 usually find the year kinder than the ranking suggests.</p>
<h2>A lucky year is a good year to change cities</h2>
<p>Notice what the two seasons have in common: both are about environment. Leo's half rewards being seen in the right place; Virgo's half rewards living inside systems that work. If you have been vaguely planning a move, 2027 is a reasonable year to stop being vague — fire and air signs front-load the search into spring, earth and water signs use the autumn, and everyone should visit a shortlisted city in the season they would actually live there. Our <a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> walks through each sign's starting point for a move, and the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> scores 30 US cities against your sign and your own lifestyle answers: your #3 match is revealed free, and your #1 best match and #2 runner-up, with the six-dimension breakdown, are in the Full Report ($6.99 one-time). A ranking like this page can nominate a season; only your answers can nominate a city.</p>
<p>And if a move is genuinely on the table this year, do the unglamorous part early: <a href="https://citycost.app/">check what your shortlisted city would actually cost you</a> month to month, not just on moving day. Curious whether your personality agrees with your sign? <a href="https://mbticity.com/quiz/">MBTI City's quiz</a> ranks cities by how you are wired instead — your #3 there is free to see, too.</p>
<p>For the month-by-month texture, start with the <a href="/january-2027-horoscope/">January 2027 horoscope</a>, and if you prefer your symbolism in card form, the <a href="/tarot-horoscope-2027/">tarot horoscope for 2027</a> gives every sign a card to reflect with. Luck, in the end, is mostly timing plus preparation. 2027 hands each sign a different timing. The preparation is still yours.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/luckiest-zodiac-signs-2027/",
         "Luckiest Zodiac Signs in 2027: All 12 Ranked — and Where to Live | RealZodiacTest",
         "The luckiest zodiac signs in 2027, all 12 ranked: Jupiter in Leo favours fire and air signs first, then Virgo season favours earth and water. Plus where to live in your lucky year.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Luckiest Zodiac Signs in 2027", "All 12 signs ranked by Jupiter's 2027 move from Leo to Virgo, with each sign's luck window.", "/luckiest-zodiac-signs-2027/"),
             itemlist_schema("Luckiest zodiac signs in 2027", ["Leo", "Virgo", "Sagittarius", "Taurus", "Aries", "Capricorn", "Gemini", "Cancer", "Libra", "Scorpio", "Aquarius", "Pisces"], "/luckiest-zodiac-signs-2027/")))

    # ---- 2. january 2027 horoscope
    faqs = [
        ("What are the key astrology dates in January 2027?",
         "The dates commonly listed for January 2027 are Capricorn season for most of the month, a New Moon around 7 January, the Sun's move into Aquarius around 19–20 January, and a Full Moon in Leo around 22 January. Exact times depend on your time zone, and this page is entertainment, not an ephemeris — check a trusted calendar before planning anything that depends on the precise hour."),
        ("Is January 2027 a good month to sign contracts or move house?",
         "Astrologers commonly flag this stretch — with Mars in its retrograde season around the turn of the year — as a time to slow down on signatures, launches and moves, and to re-read the small print. Treat that as a prompt for ordinary diligence rather than a ban: if a contract or a lease is right, verify it properly and sign it; if it feels rushed, January is a fine month to ask for a week."),
        ("How is this different from the daily horoscope?",
         "This page is the month's map: themes, key dates and one best move per sign. The <a href=\"/daily-horoscope/\">daily horoscope</a> is the day's weather, read from today's Sun and Moon against your sign. Use the month to choose direction and the day to choose timing."),
        ("Which sign has the best January 2027?",
         "Capricorn owns the first three weeks by season, and Leo gets the month's loudest moment at the Full Moon around 22 January. Beyond that, 'best' depends on what you are trying to do — the per-sign notes below say where each sign's effort meets the least resistance."),
    ]
    body = f"""<h1>January 2027 Horoscope for All 12 Signs: Key Dates and Best Moves</h1>
<p class="sub">January 2027 starts in Capricorn's boardroom and ends under a Leo Full Moon, which is about as clear a plot as a month gets: build the structure first, then take the bow. Below are the dates astrologers commonly list for the month, what each sign should do with them, and the one caution worth repeating — this is a retrograde-season month for Mars, so signatures and house moves deserve a slower pen than usual. Entertainment and reflection, as always; your calendar and your contracts outrank any horoscope.</p>
{cta}
<h2>Key dates in January 2027</h2>
<p><strong>1–19 January: Capricorn season.</strong> The Sun in Capricorn sets the month's opening tone — budgets, goals, foundations, the unglamorous work that makes the rest of the year possible. New Year's resolutions made in this window tend to be the practical kind, which is why they survive February. <strong>Around 7 January: New Moon.</strong> The commonly listed New Moon falls in Capricorn's territory, making it the month's natural reset point for money, work and long-term plans: set one measurable intention rather than twelve poetic ones — our <a href="/capricorn-new-moon-january-2027/">Capricorn New Moon January 2027</a> guide walks through exactly how, sign by sign. <strong>Around 19–20 January: the Sun enters Aquarius.</strong> The mood loosens from structure to experiment — friends, networks, technology and ideas that do not fit the spreadsheet. <strong>Around 22 January: Full Moon in Leo.</strong> The month's emotional peak, traditionally read as visibility, romance and creative pride coming to a head; expect a result, a reveal or a decision about where you want to be seen. Exact dates and times shift with time zone, so treat these as the commonly listed dates rather than precision astronomy.</p>
<p><strong>The Mars caution.</strong> Astrologers commonly describe the weeks around this New Year as Mars-retrograde season, the period traditionally associated with delays, rework and arguments that turn out to be about something else. The practical translation is boring and useful: re-read contracts before signing, confirm moving dates twice, leave slack in launch plans, and do not send the heated email at midnight. None of that requires believing in retrogrades; it is just good January hygiene wearing astrological clothes. The long version, with contract, moving and argument checklists through to April, is our <a href="/mars-retrograde-january-2027/">Mars retrograde January 2027</a> guide.</p>
<h2>Your January, sign by sign</h2>
<p><strong>♈ Aries.</strong> Theme: ambition with a lid on it. Capricorn season lights your career zone, so the first three weeks favour visible, measurable work over heroic improvisation. Love: someone is watching how you handle pressure, and handling it calmly is the attractive part. Career: pitch the structured version of your idea. Best move: book the meeting you have been postponing, but read the agenda twice before you walk in.</p>
<p><strong>♉ Taurus.</strong> Theme: horizons, budgeted. January asks you to widen the map — a course, a trip, a philosophy you can actually live by — without spending like the widening is already done. Love: shared plans beat grand gestures; plan something real together. Career: training and credentials pay off longer than overtime this month. Best move: enrol, apply or book one thing that makes 2027 bigger, then stop shopping.</p>
<p><strong>♊ Gemini.</strong> Theme: shared money and honest maths. The month's serious opening suits sorting debts, taxes, subscriptions and any financial arrangement held together by vagueness. Love: intimacy deepens when you say the unsaid thing kindly and early. Career: a behind-the-scenes fix earns more trust than a public win. Best move: one spreadsheet, one honest conversation, done before the Full Moon.</p>
<p><strong>♋ Cancer.</strong> Theme: partnerships in the spotlight. Capricorn season is your relationship season, so January is for defining terms — with a partner, a collaborator or a client — rather than assuming them. Love: clarity is romantic this month; ask what you actually want to know. Career: negotiate, do not hint. Best move: put one agreement in writing while everyone is still friendly.</p>
<p><strong>♌ Leo.</strong> Theme: routines first, applause later. The month starts in your work-and-health zone, which Leo experiences as an insult and should treat as a gift: the Leo Full Moon around 22 January lands far better on a rested, organised Leo. Love: the Full Moon is your moment — be seen, but by the right person. Career: systems you build now carry your big first half of 2027. Best move: fix sleep and schedule before chasing the spotlight.</p>
<p><strong>♍ Virgo.</strong> Theme: pleasure, permitted. Capricorn season is kind to Virgo — earth to earth — and points at romance, creativity and play, the departments you usually schedule last. Love: say yes to the date, the trip, the unproductive afternoon. Career: creative work made in January becomes portfolio by spring. Best move: make one thing purely because it delights you, and show it to somebody.</p>
<p><strong>♎ Libra.</strong> Theme: home as headquarters. January pulls your attention to where you live — repairs, family, the lease, the question of whether this city is still your city. Love: domestic honesty beats social polish; invite someone into the real version of your life. Career: work-from-home systems and boundaries decide your output. Best move: fix one thing about home that has annoyed you for a year.</p>
<p><strong>♏ Scorpio.</strong> Theme: words that carry weight. The month favours writing, teaching, local deals and conversations you have been rehearsing in the shower. Love: a message sent clearly beats a silence interpreted creatively. Career: document your work; January paperwork protects March income. Best move: send the email, publish the post, make the call — after one careful re-read.</p>
<p><strong>♐ Sagittarius.</strong> Theme: income, itemised. Capricorn season lands on your money zone, asking what you earn, what you charge and what leaks. Love: generosity is attractive; financial vagueness is not. Career: raise the rate, chase the invoice, price the offer properly. Best move: one pricing decision made with a calculator instead of a feeling.</p>
<p><strong>♑ Capricorn.</strong> Theme: your season, your terms. With the Sun and the New Moon in your sign, January is your annual relaunch — identity, direction and the goals you will still respect in October. Love: people are drawn to your clarity; let one of them actually close. Career: set the year's headline target now, in numbers. Best move: write the 2027 plan on one page and put it where you will see it daily.</p>
<p><strong>♒ Aquarius.</strong> Theme: quiet before your season. The first three weeks are your annual retreat window — rest, review, finish old business — before the Sun enters your sign around 19–20 January and the social year begins. Love: solitude first makes you better company later. Career: plan in private, launch after your birthday season starts. Best move: decline two things in early January without apologising for either.</p>
<p><strong>♓ Pisces.</strong> Theme: friends and future plans. January lights your network zone: collaborators, communities and the people who will carry your 2027 ideas further than you can alone. Love: friendship is the doorway this month; do not overlook the person already in the room. Career: a group, a team or an audience matters more than a solo push. Best move: reconnect with one person whose work you admire and offer something useful.</p>
<h2>Using January well</h2>
<p>The month's shape rewards sequence: Capricorn weeks for structure, the Leo Full Moon for visibility, Aquarius season for people. If a move or a signature cannot wait, slow the pen rather than stopping the plan — verify dates, prices and clauses as if the retrograde were real, because the diligence helps either way. And if January has you questioning your city altogether, that is useful data: our <a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> and the <a href="/luckiest-zodiac-signs-2027/">luckiest signs of 2027</a> ranking put your sign's year in context, while the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> turns the daydream into a shortlist — your #3 city free, your #1 and #2 in the Full Report ($6.99 one-time). For day-to-day timing, pair this monthly map with the <a href="/daily-horoscope/">daily horoscope</a>, and for the symbolic version of the year ahead, see your sign's card in the <a href="/tarot-horoscope-2027/">tarot horoscope 2027</a>.</p>
<p>If your sign's best move this month involves an actual move — new city, new lease, new job — January is for pricing it, not signing it. <a href="https://citycost.app/relocation-cost-calculator">Price the move before you sign anything</a>: deposits, overlap, and the salary that keeps your current life intact in the new place.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/january-2027-horoscope/",
         "January 2027 Horoscope for All 12 Signs: Key Dates and Best Moves | RealZodiacTest",
         "January 2027 horoscope for all 12 signs: Capricorn season, the New Moon around 7 January, the Leo Full Moon around 22 January, and each sign's best move for love and career.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("January 2027 Horoscope", "Key dates and per-sign best moves for January 2027.", "/january-2027-horoscope/")))

    # ---- 3. tarot horoscope 2027
    faqs = [
        ("What is the tarot card for 2027?",
         "Add the digits of 2027 — 2+0+2+7 — and you get 11, which in the Rider–Waite tradition is Justice. In the older Tarot de Marseille, XI is Strength and Justice is VIII, so readers from the two schools name different collective cards for the same year. Both readings are really about balance: fairness and consequences on one side, patience and gentle strength on the other."),
        ("How is each sign's card chosen?",
         "By the Golden Dawn correspondences, the system that mapped the twelve zodiac signs onto twelve Major Arcana: Aries–Emperor, Taurus–Hierophant, Gemini–Lovers, Cancer–Chariot, Leo–Strength, Virgo–Hermit, Libra–Justice, Scorpio–Death, Sagittarius–Temperance, Capricorn–Devil, Aquarius–Star and Pisces–Moon. It is a traditional attribution, not a shuffle, so your card is the same every year — what changes is the collective card it is read against."),
        ("Is a tarot horoscope a prediction?",
         "No. On this page tarot is a reflection tool: each card poses questions about love, career and money for you to answer honestly. Nothing here promises reconciliation, income or any other outcome, and no card overrides your own judgement or professional advice."),
        ("Where can I find my personal tarot birth card?",
         "Your sign's card above is the collective version. For the personal one, calculated from your birth date, our sister site has a free <a href=\"https://humandesignchart.online/tarot-birth-card-calculator/\">tarot birth card calculator</a>. Pair it with the <a href=\"/2027-zodiac-city-outlook/\">2027 zodiac city outlook</a> if the year has you thinking about where to live."),
    ]
    body = f"""<h1>Tarot Horoscope 2027: Your Sign's Card for the Year</h1>
<p class="sub">Every year has a number, and every number has a card. 2027 adds up to 11 — Justice in the Rider–Waite deck most people picture, Strength in the older Marseille tradition. That disagreement is actually the perfect headline for the year: fairness or patience, verdict or endurance. Below is the collective card explained, then your sign's own Major Arcana card from the Golden Dawn correspondences, with reflection prompts for love, career and money. Read it as a mirror, not a forecast: nothing here predicts or promises an outcome.</p>
{cta}
<h2>The collective card: XI — Justice (or Strength)</h2>
<p>The arithmetic is the easy part: 2+0+2+7 = 11. The interpretation depends on which deck raised you. In the Rider–Waite–Smith tradition, XI is <strong>Justice</strong> — the seated figure with scales and an upright sword — and VIII is Strength. In the Tarot de Marseille, the numbering is reversed: XI is <strong>Strength</strong>, the woman calmly opening the lion's jaws, and VIII is Justice. Neither school is 'wrong'; they inherited different orderings, and modern readers generally keep the system of the deck in their hands.</p>
<p>Read together, the two candidates describe 2027 from both ends. Justice asks where the ledger is unbalanced — the contract signed without reading, the apology owed, the price you charge that no longer matches the work — and suggests the year rewards putting it right. Strength asks where you have been using force on something that only responds to patience: a person, a body, a long project, yourself. Most of us need both questions in the same year, which is why this page refuses to pick a winner. If your sign's card below is Libra's Justice or Leo's Strength, you get the collective theme doubled — treat that as emphasis, not destiny.</p>
<h2>Your sign's card for 2027</h2>
<p>The twelve attributions come from the Golden Dawn, the nineteenth-century order that systematically mapped zodiac signs onto Major Arcana. They are fixed, so your card does not change yearly; what changes is the conversation between your card and the year's XI. The prompts under each sign are questions, deliberately — a good tarot reading hands the work back to you.</p>
<p><strong>♈ Aries — IV The Emperor.</strong> Structure is your reflection theme: where does your life need a border, a budget or a boss-level decision? Love: are you leading, or merely arriving first? Career: build the system your ambition keeps outgrowing. Money: rules you set in January protect you in October.</p>
<p><strong>♉ Taurus — V The Hierophant.</strong> Tradition, teachers and belonging. Love: which shared rituals actually hold you two together, and which are just habit? Career: a mentor, a credential or an institution could carry you further than solo effort. Money: boring, established, diversified beats exciting and fragile.</p>
<p><strong>♊ Gemini — VI The Lovers.</strong> Choice, not just romance. Love: are you choosing this person, or drifting beside them? Career: two paths, one calendar — which option matches your values rather than your mood? Money: every subscription and commitment is a small vote; audit the ballot.</p>
<p><strong>♋ Cancer — VII The Chariot.</strong> Direction held with both hands. Love: where are you steering the relationship, and where are you just being carried? Career: a move, a vehicle, a change of base may be the real project of 2027. Money: momentum is not a plan; name the destination before accelerating.</p>
<p><strong>♌ Leo — VIII Strength.</strong> In Rider–Waite numbering your card sits beside the year's XI, and in Marseille it <em>is</em> the year's card. Love: gentleness will reach places performance cannot. Career: patience with a difficult person or process is the skill being trained. Money: resist the dramatic gesture; steady hands compound.</p>
<p><strong>♍ Virgo — IX The Hermit.</strong> The lantern, not the spotlight. Love: solitude chosen honestly makes you better company than availability performed resentfully. Career: deep expertise, research and craft over visibility this year. Money: quiet review beats frequent tinkering; look at the whole picture once, properly.</p>
<p><strong>♎ Libra — XI Justice.</strong> Your card is the collective card in the Rider–Waite system, so 2027 puts your native theme centre stage. Love: is the giving balanced, and have you said so out loud? Career: contracts, fairness and being credited correctly deserve your full attention. Money: read every clause; the scales reward people who check the weights.</p>
<p><strong>♏ Scorpio — XIII Death.</strong> Endings that clear ground, read symbolically as tarot always intends. Love: what version of this relationship has already ended, and what honest thing could replace it? Career: closing one chapter properly frees the energy the next one needs. Money: cut the dead cost, however sentimental.</p>
<p><strong>♐ Sagittarius — XIV Temperance.</strong> The alchemist's pour: mixing, moderating, finding the ratio. Love: adventure and reliability are not enemies; blend them on purpose. Career: a hybrid path — two skills, two markets, two countries — may beat a pure one. Money: enough is a number; decide yours before the year decides for you.</p>
<p><strong>♑ Capricorn — XV The Devil.</strong> Attachments and appetites, examined without melodrama. Love: where does loyalty end and habit begin? Career: ambition is fuel until it is a cage; check which one you are feeding. Money: name the expensive compulsion — status, security, comparison — and price it honestly.</p>
<p><strong>♒ Aquarius — XVII The Star.</strong> Hope with its feet in the water. Love: let yourself be known by one person rather than admired by many. Career: the long, idealistic project deserves a real schedule, not just belief. Money: generosity planned in advance beats generosity improvised in guilt.</p>
<p><strong>♓ Pisces — XVIII The Moon.</strong> Dreams, tides and things half-seen. Love: check the story you are telling yourself against what the person actually said. Career: creative and intuitive work flourishes; contracts and details need a second pair of eyes. Money: if an offer glows in the dark, wait for daylight before signing.</p>
<h2>How to use your card this year</h2>
<p>Three honest ways. First, as a journal prompt: once a month, ask where your card showed up — the Emperor's missing border, the Hermit's needed solitude — and write the answer down. Second, as a decision check: before a big commitment, ask what your card would warn against and what it would bless, then decide with your own judgement, not the deck's. Third, as a conversation: the collective XI theme — fairness and patience — is a decent agenda for any relationship or team entering 2027. What tarot cannot do is promise that a person returns, a debt clears or a risk pays off; anyone selling those guarantees is selling certainty, not cards.</p>
<p>If your card has you thinking about place — the Chariot's move, the Hermit's retreat, the Star's fresh start — our <a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> and <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a> ranking cover the astrological side, and the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> makes it personal: your #3 city revealed free, your #1 best match and #2 runner-up in the Full Report ($6.99 one-time). For the card calculated from your own birth date rather than your sign, our sister site's free <a href="https://humandesignchart.online/tarot-birth-card-calculator/">tarot birth card calculator</a> takes ten seconds. And for the month immediately ahead, pair this yearly mirror with the <a href="/january-2027-horoscope/">January 2027 horoscope</a>.</p>
{cta}
{cross}
{faq_html(faqs)}"""
    page("/tarot-horoscope-2027/",
         "Tarot Horoscope 2027: Your Sign's Card for the Year | RealZodiacTest",
         "Tarot horoscope 2027: the collective card XI Justice (Strength in Marseille), every sign's Golden Dawn Major Arcana card, and love, career and money reflection prompts.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Tarot Horoscope 2027", "Collective card XI and each sign's Golden Dawn tarot card for 2027.", "/tarot-horoscope-2027/"),
             itemlist_schema("Tarot card by zodiac sign", ["Aries: The Emperor", "Taurus: The Hierophant", "Gemini: The Lovers", "Cancer: The Chariot", "Leo: Strength", "Virgo: The Hermit", "Libra: Justice", "Scorpio: Death", "Sagittarius: Temperance", "Capricorn: The Devil", "Aquarius: The Star", "Pisces: The Moon"], "/tarot-horoscope-2027/")))


def build_january_2027_transit_pages():
    """Two January 2027 transit guides (2027-01-02): Capricorn New Moon
    and Mars retrograde. Dates are the commonly listed ones supplied for
    this batch; entertainment/reflection only, no outcome promises.
    Prices unchanged: Full Report $6.99 one-time, #3 city free."""
    cta = ('<p><a class="btn" href="/zodiac-city-match/">Take the free quiz — reveal my #3 city free</a> '
           '<a class="btn ghost" href="/pricing/">Full Report $6.99 one-time — unlock #1 &amp; #2</a></p>')

    # ---- 1. Capricorn New Moon, January 2027
    faqs = [
        ("When is the Capricorn New Moon in January 2027?",
         "The New Moon commonly listed for January 2027 falls around 7 January, in Capricorn's territory during Capricorn season, with Venus moving into Sagittarius in the same early-January window. Exact times shift with time zone. Treat the date as a planning prompt rather than precision astronomy, and check a trusted calendar if the exact hour matters to you."),
        ("What should I wish for on a Capricorn New Moon?",
         "In traditional astrology Capricorn rules work, money, status and long-term structure, so intentions set now are usually the measurable kind: a savings target with a date, a rate you will charge, a qualification you will finish, a boundary you will keep. One intention you can verify in 90 days beats twelve poetic ones you cannot. Nothing here guarantees an outcome — the value is in choosing clearly and acting on it."),
        ("Is Venus in Sagittarius good for love?",
         "Astrologers traditionally read Venus in Sagittarius as desire for honesty, humour, learning and room to breathe — attraction to people who expand your world rather than shrink it. It can also bring restlessness and generous spending. Read it as a mood to reflect on, not a promise about any particular person."),
        ("How does this page fit the January 2027 horoscope?",
         "The <a href=\"/january-2027-horoscope/\">January 2027 horoscope</a> maps the whole month sign by sign. This page zooms into one week of it: the New Moon reset around 7 January and how to turn a resolution that is already wobbling into a plan with a number, a date and a first step."),
    ]
    body = f"""<h1>Capricorn New Moon January 2027: Set One Goal You Can Actually Keep</h1>
<p class="sub">The New Moon around 7 January 2027 lands in Capricorn, a week into the year — exactly when the January 1st version of you starts negotiating with the real one. The gym bag is by the door, untouched. The budget spreadsheet has one brave tab. This page is for that moment: how to use the Capricorn New Moon, with Venus moving into Sagittarius in the same window, to set one measurable intention instead of re-promising everything. Entertainment and reflection, as always — but the planning method below works whether or not you believe a word of astrology.</p>
{cta}
<h2>Why this New Moon feels heavier than most</h2>
<p>Most New Moons get sold as fresh starts. A Capricorn New Moon is less photogenic: in the traditional rulerships, Capricorn governs work, money, reputation and the structures that hold a life up when motivation leaves the room. That is why intentions set in this window tend to sound unglamorous — pay the card down, finish the certificate, charge properly, sleep like an adult. It is also why they survive. A wish made on January 1st is powered by holiday emotion; a goal set on January 7th has to survive a Tuesday, a bill and a bad night's sleep, so it gets built differently.</p>
<p>The pain point underneath is shame, and it is worth naming. By the second week of January many people are already quietly renegotiating resolutions they announced loudly, and the gap between the announcement and the behaviour feels like a character flaw. It usually is not. It is a design flaw: twelve goals, no numbers, no calendar space, no money moved. Capricorn's whole mythology — the sea-goat climbing with a fish tail still in the water — is about respecting both the ambition and the conditions. This New Moon is a chance to redesign, not to apologise.</p>
<h2>The 45-minute Capricorn reset</h2>
<p>Do this once, on paper or in a notes app, ideally within a day or two of 7 January. It is deliberately boring; boring is the point.</p>
<p><strong>Minutes 0–10: audit the receipts.</strong> Open the bank app, the calendar and the sent folder. Write down what January actually looks like so far: money in, money committed, hours already promised, the one obligation you keep rescheduling. No judgement, just inventory. Capricorn intentions built on fantasy numbers collapse by February; intentions built on the real ledger have a chance.</p>
<p><strong>Minutes 10–20: write one intention in the measurable form.</strong> Use this sentence: <em>By [date within 90 days], I will [observable result], by doing [weekly action] on [specific days].</em> "Get fit" fails the form. "By 7 April, I will have run 5K without stopping, by running 20 minutes on Tuesday, Thursday and Sunday mornings" passes it. If your intention cannot be checked by a stranger with a calendar, it is a mood, not a goal — keep the mood, but add the number.</p>
<p><strong>Minutes 20–30: put it in the calendar before anything else gets the space.</strong> Book the first four sessions now, at the hour you are least likely to lie to yourself about. A goal that lives only in a notes app is competing against every meeting invitation you accept. Capricorn respects what is scheduled; so, in practice, do employers, landlords and bodies.</p>
<p><strong>Minutes 30–40: make one money move that matches.</strong> Transfer the first savings instalment, cancel the subscription that funds the old habit, send the invoice, raise the rate on the page where clients actually see it. Small and completed beats large and intended. If money is the goal itself, automate the transfer for payday so willpower is never consulted.</p>
<p><strong>Minutes 40–45: change one thing in the room.</strong> Lay out the shoes, clear the desk corner, put the book where the phone charger was, tell one specific person the date you will report back. Environment is the quiet half of every resolution that lasts, and it is the half most New Moon rituals skip in favour of candles.</p>
<h2>Venus in Sagittarius: desire wants air</h2>
<p>In the same early-January window Venus — the planet astrologers associate with love, pleasure and what we value — moves into Sagittarius, the sign of travel, study and blunt honesty. Put beside a Capricorn New Moon, the combination is a useful tension: Capricorn asks <em>what will you build?</em> while Venus in Sagittarius asks <em>will you still want it when it is built?</em> Goals chosen only for status tend to die in this weather. Goals that also widen your world — the qualification that lets you work from another city, the savings target that is really a plane ticket and a course, the business that buys back your Fridays — get energy from both planets.</p>
<p>In love, the traditional reading is attraction to candour: the date who says what they mean, the partner who can laugh mid-argument, the conversation that goes somewhere. The shadow is restlessness mistaken for incompatibility, and generous spending dressed up as generosity of spirit. If January makes your current life feel small, write down whether you want a bigger life or just a newer one. Sagittarius rarely distinguishes; you should.</p>
<h2>The Capricorn-season decision filter</h2>
<p>Capricorn season runs for roughly the first three weeks of January, and it is the best decision weather of the year for one specific kind of question: what stays, what goes, what waits. Run every open commitment through three questions. <strong>Keep</strong> it if it pays you in money, skill, health or love within 90 days and you would sign up again today knowing the true cost. <strong>Kill</strong> it if you are only continuing because you announced it, paid for it, or fear an awkward email — those are sunk costs wearing a costume. <strong>Park</strong> it, with a review date in writing, if it is genuinely good but belongs to a later season; parked is a decision, drifting is not. Most January overwhelm is not too much work. It is too many unmade keep/kill/park decisions charging interest.</p>
<h2>Your sign's New Moon scene</h2>
<p>Read your Sun sign, and your Rising sign if you know it. Each scene is a concrete place to aim the reset, not a prediction.</p>
<p><strong>♈ Aries — the meeting you keep postponing.</strong> Capricorn lights your career zone, so your scene is a room with a decision-maker in it: a review, a pitch, a rate conversation. Your intention sentence names the meeting and the date you will request it by. First 48 hours: send the calendar invite with an agenda attached. Ambition with paperwork is your January superpower.</p>
<p><strong>♉ Taurus — the course catalogue at midnight.</strong> Your New Moon lands in the zone of study, travel and belief, so the scene is you comparing a qualification or a trip against its real price. Intention: enrol, book or save toward one horizon-widening thing by a named date. First step: pay the deposit or open the labelled savings pot — one of them, not both fantasies.</p>
<p><strong>♊ Gemini — the shared spreadsheet.</strong> Debts, taxes, a partner's money, the subscription stack: your scene is a kitchen table with statements on it. Intention: one number — total owed, total saved, total cancelled — improved by a set amount in 90 days. First step: list every recurring charge on one page. Gemini clarity is a financial instrument.</p>
<p><strong>♋ Cancer — the terms of the partnership.</strong> Capricorn season is your relationship season, so your scene is a conversation about who does what, who pays for what, and what happens next — with a partner, collaborator or client. Intention: one agreement said out loud and written down while everyone is still friendly. First step: book the talk; do not ambush it after a long day.</p>
<p><strong>♌ Leo — the rota, not the spotlight.</strong> Your New Moon sits in the work-and-health zone, so your scene is unglamorous: sleep times, shift patterns, the meal you eat standing up. Intention: a routine you can hold on your worst week, not your best. First step: fix the wake-up time for seven days and let the rest of the day reorganise around it. The Leo Full Moon later in January rewards a rested Leo.</p>
<p><strong>♍ Virgo — the thing made for pleasure.</strong> Earth to earth, this New Moon is kind to you, and it points at romance, creativity and play — the departments you schedule last. Your scene is a date, a studio hour, a page nobody commissioned. Intention: make one thing purely because it delights you, and show it to somebody by a set date. First step: put two hours in the calendar and defend them like a client meeting.</p>
<p><strong>♎ Libra — the lease on the table.</strong> Home is your scene: the repair you have tolerated for a year, the rent review, the question of whether this city is still your city. Intention: one home decision made with numbers — renew, renegotiate, repair or start the move fund. First step: photograph the problem, price the fix, and stop walking past it.</p>
<p><strong>♏ Scorpio — the message in drafts.</strong> Your zone is words that carry weight: the pitch, the application, the honest email rehearsed in the shower. Intention: send one consequential piece of writing by a named date, after one careful re-read. First step: finish the draft today; polish is tomorrow's job, and January paperwork has a habit of protecting spring income.</p>
<p><strong>♐ Sagittarius — the price list.</strong> With Venus entering your sign and the New Moon in your money zone, your scene is your own rate card. Intention: one pricing decision made with a calculator — raise it, package it, or stop discounting it — effective from a stated date. First step: update the page, proposal or profile where clients actually see the number. Charm is not a pricing strategy.</p>
<p><strong>♑ Capricorn — the one-page plan.</strong> This is your New Moon in your season, so your scene is identity itself: who you are becoming this year, in numbers. Intention: the headline target for 2027, written on one page and placed where you will see it daily. First step: tell one person who will ask you about it in April. Let someone close enough to witness it; solitary ambition curdles.</p>
<p><strong>♒ Aquarius — the closed door, kindly.</strong> Your scene is the quiet before your season: rest, review, finishing old business before the Sun enters your sign later in January. Intention: close or park two open loops by a set date, and decline two things without apologising for either. First step: write the decline emails today, warmly and briefly. Your social year is coming; arrive at it rested.</p>
<p><strong>♓ Pisces — the person already in the room.</strong> Your New Moon lights networks and future plans, so your scene is a reconnection: the collaborator, community or friend who carries ideas further than you can alone. Intention: one useful offer made to one specific person by a named date. First step: send the message that says what you admired and what you can give, not just that you should catch up sometime.</p>
<h2>If your intention is a different city</h2>
<p>For a surprising number of people the honest January intention is geographic: this job, this rent, this weather, this version of life has run its course. Capricorn season is for pricing that feeling, not obeying it overnight. Our <a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> and the <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a> ranking put your sign's year in context, and the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> turns the daydream into a shortlist — your #3 city revealed free, your #1 best match and #2 runner-up in the Full Report ($6.99 one-time, no subscription). Pair it with the full month's map in the <a href="/january-2027-horoscope/">January 2027 horoscope</a>, and read the <a href="/mars-retrograde-january-2027/">Mars retrograde January 2027</a> guide before you sign anything with a moving date on it.</p>
{cta}
<p>Keep exploring: <a href="/january-2027-horoscope/">January 2027 horoscope</a> · <a href="/mars-retrograde-january-2027/">Mars retrograde January 2027</a> · <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a> · <a href="/tarot-horoscope-2027/">tarot horoscope 2027</a> · <a href="/daily-horoscope/">daily horoscope</a> · <a href="/zodiac-relocation-guide/">zodiac relocation guide</a></p>
{faq_html(faqs)}"""
    page("/capricorn-new-moon-january-2027/",
         "Capricorn New Moon January 2027: Intentions for Every Sign | RealZodiacTest",
         "Capricorn New Moon around 7 January 2027, with Venus in Sagittarius: a 45-minute reset, one measurable intention, and a concrete scene for every zodiac sign.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Capricorn New Moon January 2027", "Setting one measurable intention at the Capricorn New Moon around 7 January 2027, sign by sign.", "/capricorn-new-moon-january-2027/"),
             howto_schema("The 45-minute Capricorn New Moon reset", "Audit, one measurable intention, calendar, money move and environment change.",
                 [("Audit the receipts", "List money in, money committed and hours already promised."),
                  ("Write one measurable intention", "By a date within 90 days, an observable result, by a weekly action on specific days."),
                  ("Book it in the calendar", "Schedule the first four sessions before anything else takes the space."),
                  ("Make one money move", "Transfer, cancel, invoice or reprice — small and completed."),
                  ("Change one thing in the room", "Shoes out, desk cleared, or tell one person your report-back date.")],
                 "/capricorn-new-moon-january-2027/")))

    # ---- 2. Mars retrograde, January 2027
    faqs = [
        ("When is Mars retrograde in January 2027?",
         "The Mars retrograde period commonly listed for this stretch runs from around 10 January to around 1 April 2027. Exact station dates and times vary by time zone and source. This page treats those as the commonly listed dates for planning reflection, not as precision astronomy."),
        ("Should I avoid signing contracts during Mars retrograde?",
         "Astrologers traditionally advise extra care with signatures, launches and moves during Mars retrograde, because the period is associated with delays and rework. That is not a ban and not financial or legal advice: if a contract is right, verify the dates, totals, exit clauses and version, get independent advice where the stakes warrant it, and sign. If it feels rushed, asking for a week is reasonable in any month."),
        ("Is it a bad time to move house?",
         "Tradition says moves begun in this window meet friction — changed dates, paperwork surprises, arguments about logistics. Plenty of people move successfully in every retrograde. The practical translation is to confirm dates twice, keep deposits and cancellation terms in writing, photograph the property's condition, and leave slack between leases where you can afford it."),
        ("How is this different from the January 2027 horoscope?",
         "The <a href=\"/january-2027-horoscope/\">January 2027 horoscope</a> covers the month sign by sign and flags the Mars caution briefly. This page is the long version of that caution: a timeline to 1 April, checklists for contracts, moves and arguments, and where each element tends to feel the friction."),
    ]
    body = f"""<h1>Mars Retrograde January 2027: Contracts, Moves and Arguments, Handled Slowly</h1>
<p class="sub">Mars retrograde is commonly listed from around 10 January to around 1 April 2027 — nearly a quarter of the year. Nobody can put their life on hold for a quarter of the year, and this page will not ask you to. It is a practical guide to the three places the traditional Mars-retrograde friction actually bites — signatures, house moves and fights — with checklists that help whether or not you believe Mars has anything to do with it. Entertainment and reflection; your contracts, your lease and your own judgement outrank any horoscope.</p>
{cta}
<h2>First, the fear to put down</h2>
<p>Every retrograde season produces the same two bad reactions. The first is panic: the job offer, the lease and the relationship all get frozen until April, and real opportunities expire while waiting for a planet to change direction — which, for the record, it only appears to do from Earth. The second is defiance: signing faster to prove the horoscope wrong. Both reactions hand your calendar to astrology. The useful middle is older than either: Mars is the planet astrologers associate with drive, conflict and getting things done, and its retrograde is traditionally read as that energy turning inward — rework instead of launch, review instead of charge. Translated out of symbolism, that is simply a season to verify before you commit and to repair before you replace. That advice has never once hurt anyone in January.</p>
<h2>The timeline, as planning phases</h2>
<p>Exact station dates shift with time zone and source; the commonly listed span for this retrograde is around 10 January to around 1 April 2027. Use it as four planning phases rather than a countdown.</p>
<p><strong>Around 10 January: the slowdown.</strong> Mars stations and turns retrograde. In practical terms this is the week to stop assuming momentum will carry a plan: confirm the dates other people promised you, in writing, while everyone is still answering email quickly.</p>
<p><strong>Late January into February: the rework.</strong> Traditionally the heart of the retrograde — old projects resurface, earlier decisions get revisited, the thing you rushed in December asks for a second pass. Budget time for revision instead of treating it as failure. A launch that slips two weeks in February is usually cheaper than a launch that breaks in March.</p>
<p><strong>March: the test.</strong> Whatever you renegotiated, repaired or re-read gets tried under real conditions. Arguments that were really about something else tend to name themselves now. Keep the reversible things reversible for a few more weeks where you can.</p>
<p><strong>Around 1 April: the turn.</strong> Mars stations direct in the commonly listed dates. Astrologers usually allow a short shadow period afterwards while things get back up to speed, so treat early April as confirmation week: re-confirm the signing date, the moving date and the launch date before you announce any of them.</p>
<h2>Checklist one: before you sign anything</h2>
<p>Contracts are where retrograde folklore and ordinary prudence agree completely. Before your name goes on a job offer, lease, loan, client agreement or purchase with a cancellation fee, check these in order:</p>
<p>☐ <strong>Dates:</strong> start date, end date, notice period and renewal date — read the actual numbers, not the summary in the email thread.<br>
☐ <strong>Total cost:</strong> the full amount over the whole term, including fees, deposits and the price after any introductory period ends.<br>
☐ <strong>Exit:</strong> how you leave, what it costs, and how much notice it takes. If there is no exit, that is the clause you are really signing.<br>
☐ <strong>Version:</strong> that the document in front of you is the final version you negotiated, with the changes you agreed actually in it.<br>
☐ <strong>Names and addresses:</strong> spelled correctly, matching your ID and the property or company you think you are dealing with.<br>
☐ <strong>One night's sleep</strong> on anything irreversible, and independent advice — legal, financial or a trusted second pair of eyes — wherever the amount would hurt to lose.</p>
<p>None of this requires believing in retrogrades. It requires remembering that January-you is tired, optimistic and being hurried by people whose commission depends on your signature. Slow the pen; do not stop the plan.</p>
<h2>Checklist two: moving house without the meltdown</h2>
<p>Moves concentrate every retrograde theme into one weekend: transport, paperwork, money, exhaustion and another human being with opinions about boxes. If your move falls between January and April, protect it like this:</p>
<p>☐ Confirm the completion or lease-start date <strong>twice</strong>, with both sides, and get the confirmation in writing.<br>
☐ Keep an overlap between homes if you can afford even a few days; the cheapest insurance in moving is a spare night.<br>
☐ Photograph every room, meter reading and existing mark on arrival and departure — deposit disputes are won with timestamps.<br>
☐ Check the movers' cancellation and rescheduling terms before paying a deposit, and keep the deposit proportionate.<br>
☐ List the address changes that actually matter — bank, employer, insurer, licences, subscriptions that ship — and do them in one sitting.<br>
☐ Pack the first-night box separately: kettle, chargers, bedding, documents, medication. Exhausted people argue about logistics; rested people solve them.</p>
<p>And if the move is still a daydream rather than a date, this is a good season for the research half: our <a href="/zodiac-relocation-guide/">zodiac relocation guide</a> covers the sequence, and the <a href="/zodiac-city-match/">free Cosmic City Match quiz</a> shortlists cities against your sign and your answers — your #3 city free, your #1 and #2 in the Full Report ($6.99 one-time).</p>
<h2>Checklist three: the argument you do not have to have</h2>
<p>Mars governs conflict in the traditional scheme, so its retrograde is when old fights reheat: the comment from November, the division of labour nobody agreed, the ex who texts. The pattern to watch is not anger itself — anger is information — it is anger arriving with a backlog. Three rules cover most of it. <strong>The 24-hour rule:</strong> write the heated message in full, in a notes app, and send nothing until tomorrow; most drafts edit themselves down to one honest sentence overnight. <strong>One issue per conversation:</strong> if the dishes become the childhood become the money, stop and schedule the real topic properly. <strong>The repair sentence:</strong> decide in advance how you will reopen after a rupture — "I was sharp earlier; the actual problem is X" — because couples and teams are not judged by whether they fight in a retrograde, but by whether they can repair after one.</p>
<p>Returning exes, old employers and abandoned projects deserve the same treatment as contracts: read the exit clause. Ask what has actually changed, in observable terms, since last time. Nostalgia is not evidence, and January is a nostalgic month.</p>
<h2>Where the friction shows, by element</h2>
<p><strong>Fire signs — Aries, Leo, Sagittarius.</strong> Your trap is speed: the reply sent at midnight, the resignation drafted in the meeting, the training plan doubled after one good week. Aries feels it at work, where a stalled decision tempts a dramatic one; Leo in visibility, where a delayed launch reads as rejection; Sagittarius in money and travel plans made to escape a feeling. Your retrograde skill is the pause that looks like confidence rather than fear. Channel the drive into rework you have been avoiding — the portfolio, the pitch deck, the apology — and let April have the announcement.</p>
<p><strong>Earth signs — Taurus, Virgo, Capricorn.</strong> Your trap is the opposite: gripping harder. Taurus renegotiates the same purchase for the fourth time; Virgo revises the document past the point where revision improves it; Capricorn treats a delayed result as a verdict on the whole year. The friction shows in money, health routines and anything with a spreadsheet. Your skill this season is distinguishing diligence from control. Set a "good enough, ship it" line before you start each task, and honour it when you reach it.</p>
<p><strong>Air signs — Gemini, Libra, Aquarius.</strong> Your trap is words: the contract clause skimmed, the group chat that becomes a tribunal, the decision talked about so thoroughly it never gets made. Gemini feels it in paperwork and siblings-and-neighbours logistics; Libra in partnership terms that were assumed rather than agreed; Aquarius in team and community politics. Your skill is writing it down — the agreement, the decision, the boundary — in sentences short enough that nobody can reinterpret them later, including you.</p>
<p><strong>Water signs — Cancer, Scorpio, Pisces.</strong> Your trap is the undertow: absorbing everyone else's retrograde mood and calling it your own. Cancer feels it at home, where family logistics and old roles resurface; Scorpio in shared money and trust, where a small secrecy looks enormous; Pisces in work boundaries, where saying yes to everything quietly becomes resentment. Your skill is naming the feeling before acting on it, and checking facts before forgiving or accusing. Rest is not avoidance this season; it is maintenance.</p>
<h2>The reversible rule</h2>
<p>If you keep one idea from this page, keep this: during Mars retrograde, sort every decision into reversible and irreversible, and treat the two piles differently. Reversible — trying the class, drafting the proposal, viewing the flat, having the exploratory conversation — proceed at full speed; information is cheap and April-you will thank January-you for gathering it. Irreversible, or expensive to reverse — signing, resigning, selling, sending the final message — gets the checklists above, one night's sleep and a second pair of eyes. That single distinction dissolves most retrograde anxiety, because it turns "should I do anything until April?" into a question with an answer.</p>
<p>For the month around the station, pair this guide with the <a href="/january-2027-horoscope/">January 2027 horoscope</a> for your sign's best move, set the intention itself at the <a href="/capricorn-new-moon-january-2027/">Capricorn New Moon around 7 January</a> — just before Mars turns — and keep the year's wider weather in view with the <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a>. Sequence is the whole strategy: intend on the 7th, verify from the 10th, sign when the document deserves it.</p>
{cta}
<p>Keep exploring: <a href="/january-2027-horoscope/">January 2027 horoscope</a> · <a href="/capricorn-new-moon-january-2027/">Capricorn New Moon January 2027</a> · <a href="/luckiest-zodiac-signs-2027/">luckiest zodiac signs in 2027</a> · <a href="/tarot-horoscope-2027/">tarot horoscope 2027</a> · <a href="/daily-horoscope/">daily horoscope</a> · <a href="/zodiac-relocation-guide/">zodiac relocation guide</a></p>
{faq_html(faqs)}"""
    page("/mars-retrograde-january-2027/",
         "Mars Retrograde January 2027: What to Check Before You Sign or Move | RealZodiacTest",
         "Mars retrograde commonly listed 10 January to 1 April 2027: timeline, contract, moving and argument checklists, and where each element feels the friction.",
         body, 0.85, schema=graph_schema(faq_schema(faqs),
             article_schema("Mars Retrograde January 2027", "Timeline and practical checklists for the Mars retrograde commonly listed from 10 January to 1 April 2027.", "/mars-retrograde-january-2027/")))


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
<p>Two reality checks before the daydream hardens into a plan. First, the money: <a href="https://citycost.app/">compare what living in your shortlisted city would cost</a> against where you are now, salary included. Second, the temperament check from the other direction: <a href="https://mbticity.com/mbti-relocation-guide/">MBTI City's relocation guide</a> asks whether the city's pace and social texture fit how you are wired, sign aside. A city that passes all three tests is worth a visit.</p>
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
    # GA4 purchase sender: server supplies the payload only for a confirmed
    # prod payment; localStorage + a 7-day paid_at window keep it once-only.
    purchase_js = """<script>
window.rztPurchase=function(p){
  try{
    if(!p||!p.transaction_id||!(p.value>0)||typeof gtag!=="function")return;
    var k="rzt_purchase_"+p.transaction_id;
    if(localStorage.getItem(k))return;
    var t=p.paid_at?Date.parse(p.paid_at):NaN;
    if(!isNaN(t)&&(Date.now()-t>7*24*3600*1000||t-Date.now()>24*3600*1000))return;
    gtag("event","purchase",{transaction_id:p.transaction_id,value:p.value,
      currency:p.currency||"USD",
      items:[{item_id:p.item_id||"full-report",
              item_name:p.item_name||"RealZodiacTest Full Report",
              price:p.value,quantity:1}]});
    localStorage.setItem(k,"1");
  }catch(e){}
};
</script>
"""
    body = f"""{purchase_js}<h1>My Account</h1>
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
    if(new URLSearchParams(location.search).get("waffo_success")&&me.purchase)window.rztPurchase(me.purchase);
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
      (j.reports||[]).forEach(function(r){{if(r.purchase)window.rztPurchase(r.purchase);}});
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

    body = f"""{purchase_js}<h1>Your Full Report</h1>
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
      if(res.ok&&res.j.paid){{window.rztPurchase(res.j.purchase);render(res.j.report,res.j.deep||{{}});return;}}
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
        if(res.ok)window.rztPurchase(res.j.purchase);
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
    build_low_kd_city_pages()
    build_2027_horoscope_pages()
    build_january_2027_transit_pages()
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
