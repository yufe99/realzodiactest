# -*- coding: utf-8 -*-
"""Hand-written city guide pages (2026-12-29 deep-plan fill).

Six long-form guides: four element pages, the 12-sign perfect-city
ranked list, and the zodiac relocation guide. Rankings are computed
from city-quiz-data.json with exactly the same formula as the twelve
/[sign]-city/ pages (sign traits vs city scores, six dimensions), so
nothing here can contradict those pages. Element pages rank by the
average of the three signs in the element. Copy is authored per page,
not templated; only the tables are generated.
"""
import html, json, os
from content import SIGNS, BY_SLUG

ROOT = os.path.dirname(os.path.abspath(__file__))
CITY = json.load(open(os.path.join(ROOT, "city-quiz-data.json"), encoding="utf-8"))
KEYS = ["pace", "outdoor", "career_ambition", "nightlife", "budget_flex", "liberal"]


def esc(x):
    return html.escape(str(x), quote=True)


def sign_scores(slug):
    s = BY_SLUG[slug]
    z = next(z for z in CITY["zodiacs"] if z["sign"] == s["name"])
    out = []
    for c in CITY["cities"]:
        total = sum(5 - abs(z["traits"][k] - c["scores"][k]) for k in KEYS)
        out.append((round(total / 30 * 100), c))
    out.sort(key=lambda x: -x[0])
    return out


def element_ranking(element):
    signs = [s for s in SIGNS if s["element"] == element]
    per = [{c["name"]: v for v, c in sign_scores(s["slug"])} for s in signs]
    rows = []
    for c in CITY["cities"]:
        vals = [p[c["name"]] for p in per]
        rows.append((round(sum(vals) / 3), c, vals))
    rows.sort(key=lambda x: -x[0])
    return signs, rows


def sign_links(exclude_element=None):
    return " · ".join(
        f'<a href="/{s["slug"]}-city/">Best city for {s["name"]}</a>'
        for s in SIGNS if s["element"] != exclude_element)


def guide_links(current):
    items = [
        ("/best-cities-for-fire-signs/", "Best cities for fire signs"),
        ("/best-cities-for-earth-signs/", "Best cities for earth signs"),
        ("/best-cities-for-air-signs/", "Best cities for air signs"),
        ("/best-cities-for-water-signs/", "Best cities for water signs"),
        ("/zodiac-signs-perfect-us-cities-ranked/", "Every sign's perfect US city, ranked"),
        ("/zodiac-relocation-guide/", "Zodiac relocation guide"),
    ]
    return " · ".join(f'<a href="{u}">{t}</a>' for u, t in items if u != current)


def cta_block(sign_name=None):
    who = f"your {sign_name} ranking" if sign_name else "your personal ranking"
    return (f'<div class="card"><h3>Generic lists are a starting point — {who} is personal</h3>'
            f'<p>Every ranking on this page uses sign traits only. The free '
            f'<a href="/zodiac-city-match/">Cosmic City Match quiz</a> blends your own 18 lifestyle '
            f'answers (60%) with your sign (40%) across pace, outdoors, career, culture, budget and '
            f'values, and reveals your personal #3 city and match score free (#1 best match and #2 locked) — no sign-up, instant '
            f'results. The full Top 3 with the six-dimension breakdown is in the '
            f'<a href="/pricing/">Full Report ($6.99 one-time) or Pro</a>.</p>'
            f'<p><a class="btn" href="/zodiac-city-match/">Take the free city match quiz</a></p></div>')


def element_table(element):
    signs, rows = element_ranking(element)
    head = "".join(f"<th>{s['name']}</th>" for s in signs)
    body = ""
    for i, (avg, c, vals) in enumerate(rows[:8]):
        cells = "".join(f"<td>{v}%</td>" for v in vals)
        body += (f"<tr><td>{i+1}</td><td><strong>{esc(c['name'])}, {esc(c['state'])}</strong></td>"
                 f"<td><strong>{avg}%</strong></td>{cells}"
                 f"<td>{esc(c['stats']['cost'])}</td><td>{esc(c['stats']['climate'])}</td></tr>")
    return (f"<table><tr><th>#</th><th>City</th><th>{element} average</th>{head}"
            f"<th>Cost</th><th>Climate</th></tr>{body}</table>"
            f'<p class="small">Generic sign-trait scores from our six-dimension model (pace, outdoors, '
            f'career, culture, budget, values) across 30 US cities — the same numbers behind each '
            f'sign page below. Your quiz answers can reorder this list substantially.</p>')


