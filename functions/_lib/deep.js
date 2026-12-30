// Deep-reading text generation (server-side, Pro/report gated by api.js).
// Authored per-sign blocks combined deterministically; entertainment only.
export const SIGNS = {
  aries:{name:"Aries",element:"Fire",mode:"Cardinal",ruler:"Mars",keywords:"bold, direct, pioneering",gift:"igniting momentum",shadow:"impatience",love:"loves out loud and early — pursuit, honesty, and spark over slow-burn mystery",comm:"blunt and fast, allergic to subtext",trust:"earned by showing up under pressure"},
  taurus:{name:"Taurus",element:"Earth",mode:"Fixed",ruler:"Venus",keywords:"steady, sensual, loyal",gift:"building comfort that lasts",shadow:"stubbornness about change",love:"loves through the senses and consistency — promises kept on schedule",comm:"slow, concrete, and final once stated",trust:"built in layers, almost never rebuilt once broken"},
  gemini:{name:"Gemini",element:"Air",mode:"Mutable",ruler:"Mercury",keywords:"curious, quick, versatile",gift:"connecting ideas and people",shadow:"scattered attention",love:"falls for a mind first — banter and curiosity over drama",comm:"fast, playful, and verbal; processes by talking",trust:"means intellectual honesty and small follow-through"},
  cancer:{name:"Cancer",element:"Water",mode:"Cardinal",ruler:"the Moon",keywords:"intuitive, protective, devoted",gift:"making people feel at home",shadow:"retreating into the shell",love:"loves by nesting — shared meals, remembered details, fierce protection",comm:"indirect and feeling-led; reads tone before words",trust:"built through emotional consistency"},
  leo:{name:"Leo",element:"Fire",mode:"Fixed",ruler:"the Sun",keywords:"radiant, generous, proud",gift:"making moments feel like occasions",shadow:"pride that hears critique as demotion",love:"loves generously and theatrically; being celebrated keeps Leo faithful",comm:"warm, expressive, story-driven",trust:"means loyalty in public, honesty in private"},
  virgo:{name:"Virgo",element:"Earth",mode:"Mutable",ruler:"Mercury",keywords:"precise, helpful, discerning",gift:"quietly fixing broken systems",shadow:"criticism, of self first",love:"loves through usefulness — care shown in acts, not speeches",comm:"precise and understated; edits feelings into facts",trust:"built on competence and consistency over months"},
  libra:{name:"Libra",element:"Air",mode:"Cardinal",ruler:"Venus",keywords:"graceful, fair, partnership-minded",gift:"turning conflict into conversation",shadow:"indecision on hard choices",love:"built for partnership — romance, beauty, fairness, best-friend energy",comm:"diplomatic and fairness-obsessed; hates raised voices",trust:"means fairness under pressure, decisions made together"},
  scorpio:{name:"Scorpio",element:"Water",mode:"Fixed",ruler:"Pluto",keywords:"intense, private, transformative",gift:"seeing beneath the polite surface",shadow:"control and suspicion",love:"all-or-nothing — deep merging and total honesty",comm:"few words, heavy meaning; reveals in layers",trust:"is the whole relationship; betrayal is permanent data"},
  sagittarius:{name:"Sagittarius",element:"Fire",mode:"Mutable",ruler:"Jupiter",keywords:"honest, adventurous, philosophical",gift:"turning setbacks into stories",shadow:"restlessness and bluntness",love:"loves a fellow explorer — honesty, humour, freedom inside commitment",comm:"direct and big-picture, allergic to nagging detail",trust:"means freedom plus honesty, no surveillance"},
  capricorn:{name:"Capricorn",element:"Earth",mode:"Cardinal",ruler:"Saturn",keywords:"ambitious, disciplined, dry-witted",gift:"climbing steadily",shadow:"workaholism and emotional armour",love:"serious and slow — respect first, then brick-by-brick loyalty",comm:"economical and practical; shows care by solving problems",trust:"earned through reliability over time"},
  aquarius:{name:"Aquarius",element:"Air",mode:"Fixed",ruler:"Uranus",keywords:"original, humane, independent",gift:"imagining the future early",shadow:"detachment from feelings",love:"friendship first — shared ideals and freedom to stay themselves",comm:"rational and unconventional; debates ideas, quiet on feelings",trust:"means respect for autonomy and honesty about principles"},
  pisces:{name:"Pisces",element:"Water",mode:"Mutable",ruler:"Neptune",keywords:"compassionate, artistic, dreamy",gift:"feeling what a room needs",shadow:"escapism and soft boundaries",love:"romantic and selfless — soulmate language, artistic devotion",comm:"intuitive and image-led; moods and metaphor",trust:"means emotional gentleness, honesty delivered softly"},
};
const ORDER = Object.keys(SIGNS);
const esc = (x) => String(x ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");

export function compatDeep(aSlug, bSlug, score) {
  const a = SIGNS[aSlug], b = SIGNS[bSlug];
  if (!a || !b) return null;
  const same = aSlug === bSlug;
  return `<h3>${a.name} and ${b.name} — deep reading (${score.total}/100)</h3>
<p><strong>Love (${score.love}/100).</strong> ${a.name} ${a.love}. ${same ? "With two of the same sign, that style doubles: the attraction is instant recognition, and the work is not amplifying each other's blind spots." : `${b.name} ${b.love}. The meeting point is where ${a.element} ${a.element === b.element ? "recognises itself" : `meets ${b.element}`} — chemistry is strongest when neither partner has to translate their basic way of loving.`}</p>
<p><strong>Communication (${score.communication}/100).</strong> ${a.name} is ${a.comm}; ${b.name} is ${b.comm}. ${a.mode === b.mode ? `Both are ${a.mode} signs, so you want change at the same speed — arguments are usually about direction, not pace.` : `As a ${a.mode} sign with a ${b.mode} partner, you move through change at different speeds; naming who leads and who adapts, per topic, prevents most friction.`}</p>
<p><strong>Trust (${score.trust}/100).</strong> For ${a.name}, trust is ${a.trust}. For ${b.name}, trust is ${b.trust}. Ruled by ${a.ruler} and ${b.ruler} respectively, this pair ${a.ruler === b.ruler ? "shares a chart ruler, which gives an unusual sense of speaking the same underlying language" : "answers to different planetary bosses, so loyalty has to be demonstrated in two currencies, not one"}.</p>
<p><strong>Long-term (${score.long_term}/100).</strong> ${a.name}'s gift is ${a.gift}; ${b.name}'s is ${b.gift}. Together that is a real engine. The shadow work is equally specific: ${a.name} must watch ${a.shadow}${same ? " — in both of you" : `, and ${b.name} must watch ${b.shadow}`}. Couples who name these two patterns early, and laugh about them, tend to keep the best of this pairing for decades.</p>
<p><strong>Three practices for this pair:</strong> (1) a weekly check-in in ${a.element === "Water" || b.element === "Water" ? "a calm, private setting — feelings first, logistics second" : "plain language — facts, feelings, one request each"}; (2) protect what ${a.name} needs (${a.keywords}) and what ${b.name} needs (${b.keywords}) as non-negotiable, not as rewards; (3) revisit money and home plans quarterly, because ${a.mode}/${b.mode} pairs drift apart on logistics long before they drift apart on love.</p>
<p class="small">Deep reading from the RealZodiacTest element model. For entertainment; not relationship advice.</p>`;
}

const PLANET_ROLE = {Sun:"identity and vitality",Moon:"emotional needs and instinct",Mercury:"thinking and communication",Venus:"love, taste, and values",Mars:"drive, desire, and conflict style",Jupiter:"growth, luck, and belief",Saturn:"discipline, fear, and mastery",Uranus:"originality and refusal to be normal",Neptune:"dreams, compassion, and illusion",Pluto:"power, depth, and transformation"};
export function chartDeep(placements, ascLon) {
  if (!placements || typeof placements !== "object") return null;
  const signOf = (lon) => SIGNS[ORDER[Math.floor((((lon % 360) + 360) % 360) / 30)]];
  const rows = [];
  for (const [planet, role] of Object.entries(PLANET_ROLE)) {
    const lon = placements[planet];
    if (typeof lon !== "number" || !Number.isFinite(lon)) continue;
    const s = signOf(lon);
    rows.push(`<p><strong>${planet} in ${s.name}</strong> — your ${role} run ${s.element}-style: ${s.keywords}. The gift here is ${s.gift}; the growth edge is ${s.shadow}. Ruled by ${s.ruler}, this placement colours everything ${planet} touches with a ${s.mode.toLowerCase()} tempo.</p>`);
  }
  if (!rows.length) return null;
  let big3 = "";
  if (typeof placements.Sun === "number" && typeof placements.Moon === "number") {
    const sun = signOf(placements.Sun), moon = signOf(placements.Moon);
    big3 = `<p><strong>Your Big Three combination:</strong> a ${sun.name} Sun (${sun.element}) with a ${moon.name} Moon (${moon.element})${typeof ascLon === "number" ? ` and ${signOf(ascLon).name} Rising` : ""}. ${sun.element === moon.element ? "Sun and Moon share an element, so what you want and what you need mostly agree — an inner consistency people feel as confidence." : "Sun and Moon sit in different elements, so what you want and what you need negotiate — the source of both your complexity and your range."}</p>`;
  }
  return `<h3>Your birth chart — deep reading</h3>${big3}${rows.join("")}
<p class="small">Whole-sign houses; placements computed from a real ephemeris in your browser. For entertainment; not professional astrological advice.</p>`;
}

export function cityDeep(top, signSlug) {
  if (!Array.isArray(top) || !top.length) return null;
  const s = SIGNS[signSlug];
  const rows = top.slice(0, 3).map((t, i) => {
    const bd = t.breakdown || {};
    const dims = Object.entries(bd).map(([k, v]) => `${k.replace("_", " ")} ${v}%`).join(" · ");
    return `<p><strong>#${i + 1} ${esc(t.name)}, ${esc(t.state)} — ${esc(t.score)}% match.</strong> ${dims ? `Breakdown: ${esc(dims)}.` : ""} ${i === 0 ? "This is your cosmic home base: the strongest overall fit across pace, outdoors, career, culture, budget, and values." : i === 1 ? "A seriously strong runner-up — compare it with #1 on the dimension you care about most." : "Your free #3 reveal — a genuine fit, and the two cities above it fit even better."}</p>`;
  }).join("");
  return `<h3>Your full Top 3 city matches${s ? ` as a ${s.name}` : ""}</h3>${rows}
<p>${s ? `For ${s.name} (${s.element}, ${s.keywords}), the pattern to notice is which dimensions carry your top cities — that is your sign's gift (${s.gift}) finding a place that rewards it, while your shadow (${s.shadow}) gets less room to run the show.` : ""}</p>
<p class="small">Scoring: your 18 answers (60%) blended with your sign's traits (40%) across six dimensions, against 30 US cities. For entertainment and relocation daydreaming.</p>`;
}

export function dailyPersonal({ sun, moon, rising, transitSun, transitMoon, dateStr }) {
  const s = SIGNS[sun], m = SIGNS[moon], r = rising ? SIGNS[rising] : null;
  const ts = SIGNS[transitSun], tm = SIGNS[transitMoon];
  if (!s || !m || !ts || !tm) return null;
  const rel = (ORDER.indexOf(sun) - ORDER.indexOf(transitSun) + 12) % 12;
  const themes = ["identity and fresh starts","money and resources","messages and short trips","home and family","pleasure, romance, and creativity","work, health, and routine","partnerships and agreements","shared resources and deep change","travel, study, and big questions","career and public life","friends, groups, and future plans","rest, dreams, and letting go"];
  const moonRel = (ORDER.indexOf(moon) - ORDER.indexOf(transitMoon) + 12) % 12;
  const moonTone = moonRel === 0 ? `today's Moon is in your natal Moon sign, ${m.name} — feelings are amplified and honest; schedule the important conversation`
    : [2,4,8,10].includes(moonRel) ? `today's Moon in ${tm.name} harmonises with your ${m.name} Moon — emotional weather is supportive, people meet you halfway`
    : [3,9].includes(moonRel) ? `today's Moon in ${tm.name} squares your ${m.name} Moon — small frictions are information, not verdicts; slow down before reacting`
    : moonRel === 6 ? `today's Moon in ${tm.name} opposes your ${m.name} Moon — someone mirrors a feeling back at you; listen before defending`
    : `today's Moon in ${tm.name} moves at an angle to your ${m.name} Moon — keep the day simple and sensory`;
  return `<h3>Your personalised horoscope — ${esc(dateStr)}</h3>
<p><strong>Love &amp; people.</strong> The Sun in ${ts.name} lights your sector of ${themes[rel]}. With a ${s.name} Sun you lead with ${s.keywords} energy; ${moonTone}.</p>
<p><strong>Work &amp; energy.</strong> ${r ? `Your ${r.name} Rising sets today's presentation: ${r.keywords}. ` : ""}Lean on your gift — ${s.gift} — and guard the shadow: ${s.shadow}. One finished thing beats five started ones today.</p>
<p><strong>Inner weather.</strong> Your ${m.name} Moon needs ${m.element === "Water" ? "gentleness and privacy" : m.element === "Earth" ? "comfort and proof" : m.element === "Air" ? "conversation and air" : "movement and honesty"}; build ten minutes of it into the day on purpose, not as a reward.</p>
<p class="small">Pro edition: today's real Sun and Moon positions read against your natal Big Three (${s.name} Sun, ${m.name} Moon${r ? `, ${r.name} Rising` : ""}). For entertainment.</p>`;
}
