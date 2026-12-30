# -*- coding: utf-8 -*-
"""RealZodiacTest structured sign data + authored copy blocks.
Used by build.py to generate the 119-page site. English copy is authored
per sign / element-pair / mode-pair so pair pages are not thin templates.
"""
SIGNS = [
 dict(slug="aries", name="Aries", glyph="♈", dates="Mar 21 – Apr 19", element="Fire", mode="Cardinal", ruler="Mars",
      keywords="bold, direct, pioneering", gift="igniting momentum where everyone else is still hesitating",
      shadow="impatience that turns small delays into personal insults",
      love="Aries loves out loud and early: pursuit, honesty, and physical spark matter more than slow-burn mystery. Boredom, not conflict, is the real threat — a partner who keeps life moving keeps Aries devoted.",
      comm="Blunt, fast, and allergic to subtext. Aries would rather have an uncomfortable truth in ten seconds than a polite fog for ten days, and expects the same directness back.",
      trust="Trust is earned by showing up under pressure. Aries forgives a loud argument quickly but remembers quiet unreliability for years.",
      needs="room to lead, compete, and start things; a city and a partner that reward initiative instead of asking for permission",
      city="Aries needs a city with velocity: visible ambition, late-night energy, and enough competition to feel alive. Slow, sleepy places read as a cage within a month, however pretty they are.",
      avoid="A quiet, slow-paced town where everything closes early and ambition is treated as bad manners will drain Aries faster than any bad weather.",
      daily="initiative, movement, and saying the honest thing early"),
 dict(slug="taurus", name="Taurus", glyph="♉", dates="Apr 20 – May 20", element="Earth", mode="Fixed", ruler="Venus",
      keywords="steady, sensual, loyal", gift="building comfort that actually lasts — money, home, and trust included",
      shadow="stubbornness that mistakes every change for a loss",
      love="Taurus loves through the senses and through consistency: good food, physical affection, shared routines, and promises kept on schedule. Grand gestures impress less than showing up the same way for the hundredth time.",
      comm="Slow, concrete, and final. Taurus thinks before speaking, dislikes being rushed into answers, and once a position is stated it rarely moves without new facts.",
      trust="Trust grows in layers and is almost never rebuilt once broken. Taurus tests people quietly over time, then commits completely.",
      needs="stability, beauty, good food, and a pace that lets pleasure be savoured instead of scheduled",
      city="Taurus needs a city that feeds the senses without chaos: great food, green space, beautiful neighbourhoods, and housing that feels like a long-term home instead of a transient crash pad.",
      avoid="A transient, hype-driven city where rents, jobs, and friendships reset every year will leave Taurus permanently unsettled.",
      daily="comfort, craft, and finishing one solid thing properly"),
 dict(slug="gemini", name="Gemini", glyph="♊", dates="May 21 – Jun 20", element="Air", mode="Mutable", ruler="Mercury",
      keywords="curious, quick, versatile", gift="connecting ideas and people that nobody else thought to introduce",
      shadow="scattered attention that leaves conversations — and partners — half-finished",
      love="Gemini falls for a mind first: banter, curiosity, and a partner who is interesting on an ordinary Tuesday. Variety inside the relationship matters more than drama; boredom is the fastest exit.",
      comm="Fast, playful, and verbal. Gemini processes feelings by talking them out, changes position mid-sentence, and needs a partner who does not treat every draft thought as a final verdict.",
      trust="Trust means intellectual honesty and follow-through on the small things. Gemini forgives a changed mind, not a hidden one.",
      needs="stimulation, conversation, learning, and a social world wide enough to keep changing",
      city="Gemini needs a city that never runs out of inputs: universities, bookshops, scenes, languages, and people to talk to at midnight. One-industry towns go stale fast.",
      avoid="An isolated place with a thin social scene and nothing new to learn will make Gemini restless within a season.",
      daily="curiosity, conversation, and following the interesting thread"),
 dict(slug="cancer", name="Cancer", glyph="♋", dates="Jun 21 – Jul 22", element="Water", mode="Cardinal", ruler="the Moon",
      keywords="intuitive, protective, devoted", gift="making people feel genuinely at home, wherever that home happens to be",
      shadow="retreating into the shell and expecting others to guess why",
      love="Cancer loves by nesting: shared meals, remembered details, and fierce protection of the inner circle. Emotional safety comes before excitement, and loyalty, once given, is close to unconditional.",
      comm="Indirect and feeling-led. Cancer reads tone before words, hints rather than demands, and needs a partner who notices the quiet signals instead of waiting for a formal announcement.",
      trust="Trust is everything and it is built through emotional consistency. One cold dismissal at a vulnerable moment can echo for a long time.",
      needs="a real home base, water nearby if possible, close people, and permission to feel things at full volume",
      city="Cancer needs a city that can become home: real neighbourhoods, water or green softness, good food, and a pace that leaves room for family and close friends.",
      avoid="A rootless, all-business city of transients where nobody stays long enough to know your name will starve Cancer quietly.",
      daily="home, intuition, and protecting what matters most"),
 dict(slug="leo", name="Leo", glyph="♌", dates="Jul 23 – Aug 22", element="Fire", mode="Fixed", ruler="the Sun",
      keywords="radiant, generous, proud", gift="making ordinary moments feel like occasions worth dressing up for",
      shadow="pride that hears every critique as a demotion",
      love="Leo loves generously and theatrically: admiration, romance, loyalty, and a partner who is visibly proud to be with them. Being taken for granted is the one unforgivable sin; being celebrated keeps Leo faithful for decades.",
      comm="Warm, expressive, and story-driven. Leo speaks from the heart and the stage at once, and responds far better to appreciation than to cold logic in a conflict.",
      trust="Trust means loyalty in public and honesty in private. Leo can handle hard truths delivered with respect, not ambushes delivered for an audience.",
      needs="recognition, play, creative outlets, and people who applaud without being asked twice",
      city="Leo needs a city with a stage: sunshine, culture, restaurants worth dressing for, and an audience that appreciates an entrance. Grey anonymity is the enemy.",
      avoid="A drab, self-effacing place where standing out is frowned upon will dim Leo faster than any winter.",
      daily="visibility, generosity, and creating something with your name on it"),
 dict(slug="virgo", name="Virgo", glyph="♍", dates="Aug 23 – Sep 22", element="Earth", mode="Mutable", ruler="Mercury",
      keywords="precise, helpful, discerning", gift="quietly fixing the system everyone else had learned to live with",
      shadow="criticism — of self first, then of everyone within range",
      love="Virgo loves through usefulness: remembering the appointment, improving the plan, showing care in acts rather than speeches. A partner who notices the effort, and does not mock the worry behind it, earns deep devotion.",
      comm="Precise, analytical, and understated. Virgo says less than they know, edits feelings into facts, and needs time to process before a big conversation.",
      trust="Trust is built on competence and consistency. Virgo watches whether words match behaviour over months, then relaxes completely.",
      needs="order, health, useful work, and environments that are clean, calm, and competently run",
      city="Virgo needs a city that works: clean streets, good healthcare, farmers' markets, libraries, and systems that reward competence over chaos.",
      avoid="A chaotic, dirty, poorly run city where nothing works as promised will keep Virgo in a permanent low-grade irritation.",
      daily="order, honesty, and one small system made better"),
 dict(slug="libra", name="Libra", glyph="♎", dates="Sep 23 – Oct 22", element="Air", mode="Cardinal", ruler="Venus",
      keywords="graceful, fair, partnership-minded", gift="turning conflict into conversation and rooms into places people want to stay",
      shadow="indecision that outsources every hard choice to whoever is nearest",
      love="Libra is built for partnership: romance, beauty, fairness, and a shared social life. They need a partner who is also a best friend, and they will work hard — sometimes too hard — to keep the peace.",
      comm="Diplomatic, verbal, and fairness-obsessed. Libra argues both sides before landing, hates raised voices, and needs disagreements handled as negotiations, not wars.",
      trust="Trust means fairness under pressure: no score-keeping, no public embarrassment, and decisions made together rather than announced.",
      needs="beauty, harmony, good company, and a partner who treats the relationship as a shared project",
      city="Libra needs a beautiful, social city: architecture, art, cafés, and a dating-and-friendship pool deep enough for real partnership to develop.",
      avoid="An ugly, isolated, or aggressively macho place with no cultural life will leave Libra socially and aesthetically starved.",
      daily="harmony, beauty, and one decision made cleanly"),
 dict(slug="scorpio", name="Scorpio", glyph="♏", dates="Oct 23 – Nov 21", element="Water", mode="Fixed", ruler="Pluto",
      keywords="intense, private, transformative", gift="seeing exactly what is going on beneath the polite surface",
      shadow="control and suspicion that test people until they fail",
      love="Scorpio loves all-or-nothing: deep merging, total honesty, and loyalty that survives storms. Surface-level dating bores them; a partner who can handle intensity without flinching gets a devotion few signs can match.",
      comm="Few words, heavy meaning. Scorpio reveals in layers, watches reactions closely, and considers small talk a screening tool rather than a pleasure.",
      trust="Trust is the whole relationship. Scorpio shares secrets as a sacred act and treats betrayal as permanent data, not a phase.",
      needs="depth, privacy, meaningful work, and people who do not flinch at the truth",
      city="Scorpio needs a city with depth and privacy: real culture under the surface, room to be anonymous, and work that involves power, research, healing, or transformation.",
      avoid="A shallow, gossipy small town where everyone knows your business and nothing ever changes will feel like a trap to Scorpio.",
      daily="depth, focus, and one honest conversation"),
 dict(slug="sagittarius", name="Sagittarius", glyph="♐", dates="Nov 22 – Dec 21", element="Fire", mode="Mutable", ruler="Jupiter",
      keywords="honest, adventurous, philosophical", gift="turning setbacks into stories and strangers into travel companions",
      shadow="restlessness and bluntness that trample feelings on the way to the truth",
      love="Sagittarius loves a fellow explorer: honesty, humour, shared adventures, and freedom inside the commitment. Possessiveness kills it; a partner who packs a bag and asks good questions keeps it alive for years.",
      comm="Direct, big-picture, and allergic to nagging detail. Sagittarius says the thing, means it kindly, and is genuinely surprised when the delivery lands badly.",
      trust="Trust means freedom plus honesty: no surveillance, no white lies, and plans that can change without a tribunal.",
      needs="space, movement, learning, and a horizon that keeps moving",
      city="Sagittarius needs a city that opens outward: an airport with real routes, outdoors within reach, universities or global communities, and room to reinvent.",
      avoid="A closed, parochial place where curiosity is suspicious and nobody ever leaves will suffocate Sagittarius within a year.",
      daily="adventure, honesty, and one plan that gets bigger"),
 dict(slug="capricorn", name="Capricorn", glyph="♑", dates="Dec 22 – Jan 19", element="Earth", mode="Cardinal", ruler="Saturn",
      keywords="ambitious, disciplined, dry-witted", gift="climbing steadily while everyone else is still announcing the climb",
      shadow="workaholism and emotional armour that partners have to excavate",
      love="Capricorn loves seriously and slowly: respect first, then a loyalty that builds a life together brick by brick. Romance is real but scheduled around ambition; a partner who respects the mission gets the softest version of Capricorn.",
      comm="Economical, dry, and practical. Capricorn dislikes emotional flooding, prefers plans to processing, and shows care by solving the problem in front of you.",
      trust="Trust is earned through reliability over time. Capricorn keeps a quiet ledger of who showed up, and pays loyalty back with interest.",
      needs="achievement, structure, mountains or their metaphorical equivalent, and people who take life seriously",
      city="Capricorn needs a city where effort compounds: real career ladders, institutions, property that holds value, and a culture that respects building things slowly.",
      avoid="A party-first, no-structure city where ambition is mocked and nothing is ever finished will waste Capricorn's best years.",
      daily="discipline, strategy, and one rung climbed"),
 dict(slug="aquarius", name="Aquarius", glyph="♒", dates="Jan 20 – Feb 18", element="Air", mode="Fixed", ruler="Uranus",
      keywords="original, humane, independent", gift="imagining the future early and inviting everyone else into it",
      shadow="detachment that treats feelings as an interesting weather report",
      love="Aquarius loves as friendship first: shared ideals, intellectual spark, and freedom to remain gloriously themselves. A partner who tries to own them loses them; a partner who joins the mission keeps them for life.",
      comm="Rational, unconventional, and group-oriented. Aquarius debates ideas happily and goes quiet on personal feelings, which are processed later, alone, at 2 a.m.",
      trust="Trust means respect for autonomy and honesty about principles. Aquarius forgives weirdness instantly and hypocrisy never.",
      needs="community, causes, technology, and enough solitude to think original thoughts",
      city="Aquarius needs a future-facing city: tech or research scenes, progressive community, weird subcultures, and people building things that do not exist yet.",
      avoid="A conformist place where fitting in is the whole social contract will make Aquarius feel like an alien with Wi-Fi.",
      daily="originality, community, and one idea from the future"),
 dict(slug="pisces", name="Pisces", glyph="♓", dates="Feb 19 – Mar 20", element="Water", mode="Mutable", ruler="Neptune",
      keywords="compassionate, artistic, dreamy", gift="feeling what a room needs before anyone says it out loud",
      shadow="escapism and boundaries so soft they dissolve under pressure",
      love="Pisces loves romantically and selflessly: soulmate language, artistic devotion, and a tenderness few signs can match. They need a partner who is gentle with the dream and honest about reality, so the dream can survive contact with it.",
      comm="Intuitive, indirect, and image-led. Pisces communicates in moods, music, and metaphor, and needs a partner who listens for the feeling under the sentence.",
      trust="Trust means emotional gentleness: no mockery of the sensitive parts, and honesty delivered softly enough to be heard.",
      needs="water, art, music, rest, and people who protect the dream instead of auditing it",
      city="Pisces needs a city with water and soul: coast or river, an arts scene, spiritual or creative community, and a pace that lets people drift without losing their bearings.",
      avoid="A harsh, purely transactional city with no beauty and no softness will wear Pisces down to the nerve.",
      daily="imagination, compassion, and time near water"),
]
BY_SLUG = {s["slug"]: s for s in SIGNS}