ELEMENT_PAGES = {
"Fire": dict(
    path="/best-cities-for-fire-signs/",
    title="Best Cities for Fire Signs — Aries, Leo & Sagittarius Ranked | RealZodiacTest",
    desc="The best cities for fire signs (Aries, Leo, Sagittarius) ranked by our six-dimension model: Austin leads the fire average, Washington D.C. and Boston suit Leo, Denver is Sagittarius territory. Free personalised quiz inside.",
    h1="Best Cities for Fire Signs: Where Aries, Leo & Sagittarius Catch Fire",
    intro="""<p class="sub">The best cities for fire signs share one ingredient money cannot fake: momentum you can feel on an ordinary Tuesday. Aries, Leo and Sagittarius all run on visible energy — but they burn three different fuels, which is why no single city tops all three lists. Averaged across the element, <strong>Austin, Texas</strong> leads our 30-city model, while Washington D.C. and Boston are Leo's stage, and Denver belongs to Sagittarius.</p>""",
    sections=[
    ("Why fire signs suffocate in the wrong city", [
        "Fire is the element of ignition. In astrological language, Aries, Leo and Sagittarius are the signs that start things, perform things and explore things respectively — and all three experience a slow environment not as peaceful but as a personal insult. A city where nothing opens late, nobody is building anything visible, and ambition is treated as bad manners does not calm a fire sign down; it makes them restless, then reckless, then gone. This is why our model weights pace and career ambition so heavily for this element: fire traits score 4–5 out of 5 on pace for Aries and Leo, and Sagittarius maxes out the outdoors dimension instead. A city that cannot feed at least two of those three hungers — speed, stage, horizon — will feel like a waiting room.",
        "The trap for fire signs is confusing glamour with fuel. New York and Los Angeles look like fire cities, and for a weekend they are. But in our six-dimension scoring, their very high cost of living and punishing budget scores drag them down the generic fire ranking, because fire signs in this model are not actually the most budget-flexible signs — Aries and Sagittarius both sit at 3 and 2 on budget flexibility. A city you cannot afford to participate in is a city you watch through glass. The cities below are the ones where a fire sign can actually afford to be loud, often, in public — which is the whole point.",
    ]),
    ("Three fires, three different cities", [
        "<strong>Aries</strong> (Cardinal fire, ruled by Mars) needs velocity and a scoreboard. Austin ranks #1 for Aries at 87% because it combines a 4/5 pace with a genuine tech-and-startup boom, live music every night, and outdoor heat that suits a sign that would rather sweat than shiver. Competition is visible, starting something is socially rewarded, and nobody asks Aries to tone it down. Washington D.C., Boston, Houston and Tampa cluster just behind at 83% — all places where drive reads as normal. Read the full <a href=\"/aries-city/\">best city for Aries</a> guide for the dimension-by-dimension breakdown.",
        "<strong>Leo</strong> (Fixed fire, ruled by the Sun) needs a stage with good lighting and an audience that appreciates an entrance. That is why Leo's generic #1 is not Austin but Washington D.C. and Boston, tied at 90%, with Las Vegas right there too: prestige, institutions, museums, restaurants worth dressing for, and a culture that understands ceremony. Leo does not need the fastest city; Leo needs the city where being seen feels like being honoured rather than being stared at. The <a href=\"/leo-city/\">best city for Leo</a> page explains why grey anonymity is this sign's real enemy.",
        "<strong>Sagittarius</strong> (Mutable fire, ruled by Jupiter) needs the horizon. Denver scores 97% for Sagittarius — the second-highest generic match in our whole system — because 300 sunny days, the Rockies 90 minutes away, and a moderate cost of living let the Archer actually leave town every weekend, which paradoxically is what makes staying possible. Minneapolis and Tampa follow at 93%. A Sagittarius city must contain an exit: an airport with real routes, mountains, a university, a border. See <a href=\"/sagittarius-city/\">best city for Sagittarius</a> for the full reasoning.",
    ]),
    ("Reading the fire ranking honestly", [
        "Notice what the averaged table hides: Denver is Sagittarius's near-perfect city but only middling for Leo (67%), because Leo wants nightlife and prestige more than trailheads. Tampa is the reverse — 93% for Sagittarius, 70% for Leo. Austin is the only city in the top tier for all three fires at once, which is why it wins the element average without winning every individual list. If you are choosing for a household with two fire signs, that consistency matters more than any single peak. If you are choosing for yourself, ignore the average and use your own sign's column — then take the quiz, because your answers count for 60% of the personal ranking and routinely promote a city your sign alone would have ranked fifth.",
        "One more honest note: fire signs overrate weather and underrate rent when they daydream. Phoenix and Las Vegas photograph like fire-sign heaven, and both appear in individual top fives, but heat you cannot escape and a nightlife economy built for tourists wear differently at month eight than at day three. The model already punishes some of that through the budget and values dimensions. Your quiz answers punish the rest, if you answer them for the life you actually live rather than the holiday you just took.",
    ]),
    ("Where fire signs should think twice", [
        "Indianapolis (63% fire average), Savannah (64%) and New Orleans (67%) sit at the bottom of the generic fire table — not because they are bad cities, but because their gifts are the opposite of fire's needs: slow pace, deep rootedness, soul over speed. New Orleans is a wonderful place to visit and a genuinely great match for water signs who want atmosphere; for Aries it scores 57%, our lowest Aries score anywhere, because a city that runs on lingering will eventually make a Cardinal fire sign feel like the only person in the room who wants to begin. Fire signs who fall in love with a slow city should check whether they love the city or love being on holiday in it — the <a href=\"/zodiac-relocation-guide/\">relocation guide</a> has a test for exactly that.",
        "Compatibility matters here too. If your partner is an earth or water sign, the best city for the couple is rarely either person's #1 — it is the city where fire gets momentum and the other element gets its non-negotiables. Start with your <a href=\"/zodiac-compatibility/\">compatibility score</a>, then compare both signs' city pages before either of you signs a lease.",
    ]),
    ],
    faqs=[
        ("What is the best city for fire signs overall?",
         "Averaged across Aries, Leo and Sagittarius in our six-dimension model, Austin, TX leads the fire ranking (87% for Aries, 80% for Leo, 83% for Sagittarius). Individually, Aries peaks in Austin, Leo in Washington D.C. and Boston (90%), and Sagittarius in Denver (97%). Your personal #1 from the free quiz blends your own answers at 60%, so it can differ from all three."),
        ("Are fire signs better off in big cities or small ones?",
         "Fire signs need density of opportunity more than raw population. Austin and Denver beat New York in our generic fire ranking because moderate costs let fire signs actually participate in the scene, while very high housing costs turn the same energy into spectator sport. A mid-size city with a boom, a stage or a horizon usually feeds fire better than a megacity that eats the budget."),
        ("Which city should fire signs avoid?",
         "Slow, rooted, early-closing cities score lowest for fire in our model: Indianapolis, Savannah and New Orleans average 63–67% across the three fire signs. They are excellent cities for other temperaments; fire signs tend to feel caged there within a season."),
    ],
),
"Earth": dict(
    path="/best-cities-for-earth-signs/",
    title="Best Cities for Earth Signs — Taurus, Virgo & Capricorn Ranked | RealZodiacTest",
    desc="The best cities for earth signs (Taurus, Virgo, Capricorn) ranked: Charlotte leads the earth average and is Virgo's 100% match, Raleigh and Dallas follow, Washington D.C. is Capricorn's ladder. Free quiz inside.",
    h1="Best Cities for Earth Signs: Where Taurus, Virgo & Capricorn Build Well",
    intro="""<p class="sub">The best cities for earth signs are the ones where effort compounds: housing you can actually own, systems that work, food worth lingering over, and a career ladder with rungs. Taurus, Virgo and Capricorn disagree about plenty, but all three would rather build a good life slowly than chase a thrilling one that resets every year. Averaged across the element, <strong>Charlotte, North Carolina</strong> leads our 30-city model — and for Virgo it is a perfect 100% generic match.</p>""",
    sections=[
    ("What earth actually wants from a postcode", [
        "Earth is the element of substance. Taurus wants the senses fed — good food, green space, a home that feels permanent. Virgo wants competence — clean streets, healthcare that functions, libraries, farmers' markets, a city that runs like a well-kept system. Capricorn wants the ladder — institutions, property that holds value, and a culture where work is respected rather than mocked. What unites them is a horror of waste: wasted money, wasted effort, wasted years in a place that gives nothing back. That is why our model gives earth signs low-to-moderate pace scores and why the winning earth cities are rarely the most exciting ones on a postcard. They are the ones where a Tuesday works.",
        "The earth trap is the opposite of the fire trap. Earth signs underrate how much beauty and pleasure they need, and overrate how much chaos they can tolerate if the salary is right. New York City is the cautionary tale in our data: it is the lowest-scoring city for earth as an element (61% average; 53% for Taurus, 57% for Virgo), not because it lacks opportunity — Capricorn scores it higher than the other two — but because very high costs, a 5/5 pace and thin access to nature tax exactly the reserves earth signs live on. An earth sign can succeed in New York; the model simply says they will pay for it in the currency they value most.",
    ]),
    ("Three earths, three building styles", [
        "<strong>Taurus</strong> (Fixed earth, ruled by Venus) builds comfort. Nashville, Phoenix, San Diego, Charlotte and Salt Lake City all score 83% for Taurus, and the pattern is obvious: warm or mild climate, serious food culture, housing that can become a long-term home, and a pace that lets pleasure be savoured rather than scheduled. Taurus is the earth sign most likely to choose a city for its restaurants and its light, and the least likely to forgive a transient, hype-driven rental market. The <a href=\"/taurus-city/\">best city for Taurus</a> guide breaks down why stability beats novelty for this sign every time.",
        "<strong>Virgo</strong> (Mutable earth, ruled by Mercury) builds systems. Charlotte scores a flat 100% for Virgo — the only perfect generic match in our entire 12-by-30 grid besides Gemini–Chicago — because its pace, outdoors, career, culture, budget and values scores line up exactly with Virgo's trait profile. Raleigh follows at 97%: Research Triangle universities, green space, educated calm. Virgo cities are competent cities. If the trains, clinics and markets work, Virgo relaxes; if nothing works as promised, no amount of charm compensates. See <a href=\"/virgo-city/\">best city for Virgo</a>.",
        "<strong>Capricorn</strong> (Cardinal earth, ruled by Saturn) builds empires, or at least equity. Washington D.C. and Boston lead for Capricorn at 87% — institutions, prestige, real career ladders — with Dallas at 83% for the Capricorn who wants Texas-sized business without coastal prices. Capricorn is the earth sign that can use a fast, expensive city, because ambition is the point; what Capricorn cannot use is a party-first city where nothing is ever finished. The <a href=\"/capricorn-city/\">best city for Capricorn</a> page explains the difference between a ladder and a treadmill.",
    ]),
    ("The Carolina corridor, and why it keeps winning", [
        "Charlotte and Raleigh sit first and second in the earth average, and it is worth understanding why, because it is not astrology magic — it is arithmetic. Both cities score a moderate 3/5 on pace, 3/5 on outdoors, a strong 4/5 on career, a calm 2/5 on nightlife and a budget-friendly 2/5 on cost pressure. That profile is almost a photocopy of the average earth trait profile. Banking and Research Triangle jobs supply the ladder Capricorn wants, the food scene and warm winters feed Taurus, and the orderly growth satisfies Virgo. Earth signs reading this from a more expensive coast should take the hint the model is giving: the same income buys a categorically different life where housing is moderate, and earth signs feel that difference in their bodies, not just their bank accounts.",
        "Dallas, Houston, Nashville, Phoenix and Salt Lake City form the next tier, each with a different flavour of earth satisfaction — Dallas for business scale, Houston for diversity and medical/energy careers at affordable prices, Nashville for music and charm, Phoenix and Salt Lake City for desert and mountain outdoors with room to own. If your quiz answers push outdoors or career higher than your sign alone would, expect one of these to overtake the Carolinas in your personal ranking. That is the quiz working as designed: sign is temperament, answers are biography.",
    ]),
    ("Where earth signs should think twice", [
        "Beyond New York, Los Angeles and New Orleans average 63% for earth — LA for cost and sprawl, New Orleans for a pace and economy that offer Taurus atmosphere but offer Virgo and Capricorn too little structure to build on. Earth signs also struggle in places where the social contract is pure transience: a city of one-year leases and rotating roommates will leave Taurus unsettled, Virgo irritated and Capricorn quietly contemptuous. Before moving anywhere, earth signs should run the boring checks in our <a href=\"/zodiac-relocation-guide/\">relocation guide</a> — rent-to-income, commute, healthcare, and what the city looks like in its worst month, not its best.",
        "And if your partner is a fire or air sign pulling toward Austin or Chicago, do not treat it as a veto contest. Check your <a href=\"/zodiac-compatibility/\">compatibility breakdown</a> first, then look for the overlap cities — Nashville and Charlotte appear in both earth and air top tiers, which is exactly the kind of compromise that works in practice.",
    ]),
    ],
    faqs=[
        ("What is the best city for earth signs overall?",
         "Charlotte, NC leads the earth average in our six-dimension model (Taurus 83%, Virgo 100%, Capricorn 77%), followed by Raleigh, NC and Dallas, TX. Individually Taurus peaks across Nashville, Phoenix, San Diego, Charlotte and Salt Lake City (83%), Virgo in Charlotte (100%), and Capricorn in Washington D.C. and Boston (87%)."),
        ("Why do earth signs score New York so low?",
         "Cost, pace and nature access. New York scores 5/5 on pace, career and budget pressure and 1/5 on outdoors in our city data, while earth signs want moderate pace and room to build. It averages 61% across Taurus, Virgo and Capricorn — the lowest earth score of our 30 cities — even though Capricorn alone rates it higher for career reasons."),
        ("Are earth signs happier in suburbs or city centres?",
         "Usually in a walkable neighbourhood of a mid-size city: enough density for food, culture and work, enough space and quiet to actually own a home and keep a garden or a routine. Charlotte, Raleigh and Nashville all fit that pattern, which is why they dominate the earth ranking."),
    ],
),
"Air": dict(
    path="/best-cities-for-air-signs/",
    title="Best Cities for Air Signs — Gemini, Libra & Aquarius Ranked | RealZodiacTest",
    desc="The best cities for air signs (Gemini, Libra, Aquarius) ranked: Chicago leads the air average at 92% and is Gemini's 100% match, Austin and Nashville follow, Seattle is Aquarius territory. Free quiz inside.",
    h1="Best Cities for Air Signs: Where Gemini, Libra & Aquarius Breathe",
    intro="""<p class="sub">The best cities for air signs are the ones that never run out of conversation. Gemini, Libra and Aquarius live on inputs — ideas, people, scenes, arguments worth having — and they wilt in places where the social world is thin or everyone already agrees. Averaged across the element, <strong>Chicago, Illinois</strong> leads our 30-city model at 92%, and for Gemini it is a perfect 100% generic match.</p>""",
    sections=[
    ("Air needs a city that talks back", [
        "Air is the element of mind and connection. Gemini wants variety and velocity of information; Libra wants beauty, fairness and a deep enough pool of people for real partnership to form; Aquarius wants the future — tech, research, progressive community and subcultures weird enough to feel like home. All three score high on the values dimension in our model (4–5 out of 5) and on culture, and all three are bored — genuinely, physiologically bored — by isolation. An air sign in a one-industry town with a thin social scene does not become peaceful. They become a person refreshing three group chats at midnight, planning an exit.",
        "Here is the surprise in our data, and it is worth sitting with: New York City, the supposed capital of air-sign life, averages only 71% for air and sits near the bottom of the element table. The reason is not culture — New York maxes that out — it is the combination of a 5/5 pace, very high costs and 1/5 outdoors, against air trait profiles that want a 3–4 pace and moderate budget pressure. Air signs need to be able to afford the café, the ticket and the second drink; a city that prices participation out of reach starves the exact faculty air lives on. Chicago wins precisely because it offers world-class museums, architecture, food and jazz at moderate cost — stimulation you can actually buy, weekly, without a trust fund.",
    ]),
    ("Three airs, three kinds of oxygen", [
        "<strong>Gemini</strong> (Mutable air, ruled by Mercury) needs inputs at volume. Chicago's 100% is the joint-highest generic score in our system: pace 4, career 4, culture 4, budget 3, values 4 — a near-exact overlay of Gemini's trait profile. Atlanta (97%) and Austin (93%) follow, both cities where scenes overlap and a Gemini can be three different people before lunch. The <a href=\"/gemini-city/\">best city for Gemini</a> guide explains why universities, bookshops and late-night talk matter more to this sign than weather ever will.",
        "<strong>Libra</strong> (Cardinal air, ruled by Venus) needs beauty with people in it. Nashville leads for Libra at 97% — music, charm, a social scene built for meeting, and moderate costs — with Chicago, Austin, Denver and Philadelphia at 90%. Libra is the air sign most sensitive to ugliness and aggression in a city's texture; a beautiful, sociable, reasonably priced city is not a luxury for Libra, it is the medium they think in. See <a href=\"/libra-city/\">best city for Libra</a> for why partnership pool depth is a real variable, not a joke.",
        "<strong>Aquarius</strong> (Fixed air, ruled by Uranus) needs the future and permission to be odd. Seattle, Minneapolis and Raleigh lead for Aquarius at 90% — tech and research scenes, progressive values (Aquarius scores 5/5 on values, the highest of any sign), and communities where unconventional is unremarkable. Aquarius is the air sign least impressed by glamour and most allergic to conformity; a city where fitting in is the whole social contract will make them feel like an alien with a lease. The <a href=\"/aquarius-city/\">best city for Aquarius</a> page has the full breakdown.",
    ]),
    ("Why Austin and Nashville keep appearing", [
        "Austin and Nashville rank second and third in the air average, and both also appear near the top for fire and earth respectively. That crossover is the most useful practical fact on this page: these are compromise cities, places where an air sign partnered with a fire or earth sign can both get fed. Austin pairs live music and tech with outdoor heat; Nashville pairs a music economy with Southern charm and moderate costs. If you are relocating as a couple, check both signs on the <a href=\"/zodiac-compatibility/\">compatibility test</a>, then look at where your two city lists overlap — the overlap city beats either person's solo #1 almost every time in real life.",
        "Philadelphia deserves its own sentence: 88% air average, 90% for Libra, 87% for both Gemini and Aquarius, with history, a world-class art museum, serious food and housing far below New York prices ninety minutes away. Air signs who assume the choice is New York or nothing are leaving the best-value stimulation in America unexamined. The model noticed. Your quiz answers might too, especially if your budget answers are honest.",
    ]),
    ("Where air signs should think twice", [
        "Indianapolis (68% air average) and Savannah (69%) anchor the bottom of the generic air table — friendly, affordable, and simply too quiet and too slow for signs that run on exchange. Savannah is beautiful and air signs will love visiting; living there, Gemini runs out of inputs within a season and Aquarius runs out of fellow aliens. The same caution applies to any move whose main argument is cheap rent: air signs who optimise purely for cost routinely buy themselves a larger apartment in which to be bored. Use the <a href=\"/zodiac-relocation-guide/\">relocation guide</a> checklist — scene depth, third places, how a stranger makes friends there — before signing anything.",
        "One more air-specific warning: you are the element most likely to fall in love with a city through its idea rather than its daily texture. Visit in the worst month, ride the transit, work from its cafés for a week. Air signs do not need a city to be perfect; they need it to keep talking. Make sure it still does in February.",
    ]),
    ],
    faqs=[
        ("What is the best city for air signs overall?",
         "Chicago, IL leads the air average at 92% in our six-dimension model (Gemini 100%, Libra 90%, Aquarius 87%), followed by Austin, TX and Nashville, TN at 90%. Individually Gemini peaks in Chicago, Libra in Nashville (97%), and Aquarius in Seattle, Minneapolis and Raleigh (90%)."),
        ("Why doesn't New York top the air-sign ranking?",
         "Stimulation is only one of six dimensions. New York's very high cost, maximum pace and minimal outdoors access pull its air average down to 71% in our model, while Chicago offers comparable culture at moderate cost. Air signs need affordable participation — cafés, tickets, nights out — not just a famous skyline."),
        ("Which cities should air signs avoid?",
         "Quiet, slow, socially thin cities score lowest for air: Indianapolis (68% average) and Savannah (69%) in our 30-city model. They suit other temperaments well; air signs tend to feel understimulated there within months."),
    ],
),
"Water": dict(
    path="/best-cities-for-water-signs/",
    title="Best Cities for Water Signs — Cancer, Scorpio & Pisces Ranked | RealZodiacTest",
    desc="The best cities for water signs (Cancer, Scorpio, Pisces) ranked: Nashville leads the water average, Tampa and Philadelphia follow, Portland is Pisces' #1 and Chicago suits Scorpio. Free quiz inside.",
    h1="Best Cities for Water Signs: Where Cancer, Scorpio & Pisces Feel at Home",
    intro="""<p class="sub">The best cities for water signs are the ones with a soul you can actually live inside: real neighbourhoods, food with memory in it, water or green softness nearby, and a pace that leaves room to feel things at full volume. Cancer, Scorpio and Pisces want different depths of the same ocean. Averaged across the element, <strong>Nashville, Tennessee</strong> leads our 30-city model — which surprises people until they look at why.</p>""",
    sections=[
    ("Home is a feeling before it is an address", [
        "Water is the element of emotion, intuition and belonging. Cancer wants a city that can become home — neighbours who stay, streets that accumulate memory, a kitchen-table culture. Scorpio wants depth and privacy: history, mystery, underground culture, room to be anonymous while doing intense work. Pisces wants water and soul — coast or river, an arts scene, spiritual or creative community, and softness in the daily texture. What none of them wants is a rootless, all-business city of transients where nobody stays long enough to know your name. That sentence is not poetry; it is literally how the trait profiles are built, with moderate pace, meaningful culture scores and budget profiles that assume a home, not a crash pad.",
        "So why Nashville? Because in our city data Nashville scores a balanced 3 on pace, 3 on outdoors, 3 on career, a rich 4 on culture, 3 on budget and 3 on values — warm, musical, moderately priced, and built around gathering. Cancer scores it 90%, Scorpio 93%, Pisces 80%. It is not the most watery city on the map; it is the city whose daily emotional weather best matches what water signs actually run on: people, music, food, welcome. Tampa follows at 87% average with actual beaches attached, and Philadelphia and Charlotte sit at 86% — history and grit for Scorpio, neighbourhoods and family infrastructure for Cancer.",
    ]),
    ("Three waters, three depths", [
        "<strong>Cancer</strong> (Cardinal water, ruled by the Moon) builds the home the other two visit. Nashville and Charlotte lead for Cancer at 90%, with Raleigh, Kansas City and Savannah at 87% — a list that reads like a catalogue of places where people put down roots, cook for each other and stay. Cancer is the sign most harmed by a transient city and most healed by a real neighbourhood; water nearby helps, but belonging helps more. The <a href=\"/cancer-city/\">best city for Cancer</a> guide explains why 'feels like home' is a measurable variable for this sign, not a mood.",
        "<strong>Scorpio</strong> (Fixed water, ruled by Pluto) wants layers. Chicago and Nashville lead for Scorpio at 93%, with Atlanta, Las Vegas and Houston at 90% — big, intense, historically deep cities where a private person can be anonymous and a perceptive person never runs out of subtext. Scorpio is the water sign that can use scale and darkness; what Scorpio cannot use is a shallow, gossipy small town where everyone knows your business and nothing ever changes. See <a href=\"/scorpio-city/\">best city for Scorpio</a> for why depth beats prettiness for this sign.",
        "<strong>Pisces</strong> (Mutable water, ruled by Neptune) wants the dream to have an address. Portland leads for Pisces at 93% — rain, rivers, farm-to-table softness, indie bookstores, progressive values — with Minneapolis and Kansas City at 90%. Note the honest tension: Portland is Pisces' #1 but scores low for Scorpio, so it does not lead the element average. If you are Pisces, your column matters, not the average. A harsh, purely transactional city with no beauty in it will wear Pisces down to the nerve; the <a href=\"/pisces-city/\">best city for Pisces</a> page is about protecting the instrument.",
    ]),
    ("The coast question, answered carefully", [
        "Every water sign eventually asks whether they must live by the sea. Our data says: it helps Pisces most, Cancer somewhat, and Scorpio least — and it is never sufficient on its own. Tampa (87% water average) and San Diego appear in individual lists because beaches plus moderate pace plus real neighbourhoods is a genuine formula. But Los Angeles, with an ocean attached, averages only 64% for water, and San Francisco 72%, because very high costs and career-maximal pace tax the exact softness water signs move for. A river city you can afford, with people who stay, will feed a water sign better than a famous coastline where home is a studio you cannot keep. Kansas City at 85% average — affordable, friendly, jazz-rooted, barbecue-scented — is the model's way of making that point.",
        "If your quiz answers push outdoors and values higher than your sign alone would, expect Portland, Minneapolis or Seattle-adjacent profiles to rise in your personal ranking; if your answers push career and pace, Chicago and Atlanta rise instead. That spread is real: water signs contain both the homebody and the investigator, and the quiz exists to find out which one is driving this year.",
    ]),
    ("Where water signs should think twice", [
        "New York City averages 58% for water — the lowest element-city score in our entire system, with Pisces at 50% and Cancer at 53%. It is not that water signs cannot live there; Scorpio scores it 70% and some thrive. It is that the city's cost, pace and transience charge water signs in the currency they can least spare: rest, belonging and unhurried feeling. Los Angeles (64%) carries a milder version of the same warning. Before any big-city move, water signs should run the emotional audit in our <a href=\"/zodiac-relocation-guide/\">relocation guide</a>: who will know your name there in month six, where will you cry, cook, and be quiet — and can you afford to stay long enough for it to become home?",
        "Relocating with a partner? Water signs feel a mismatch city in their bodies before they can argue it in words, which makes the <a href=\"/zodiac-compatibility/\">compatibility conversation</a> — and comparing both signs' city pages — worth having before the lease, not after.",
    ]),
    ],
    faqs=[
        ("What is the best city for water signs overall?",
         "Nashville, TN leads the water average at 88% in our six-dimension model (Cancer 90%, Scorpio 93%, Pisces 80%), followed by Tampa, FL (87%) and Philadelphia, PA and Charlotte, NC (86%). Individually Cancer peaks in Nashville and Charlotte, Scorpio in Chicago and Nashville, and Pisces in Portland, OR (93%)."),
        ("Do water signs need to live near the ocean?",
         "It helps, especially Pisces, but belonging matters more in our model. Tampa scores high with beaches attached, while Los Angeles averages only 64% for water despite the Pacific, because cost and pace work against water-sign needs. An affordable river or lake city with real neighbourhoods usually beats an unaffordable coastline."),
        ("Which city should water signs avoid?",
         "New York City averages 58% across Cancer, Scorpio and Pisces — the lowest element score in our 30-city model — mainly on cost, pace and transience. Water signs who move there should protect rest, community and housing stability deliberately."),
    ],
),
}


RANKED = dict(
    path="/zodiac-signs-perfect-us-cities-ranked/",
    title="Every Zodiac Sign's Perfect US City, Ranked | RealZodiacTest",
    desc="All 12 zodiac signs and their perfect US city, ranked by match score: Gemini–Chicago and Virgo–Charlotte hit 100%, Sagittarius–Denver 97%. Method, patterns, and the free personalised quiz.",
    h1="Every Zodiac Sign's Perfect US City, Ranked",
    intro="""<p class="sub">Twelve signs, thirty American cities, one honest question: if your sign alone got to choose, where would it send you? This is the complete list — every zodiac sign's perfect US city from our six-dimension model, ranked by match score. Two pairings hit a perfect 100%. New York, famously, wins nothing. And your personal answer, once your own lifestyle counts for 60%, may be a city your sign never mentioned.</p>""",
    sections=[
    ("How to read this ranking (and what it is not)", [
        "Each score compares a sign's trait profile — how much pace, outdoors, career ambition, culture, budget pressure and values alignment that sign wants, each on a 1–5 scale — against the same six scores for 30 US cities. A 100% means the profiles line up exactly; it does not mean the city is perfect, or that every Gemini should move to Chicago by Friday. It means that of the cities we score, this one's daily texture asks the least translation from this temperament. Think of it as a measure of friction, not destiny. The generic list is deliberately sign-only: it is the answer for a textbook Aries or a textbook Pisces. You are not a textbook, which is why the free <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> exists — your 18 answers carry 60% of your personal ranking, your sign 40%, and the reorderings are often the most interesting part.",
        "A note on ties, because there are several and they are informative. Taurus has five cities tied at 83%; Leo has three at 90%; Cancer and Aquarius each have a pair or trio at the top. A tie usually means the sign's needs can be met by genuinely different kinds of places — Taurus can be fed by Nashville's music-and-food warmth or San Diego's coastal ease — and the tiebreaker should be your life: job, family, climate tolerance, budget. The quiz is built to break exactly these ties with your answers rather than with a coin flip.",
    ]),
    ("The perfect scores, and the near-perfect ones", [
        "Only two pairings in the whole 12-by-30 grid score 100%: <strong>Gemini–Chicago</strong> and <strong>Virgo–Charlotte</strong>. They could hardly be more different as cities, which is the point. Chicago is stimulation at moderate cost — architecture, jazz, museums, food, a 4/5 pace — photocopied onto Gemini's hunger for inputs. Charlotte is order that compounds — banking jobs, warm winters, moderate costs, calm culture scores — photocopied onto Virgo's need for a city that works. Perfection, in this model, is not glamour. It is fit.",
        "Just below them sit Sagittarius–Denver at 97% (sunshine, mountains, moderate cost: the Archer's exit strategy built into the address), Libra–Nashville at 97% (music, charm and a social scene built for meeting), and Gemini's runner-up Atlanta also at 97%. Then a 93% band — Scorpio in Chicago and Nashville, Pisces in Portland, Sagittarius in Minneapolis and Tampa — and the 90% club: Leo in Washington D.C., Boston and Las Vegas; Cancer in Nashville and Charlotte; Aquarius in Seattle, Minneapolis and Raleigh. Notice how rarely the most expensive cities appear. Cost is a dimension, not a footnote, and in this model a city you cannot afford to participate in cannot be your perfect city, however good the skyline.",
    ]),
    ("Patterns hiding in the list", [
        "Three patterns are worth naming. First, the Southeast and Midwest dominate: Nashville appears as a #1 or co-#1 for Taurus, Cancer, Libra and Scorpio; Charlotte for Virgo and Cancer; Chicago for Gemini and Scorpio. Moderate costs plus real culture plus room to own a home is a formula several temperaments can live inside. Second, the coasts underperform their reputations — Los Angeles and San Francisco top no sign's list, and New York tops none either, while also posting the lowest scores in the system for water and earth. That is not a judgement on those cities' greatness; it is arithmetic about pace, price and nature access against what most signs say they want. Third, every element has a different capital: Austin for fire on average, Charlotte for earth, Chicago for air, Nashville for water. If you only remember four cities from this page, remember those — then read your element guide: <a href=\"/best-cities-for-fire-signs/\">fire</a>, <a href=\"/best-cities-for-earth-signs/\">earth</a>, <a href=\"/best-cities-for-air-signs/\">air</a>, <a href=\"/best-cities-for-water-signs/\">water</a>.",
        "There is also a quiet lesson about the signs with the lowest peak scores. Capricorn's best is 87% and Aries' is 87% — not because their cities are worse, but because both signs want a rare combination: maximum pace and ambition with only moderate budget flexibility. The cities that supply the first two usually charge for them. If you are a Capricorn or Aries whose quiz result promotes Dallas, Houston or Tampa over the prestige capitals, that is the model finding you ambition you can actually afford to keep.",
    ]),
    ("From generic perfect to personally right", [
        "Use this list the way you would use a Sun-sign horoscope: as a headline, not a verdict. Your Moon sign describes what you need emotionally at home, your Rising sign how you meet a new place — calculate your <a href=\"/big-three-calculator/\">Big Three</a> free, and if your Moon is in a different element from your Sun, read that element's city guide too; couples and families should compare both partners' signs on the <a href=\"/zodiac-compatibility/\">compatibility test</a> and look for overlap cities like Nashville, Charlotte, Austin and Chicago, which appear across elements. Then do the unglamorous work in our <a href=\"/zodiac-relocation-guide/\">zodiac relocation guide</a>: visit in the worst month, price the neighbourhood you would actually live in, and check the job market with your head as well as your chart.",
        "And if your personal #1 from the quiz is not on this page at all — good. That is the difference between a sign's perfect city and yours. The full Top 3 with six-dimension breakdowns, for your answers rather than your archetype, is in the <a href=\"/pricing/\">Full Report ($6.99 one-time) and Pro</a>; your #3 and its match score are always free (#1/#2 locked).",
    ]),
    ],
    faqs=[
        ("Which zodiac sign has the highest city match?",
         "Gemini–Chicago and Virgo–Charlotte both score 100% in our six-dimension generic model — the only perfect scores across 12 signs and 30 cities. Sagittarius–Denver, Libra–Nashville and Gemini's runner-up Atlanta follow at 97%."),
        ("Why doesn't New York City top any sign's list?",
         "New York maxes out pace, career, culture and budget pressure while scoring 1/5 on outdoors. Most signs want a moderate pace and costs that let them participate, so New York's intensity and price pull it below Chicago, Austin, Charlotte and Nashville for every sign in the generic ranking — even though many individuals, whose answers differ from their sign, will still match it personally."),
        ("Is my perfect city the same as my quiz result?",
         "Not necessarily. This list uses sign traits only. The free quiz blends your 18 lifestyle answers (60%) with your sign (40%), so your personal #1 is often a different city — and that personal ranking, with your #3 free and #1 locked, is the one to daydream with."),
    ],
)