ELEMENT_PAIRS = {
 ("Fire","Fire"): "Two Fire signs together is a bonfire: instant recognition, shared appetite for life, and a relationship that runs on enthusiasm. The risk is not boredom but burnout — two people competing for the same oxygen, escalating arguments for sport, and forgetting that somebody has to do the dishes and the taxes. When both partners aim their fire at a shared project instead of at each other, this is one of the most alive combinations in the zodiac.",
 ("Earth","Earth"): "Two Earth signs build slowly and keep what they build. Shared values around money, home, loyalty, and showing up make this a naturally durable pairing — the kind that ends up with a house, a garden, and a twenty-year story. The risk is a rut so comfortable it becomes a rut with good furniture: novelty has to be scheduled on purpose, or the relationship quietly turns into a well-run business.",
 ("Air","Air"): "Two Air signs meet in the mind first and never really leave. Conversation is the love language, friendship is the foundation, and boredom is almost impossible while both people stay curious. The risk is living entirely in the head — feelings discussed brilliantly and felt rarely, plans made beautifully and executed never. Grounding rituals (shared meals, touch, actual calendars) turn this sparkling pairing into a lasting one.",
 ("Water","Water"): "Two Water signs understand each other without subtitles. Emotional attunement, intuition, and tenderness come naturally, and home becomes a genuinely healing place. The risk is drowning together: moods amplifying moods, unspoken expectations, and conflicts handled by withdrawal instead of words. Naming feelings out loud — early, plainly — is the skill that makes this pairing as strong as it is deep.",
 ("Air","Fire"): "Fire and Air feed each other: Air supplies ideas and audience, Fire supplies courage and heat. This is the classic spark pairing — fast attraction, big plans, and a social life that expands in both directions. The friction is pace and follow-through: Fire wants it now, Air wants to discuss it first, and both can mistake excitement for commitment. Shared adventures with actual dates attached keep the spark honest.",
 ("Earth","Water"): "Earth and Water is the gardener pairing: Water softens and nourishes, Earth gives shape and shelter. Emotionally and practically, these two tend to make each other more secure — feelings get a container, and stability gets a soul. The friction is tempo: Water wants to feel it out, Earth wants a decision, and both can go quiet instead of saying the hard thing. Gentle directness is the whole secret here.",
 ("Earth","Fire"): "Fire and Earth want different proofs of love. Fire proves it with passion and momentum; Earth proves it with reliability and results. At their best, Fire inspires Earth to want more and Earth teaches Fire to finish things — a genuinely powerful team. At their worst, Fire feels managed and Earth feels steamrollered. Respecting each other's currency, instead of demanding payment in your own, decides this pairing.",
 ("Fire","Water"): "Fire and Water is steam: intense, transformative, and impossible to ignore. Attraction is often immediate and a little fated-feeling. The friction is elemental — Fire's directness can feel like cruelty to Water, and Water's indirectness can feel like manipulation to Fire. This pairing works when Fire learns gentleness without losing honesty, and Water learns directness without losing depth. When it works, it changes both people permanently.",
 ("Air","Earth"): "Air and Earth meet across a real divide: Air lives in ideas and possibilities, Earth in facts and consequences. The gift is balance — Air keeps Earth from stagnating, Earth keeps Air from floating away. The friction is mutual bafflement: Air finds Earth rigid, Earth finds Air flaky, and both are half right. This pairing thrives on explicit agreements and genuine respect for a completely different operating system.",
 ("Air","Water"): "Air and Water connect through imagination: both are intuitive in their own way, one through pattern, one through feeling. There is often a dreamy, creative, slightly telepathic quality here. The friction is processing style — Air wants to talk it through logically while Water needs to feel it first, and each can experience the other as cold or overwhelming. Slowing down and translating, rather than assuming, makes this pairing quietly magical.",
}
MODE_PAIRS = {
 ("Cardinal","Cardinal"): "Both partners are Cardinal — initiators who start things and expect to steer. The energy is impressive and the power struggles are real: two captains, one wheel. This pairing works when leadership is divided by domain (you run this, I run that) instead of contested by default.",
 ("Fixed","Fixed"): "Both partners are Fixed — loyal, determined, and about as flexible as a mountain range. The devotion is enormous and so are the standoffs: when these two disagree, nobody moves first. Compromise has to be practised like a skill, because it will never come naturally to either of them.",
 ("Mutable","Mutable"): "Both partners are Mutable — adaptable, curious, and allergic to rigid plans. Life together stays interesting and strangely harmonious, because neither person insists on one way of doing things. The risk is drift: bills, decisions, and difficult conversations all postponed by mutual agreement. A little external structure protects this easy pairing.",
 ("Cardinal","Fixed"): "Cardinal starts, Fixed sustains. One partner brings momentum and new directions; the other brings staying power and depth. Friction arrives when the Cardinal wants to pivot and the Fixed hears it as abandoning everything built so far. Naming what is changing and what is not calms this pairing down enormously.",
 ("Cardinal","Mutable"): "Cardinal aims, Mutable adjusts. One partner sets the direction, the other keeps the route flexible and the mood light. This is a naturally workable dynamic, as long as the Cardinal does not mistake adaptability for agreement, and the Mutable says what they actually want before resentment does it for them.",
 ("Fixed","Mutable"): "Fixed anchors, Mutable explores. One partner provides the stable centre; the other brings variety, humour, and new information. Friction comes when Fixed reads flexibility as unreliability, or Mutable reads stability as stagnation. Appreciating the function each person serves — anchor and sail — turns this into a very complete team.",
}
RULER_MEANING = {
 "Mars": "Mars, planet of drive and desire", "Venus": "Venus, planet of love and taste",
 "Mercury": "Mercury, planet of mind and message", "the Moon": "the Moon, ruler of mood and home",
 "the Sun": "the Sun, ruler of identity and vitality", "Pluto": "Pluto, planet of depth and power",
 "Jupiter": "Jupiter, planet of growth and meaning", "Saturn": "Saturn, planet of structure and time",
 "Uranus": "Uranus, planet of change and originality", "Neptune": "Neptune, planet of dreams and compassion",
}
PLANET_IN_SIGN = {
 "Sun": "identity and vitality", "Moon": "emotional needs and instinct", "Mercury": "thinking and communication",
 "Venus": "love, taste, and values", "Mars": "drive, desire, and conflict style",
 "Jupiter": "growth, luck, and belief", "Saturn": "discipline, fear, and mastery",
 "Uranus": "originality and where life refuses to be normal", "Neptune": "dreams, compassion, and illusion",
 "Pluto": "power, depth, and transformation",
}