RELOCATION = dict(
    path="/zodiac-relocation-guide/",
    title="Zodiac Relocation Guide — Moving by Sign, Element & Chart | RealZodiacTest",
    desc="A practical zodiac relocation guide: how to choose a city by sign and element, what astrocartography adds, the visit test, budget and job checks, moving as a couple, and timing a move. Free city quiz inside.",
    h1="The Zodiac Relocation Guide: Moving Somewhere Your Chart Can Breathe",
    intro="""<p class="sub">Relocating is the most expensive astrology decision you will ever make, so this guide treats it with respect: your sign suggests the texture of place you thrive in, your answers and your budget decide the address, and a visit in the worst month decides the rest. Here is how to use your chart — Sun, Moon, Rising and element — without letting it sign a lease your life cannot afford.</p>""",
    sections=[
    ("Start with temperament, not with a map", [
        "Most relocation daydreams start backwards: a photograph, a friend's move, a rent listing, then a search for reasons. Astrology, used well, starts with the person. Your Sun sign describes the climate of life you are built for — fire signs need momentum, earth signs need compounding stability, air signs need conversation, water signs need belonging. Read your element guide first (<a href=\"/best-cities-for-fire-signs/\">fire</a>, <a href=\"/best-cities-for-earth-signs/\">earth</a>, <a href=\"/best-cities-for-air-signs/\">air</a>, <a href=\"/best-cities-for-water-signs/\">water</a>) and your own sign's city page, and notice which needs feel non-negotiable rather than merely nice. Then add the two placements people forget: your Moon sign, which describes what home must feel like at 11 p.m. on a bad day, and your Rising sign, which describes how a new city will meet you and how quickly you will feel like a local. Both are free in the <a href=\"/big-three-calculator/\">Big Three calculator</a>. A Leo Sun with a Cancer Moon, for example, often wants Leo's stage by day and Cancer's neighbourhood by night — which is a different shortlist than either sign alone would produce.",
        "Then let your actual life vote. Our <a href=\"/zodiac-city-match/\">Cosmic City Match quiz</a> weights your 18 lifestyle answers at 60% against your sign's 40% across pace, outdoors, career, culture, budget and values, precisely because biography should outrank archetype. If your quiz #1 surprises you, interrogate the surprise before dismissing it: it usually means your answers described the life you want next, while your sign described the life you have been living.",
    ]),
    ("What astrocartography adds — and what it cannot do", [
        "Astrocartography maps the lines where planets were angular at your birth across the globe; living on a Venus line is traditionally read as ease and affection, a Jupiter line as growth, a Saturn line as discipline and heaviness, a Pluto line as intensity and transformation. It is a genuinely interesting layer, and if you already have a shortlist of two or three cities, checking which lines run near them is a reasonable tiebreaker and a fun one. What it cannot do is repeal rent, climate, visa rules or the job market — and any reading that sends you to a city where you cannot legally work or afford to live has confused symbolism with advice. Our quiz takes the friendlier, more practical route: temperament plus lifestyle against real cities with real cost and climate data. Use both if you like; let neither overrule arithmetic.",
        "A related caution about timing. People ask whether Mercury retrograde or a particular transit forbids a move. Traditional practice would avoid signing contracts in a rush during retrograde and would favour Jupiter or Venus periods for a hopeful relocation — as a prompt to read the lease twice and negotiate calmly, that is harmless wisdom. As a reason to refuse a good job or stay in a place that is making you ill, it is not. Entertainment and reflection are what this site offers; your lease, your employer and your doctor outrank us.",
    ]),
    ("The visit test: worst month, real neighbourhood, ordinary week", [
        "Every sign has a characteristic way of fooling itself about a city, and the visit test is designed to catch all of them. Fire signs fall in love on holiday, when pace feels like energy; visit when it is not a festival and ask whether anything is still happening on a Tuesday. Earth signs fall in love with a spreadsheet; stay long enough to eat, shop and commute there, and check whether the senses are fed or merely the budget. Air signs fall in love with an idea; work from its cafés for a week and count real conversations with strangers. Water signs fall in love with a feeling; ask who will know your name in month six, and where you will be quiet, cook and recover. For everyone: visit in the worst month, not the best — February in Chicago, August in Phoenix, the rainy stretch in Portland — stay in the neighbourhood you can actually afford, ride the transit you would actually ride, and price groceries, childcare, healthcare and the commute you would actually have.",
        "Then run the boring numbers without flinching: rent or mortgage against realistic local income, not your current city's salary; the job market for your actual field, not the city's general boom; taxes, insurance and the cost of leaving if it goes wrong. Our city data already bakes a cost tier into every score, which is why moderate-cost cities like Charlotte, Nashville, Chicago and Austin keep beating famous expensive ones in the rankings. A move that only works if everything goes right is not a relocation plan; it is a bet. Earth and water signs feel that in their bodies first, but it is true for everyone.",
    ]),
    ("Moving as a couple or a family", [
        "Solo rankings break the moment a second chart enters the car. The method that works: each partner takes the quiz, each reads their sign's city page, and then you look for overlap — cities that appear in both top tiers — rather than averaging two #1s into a place neither of you wanted. Nashville, Charlotte, Austin and Chicago recur across elements in our data for exactly this reason: moderate costs, real culture, and enough pace or calm to feed different temperaments in the same household. Check your <a href=\"/zodiac-compatibility/\">compatibility breakdown</a> too, not for permission, but to name which needs are structural: a fire partner's momentum and a water partner's belonging are both real, and the right city is the one where neither has to be sacrificed to the other's. With children, add school quality, family proximity and the Moon-sign question for the whole household: what does home need to feel like, daily, for the most sensitive person in it?",
        "If no overlap city exists, sequence rather than compromise into misery: a defined chapter in one partner's city with a review date, honest criteria, and the other partner's non-negotiables protected inside the choice of neighbourhood. Astrology will happily describe the tension; only the two of you can schedule it fairly.",
    ]),
    ("A sane order of operations", [
        "One: read your element guide and sign page; note your non-negotiables. Two: calculate your Big Three and check whether Moon or Rising pulls toward a different element. Three: take the free quiz and save your #3; if you want #1 and #2 in the full Top 3 with breakdowns for a serious shortlist, that is the <a href=\"/pricing/\">Full Report ($6.99 one-time) or Pro</a>. Four: build a shortlist of three cities maximum, each passing the job and budget screen on paper. Five: visit the favourite in its worst month, in the real neighbourhood, for an ordinary week. Six: decide with a deadline, because relocation daydreams without dates are how people spend five years in a city that stopped fitting. And keep the whole thing in proportion: a city can feed your temperament or starve it, and that matters more than most people admit — but no city, however perfect its match score, does the living for you. Choose the place that makes your best habits easy. Your chart already told you what those are.",
    ]),
    ],
    faqs=[
        ("How do I choose a city based on my zodiac sign?",
         "Start with your element's needs (fire: momentum, earth: stability, air: conversation, water: belonging), read your sign's city page, add your Moon and Rising signs from the free Big Three calculator, then take the city quiz so your own answers carry 60% of the ranking. Shortlist three cities that pass job and budget checks, and visit the favourite in its worst month before deciding."),
        ("What is astrocartography, and should I use it to move?",
         "Astrocartography maps where planets were angular at your birth; living near a Venus or Jupiter line is traditionally read as supportive, Saturn or Pluto lines as heavier. It can be a useful tiebreaker between shortlisted cities, but it does not override rent, climate, work rights or the job market. Treat it as a reflective layer, not relocation advice."),
        ("Is this relocation advice?",
         "No — RealZodiacTest is entertainment, albeit with real city cost, climate and culture data underneath the scores. Visit before you move, verify jobs, housing, schools and healthcare independently, and let your budget and your life outrank any match percentage, including ours."),
    ],
)


def ranked_table():
    rows = []
    for s in SIGNS:
        top_score, top = sign_scores(s["slug"])[0]
        rows.append((top_score, s, top))
    rows.sort(key=lambda x: -x[0])
    body = ""
    for i, (v, s, c) in enumerate(rows):
        body += (f"<tr><td>{i+1}</td><td>{s['glyph']} <a href=\"/{s['slug']}-city/\">{s['name']}</a></td>"
                 f"<td>{s['element']}</td><td><strong>{esc(c['name'])}, {esc(c['state'])}</strong></td>"
                 f"<td><strong>{v}%</strong></td><td>{esc(c['stats']['cost'])}</td>"
                 f"<td>{esc(c['stats']['climate'])}</td><td>{esc(' · '.join(c['vibe'][:3]))}</td></tr>")
    return ("<table><tr><th>#</th><th>Sign</th><th>Element</th><th>Perfect US city</th>"
            "<th>Match</th><th>Cost</th><th>Climate</th><th>Vibe</th></tr>" + body + "</table>"
            '<p class="small">Generic sign-trait scores, same six-dimension model as every '
            '/[sign]-city/ page. Ties at the top of a sign\'s list are broken by city order in '
            'our data; your quiz answers break them properly.</p>')


def render_guide(page_fn, faq_html, faq_schema, data, table_html, extra_links):
    sections = ""
    for heading, paras in data["sections"]:
        sections += f"<h2>{esc(heading)}</h2>" + "".join(f"<p>{p}</p>" for p in paras)
    body = (f"<h1>{esc(data['h1'])}</h1>{data['intro']}{table_html}{cta_block()}{sections}"
            f"<h2>Keep exploring</h2><p>{extra_links}</p>"
            f"<p>All twelve sign guides: {sign_links()}</p>"
            f"<p>More city guides: {guide_links(data['path'])}</p>"
            + faq_html(data["faqs"]))
    article={"@type":"Article","headline":data["h1"],"description":data["desc"],
      "url":"https://realzodiactest.com"+data["path"],"dateModified":"2026-12-30",
      "author":{"@type":"Organization","name":"RealZodiacTest"},
      "publisher":{"@type":"Organization","name":"RealZodiacTest","url":"https://realzodiactest.com/"}}
    schema={"@context":"https://schema.org","@graph":[faq_schema(data["faqs"]),article]}
    page_fn(data["path"], data["title"], data["desc"], body, 0.85, schema=schema)