ZODIAC_COMPATIBILITY_BODY = """<h1>Zodiac Compatibility Test — All 78 Sign Pairs Scored</h1>
<p class="sub">Choose two signs for an instant score with love, communication, trust, and long-term breakdowns — then read the full guide for your pair.</p>
<div class="tool" data-compat data-a="leo" data-b="aries">
<div class="grid2">
<div><label for="sign-a-leo-aries">Your sign</label><select id="sign-a-leo-aries" data-sign-a></select></div>
<div><label for="sign-b-leo-aries">Their sign</label><select id="sign-b-leo-aries" data-sign-b></select></div>
</div>
<p><button class="btn" data-compat-go>Calculate compatibility — free</button></p>
<div class="result" data-compat-out aria-live="polite"></div>
</div>
<h2>How to run a compatibility test: pick two signs, get a score</h2>
<p>A <strong>compatibility test zodiac</strong> search should lead to a clear answer, not a maze of upsells. This free <strong>zodiac compatibility test</strong> takes two Sun signs and calculates a repeatable score out of 100, then separates that result into love, communication, trust, and long-term compatibility. It covers all 78 sign combinations, including a sign paired with itself. The calculator at the top of this page is the live tool: choose “Your sign” and “Their sign,” press the calculate button, and the verified answer appears directly below the controls. Changing either selection refreshes the result, so you can test several people without reloading the page.</p>
<p>The test is designed as a fast first pass for anyone searching for a <strong>zodiac sign compatibility test</strong>. It compares the signs’ elements, modes, ruling planets, polarity, and angular relationship. Those ingredients do not predict whether a relationship will succeed; they reveal where two people may find natural ease and where their habits may need translation. For the most useful result, use each person’s actual Sun sign rather than choosing the sign that sounds most flattering. If you do not know your sign, start with the <a href="/zodiac-sign-calculator/">zodiac sign calculator</a>.</p>
<p>Keep the inputs simple: one selection is for you and the other is for the other person. The order does not change the overall score because each sign pair receives the same calculation in either order. Before interpreting the number, check two common errors. First, do not use a partner’s nickname, such as “Cap,” when the form asks for a zodiac sign. Second, do not expect a single number to capture timing, shared goals, or lived experience. Once the output is in front of you, compare the four category bars rather than stopping at the total. That is what makes this a practical compatibility test zodiac readers can use as a conversation starter.</p>
<h2>Worked example: Aries + Leo = 83 — how element, mode, rulers, and sign angle produce the result</h2>
<p>Consider a fully editable example: select Aries as “Your sign” and Leo as “Their sign” in the calculator above, then press “Calculate compatibility — free.” The live result is <strong>83/100</strong>, with love <strong>88</strong>, communication <strong>79</strong>, trust <strong>78</strong>, and long-term <strong>84</strong>. This is the same pairing covered in the <a href="/compatibility/aries-leo/">Aries and Leo compatibility guide</a>. Repeating those inputs produces the same output every time, so the example can be checked rather than taken on faith.</p>
<p>The total is a weighted reading of five parts: element harmony 40%, mode dynamic 20%, rulers 20%, polarity 10%, and sign angle 10%. <strong>Element:</strong> Aries and Leo are both Fire signs, earning an element value of 92. They understand urgency, self-expression, adventure, and the desire to act now; their shared risk is competing for attention or turning every disagreement into a contest. <strong>Mode:</strong> Aries is Cardinal and Leo is Fixed, so their mode value is 62. Cardinal starts and changes direction; Fixed sustains and resists being uprooted. Their strength is complementary momentum, while their friction comes when Aries’s next adventure threatens Leo’s sense of continuity.</p>
<p><strong>Rulers:</strong> Aries is ruled by Mars and Leo by the Sun. That Mars–Sun combination receives 88 in the model. Mars contributes drive, desire, courage, and a quick conflict style. The Sun contributes identity, vitality, recognition, and pride. The pair can energize one another, but Aries needs to voice a concern without sounding dismissive, while Leo needs to receive criticism without interpreting it as a demotion.</p>
<p><strong>Polarity:</strong> Both signs are yang, so this phase contributes 72. Their shared polarity creates direct, action-oriented chemistry and can leave the relationship with one dominant voice. <strong>Sign angle:</strong> Aries and Leo are four signs apart, a 120-degree trine in the model’s sign-angle phase. That gives an angle value of 95, the highest component of this example: the signs share a flowing wavelength even when their modes differ. Applying the weights gives 92×0.40 + 62×0.20 + 88×0.20 + 72×0.10 + 95×0.10 = 83.2, rounded by the calculator to <strong>83</strong>. In other words, the strong result comes from especially good Fire harmony and trine flow, moderated by the Cardinal–Fixed difference and the Mars–Sun ruler phase. It is not an invented promotional number.</p>
<h2>Reading the score: what 75+, 60–75, and under 60 each mean</h2>
<p>Use the bands as prompts rather than labels. A score of <strong>75 or higher</strong> indicates that several structural signals support one another. For Aries and Leo, that means shared Fire energy, an easy sign-angle phase, and compatible planetary rhythms contribute strongly. A high score suggests natural attraction and relatively accessible communication; it does not remove the need for habits such as active listening, fair criticism, and agreed responsibilities. Look for the highest sub-score to identify the relationship’s strongest resource and the lowest sub-score to locate the first skill worth practising.</p>
<p>A score from <strong>60 up to 75</strong> describes potential with meaningful friction. The signs may offer different emotional or practical rhythms, but their differences are usually navigable through explicit habits. Read the category bars: a high love score with lower communication suggests attraction is working while daily conversations need attention; stronger trust with weaker long-term potential points toward present reliability but unfinished conversations about future plans. This band is not a warning. It identifies the part of the relationship that deserves conscious design.</p>
<p>Below <strong>60</strong>, the model finds fewer easy supports and more places where each sign’s preferred behavior can obstruct the other. That can mean a slower start, sharper recurring friction, or simply different needs that must be negotiated carefully. It is not proof that love is impossible. Instead, it calls for better information: compare the specific love, communication, trust, and long-term bars, then read the exact pair guide before drawing a conclusion. People with the same Sun signs can still have very different relationships because circumstances, communication, values, commitment, and personal history are outside this sign-based model.</p>
<h2>Why the Sun sign is only the headline: add Moon and Rising</h2>
<p>A Sun sign describes a public identity and a familiar shorthand, but it is only one layer of a person. The Moon sign shows emotional needs, instinctive reactions, comfort, and the way someone seeks care. Two people may both be Fire Sun signs and still have completely different emotional needs. One Moon may need direct reassurance and immediate action; another may need quiet time and physical tenderness. The Moon can explain why someone feels unsafe even when the Sun-sign story sounds compatible.</p>
<p>The Rising sign, or Ascendant, describes the approach to new situations and the role a person tends to play in the world. It can affect first impressions, conflict timing, communication style, and whether direct advice feels useful or intrusive. It may also make a Sun-sign description look misleading: a Leo Rising with a Pisces Sun may present more softly than the Sun alone implies, while a Pisces Rising with a Leo Sun may appear more pragmatic and boundary-conscious. Use the <a href="/big-three-calculator/">Big Three calculator</a> to identify your Sun, Moon, and Rising signs, then add the Moon and Rising details to the pair reading rather than replacing the Sun result.</p>
<p>For the most complete comparison, run the Sun-sign result in this zodiac compatibility test first, then examine emotional fit with the <a href="/moon-sign-calculator/">moon sign calculator</a> and everyday presentation with the <a href="/rising-sign-calculator/">rising sign calculator</a>. For a pair specifically interested in Ascendant dynamics, the <a href="/ascendant-compatibility-calculator/">Ascendant compatibility calculator</a> is the next step. The ordering matters: start with the editable calculator above and its verified output, then add the layers that can change the advice while leaving the basic Sun-sign score intact.</p>
<h2>Frequently asked questions about the zodiac compatibility test</h2>
<details><summary>What is the most accurate way to run a zodiac compatibility test?</summary><p>Use the exact Sun signs for both people, check that both selections are correct, and read the four category scores rather than only the overall total. Then add Moon and Rising information for a fuller comparison. Accuracy here means the inputs and interpretation are sound; no sign-based test can replace direct communication or knowledge of the actual relationship.</p></details>
<details><summary>Does compatibility test zodiac score order matter?</summary><p>No. Entering Aries and Leo or Leo and Aries produces the same result because pair comparison is symmetric. The “Your sign” and “Their sign” labels still make the output easier to interpret and prevent you from mixing up whose category bars you are reading.</p></details>
<details><summary>Why did my zodiac sign compatibility test result differ from another site?</summary><p>Different sites use different weights, sign-angle conventions, planetary relationships, or rounding rules, and some include birth dates or birth times. This site uses a transparent Sun-sign model: element 40%, mode 20%, rulers 20%, polarity 10%, and sign angle 10%. Compare methods before treating two numbers as contradictory.</p></details>
<details><summary>Can two people with the same sign have a low score?</summary><p>The overall score for the same Sun-sign pair is fixed in this tool, but real compatibility can still feel low or high. A shared sign can duplicate strengths and blind spots, while personal experience, emotional needs, communication, and circumstances shape the relationship. Treat the score as a sign-based starting point, not a verdict.</p></details>
<details><summary>How should I use the 83 Aries and Leo example?</summary><p>Use it to learn how to interpret the tool, not as a verdict about two particular people. In the live calculator, edit the sample to Aries and Leo, verify that the total reads 83, compare its four sub-scores with the worked calculation above, and then use the <a href="/compatibility/aries-leo/">full Aries and Leo guide</a> for pair-specific strengths and friction.</p></details>
"""