def build_city_guides(page_fn, faq_html, faq_schema):
    for element, data in ELEMENT_PAGES.items():
        signs = [s for s in SIGNS if s["element"] == element]
        pair_links = " · ".join(
            f'<a href="/compatibility/{s["slug"]}/">{s["name"]} compatibility</a>' for s in signs)
        what_links = " · ".join(
            f'<a href="/what-zodiac-sign-is-{s["slug"]}-compatible-with/">What is {s["name"]} compatible with?</a>'
            for s in signs)
        extra = (f'<a href="/zodiac-city-match/">Take the free city match quiz</a> · '
                 f'<a href="/zodiac-compatibility/">Zodiac compatibility test</a> · {pair_links} · {what_links}')
        render_guide(page_fn, faq_html, faq_schema, data, element_table(element), extra)
    render_guide(page_fn, faq_html, faq_schema, RANKED, ranked_table(),
                 '<a href="/zodiac-city-match/">Take the free city match quiz</a> · '
                 '<a href="/zodiac-compatibility/">Zodiac compatibility test</a> · '
                 '<a href="/big-three-calculator/">Big Three calculator</a> · '
                 '<a href="/pricing/">Pricing — Full Report $6.99, Pro $9.99/mo or $39/yr</a>')
    render_guide(page_fn, faq_html, faq_schema, RELOCATION, "",
                 '<a href="/zodiac-city-match/">Take the free city match quiz</a> · '
                 '<a href="/zodiac-compatibility/">Zodiac compatibility test</a> · '
                 '<a href="/big-three-calculator/">Big Three calculator</a> · '
                 '<a href="/birth-chart-calculator/">Birth chart calculator</a> · '
                 '<a href="/2027-zodiac-city-outlook/">2027 zodiac city outlook</a> · '
                 '<a href="/affiliate-disclosure/">Affiliate disclosure (no affiliate links currently)</a>')
