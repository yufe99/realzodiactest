// RealZodiacTest (realzodiactest.com) API — Cloudflare Pages Functions.
// Google OAuth + HMAC session, Pro entitlement + monthly usage quotas,
// saved chart archives, one-time Full Report snapshots, Waffo dual-mode
// test/prod checkout (owner-only in test), webhook crediting. PAYMENTS_KV:
//   user:<email>            account + entitlement + usage counters
//   charts:<email>          saved birth-chart archives (Pro)
//   report:<token>          Full Report snapshot (pending -> paid)
//   reports:<email>         report tokens claimed by an account
//   waffo:setup-test|live   Waffo store setup record per mode
//   waffo:order:<id>        pending/credited checkout orders
//   waffo:dedup:<env>-<id>  webhook idempotency markers
//   quiz:<token>/paid:<token> legacy city-quiz unlock records (kept readable)
//   lead:<email>            saved city-quiz result summaries (opt-in flag kept)
//
// Canonical offer (home/pricing/terms/privacy/refund/manifest aligned):
// Free: unlimited compatibility scores + brief reading, Big Three +
// full placements, city quiz #3 match (Top 3 total; #1/#2 locked), Sun-sign daily horoscope.
// Full Report $6.99 one-time: one report with compatibility deep reading
// + chart deep reading + city Top 3 (#1 best + #2 + #3), permanently viewable by token/account.
// Pro Monthly $9.99/mo: 30 compat deep readings/mo, 3 chart archives,
// 3 full city reports/mo, personalised daily horoscope, save 10 reports.
// Pro Yearly $39/yr best value: 300 compat deep readings/mo, 10 chart
// archives, unlimited city reports (fair use 100/mo), personalised daily
// + 1 annual outlook report/yr, save 100 reports, priority support.
// Auto-renew; cancel hello@realzodiactest.com subject "Cancel Pro" >=24h
// before renewal; 14-day refund on unused report/subscription. 18+.
// Entertainment only. Reviewer waffotester@gmail.com gets Pro Yearly.
import { compatDeep, chartDeep, cityDeep, dailyPersonal, SIGNS } from "./deep.js";
import { CITY_QUIZ } from "./citydata.js";

const SITE_ORIGIN = "https://realzodiactest.com";
const PRICING_PATH = "/pricing/";
const WAFFO_WEBHOOK_URL = `${SITE_ORIGIN}/api/waffo/webhook`;
const WAFFO_OWNER = "yufe99@gmail.com";

const LIMITS = {
  free:    { compat: 0,   chart_archives: 0,  city: 0,   saved_reports: 1 },
  monthly: { compat: 30,  chart_archives: 3,  city: 3,   saved_reports: 10 },
  yearly:  { compat: 300, chart_archives: 10, city: 100, saved_reports: 100 },
};

function json(body, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", ...extraHeaders },
  });
}
function wantsBrowser(request) {
  return (request.headers.get("accept") ?? "").includes("text/html");
}
const hitWindows = new Map();
function rateLimited(key, limit, windowMs) {
  const now = Date.now();
  const entry = hitWindows.get(key);
  if (!entry || now - entry.start > windowMs) {
    hitWindows.set(key, { start: now, count: 1 });
    return false;
  }
  entry.count += 1;
  return entry.count > limit;
}
const clientIp = (request) => request.headers.get("cf-connecting-ip") ?? "unknown";

// --- KV ---------------------------------------------------------------------
const kvBound = (env) => Boolean(env.PAYMENTS_KV);
const userKey = (email) => `user:${email.toLowerCase()}`;
async function kvJson(env, key) {
  if (!kvBound(env)) return null;
  const raw = await env.PAYMENTS_KV.get(key);
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
}
async function kvPut(env, key, value, opts) {
  await env.PAYMENTS_KV.put(key, JSON.stringify(value), opts);
}
function kvNotBound() {
  return json({ error: "kv_not_bound", hint: "Bind PAYMENTS_KV first." }, 503);
}

// --- Auth: Google OAuth + HMAC session cookie --------------------------------
const SESSION_COOKIE = "rzt_session";
const HINT_COOKIE = "shipsite_session_hint";
const STATE_COOKIE = "rzt_oauth_state";
export function googleConnected(env) {
  return Boolean(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.SESSION_SECRET);
}
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64urlJson = (obj) => b64url(new TextEncoder().encode(JSON.stringify(obj)));
function unb64url(str) {
  const pad = str.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (str.length % 4)) % 4);
  return Uint8Array.from(atob(pad), (c) => c.charCodeAt(0));
}
async function hmac(env, data) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.SESSION_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data)));
}
async function makeSession(env, email) {
  const payload = b64urlJson({ email, exp: Date.now() + 30 * 24 * 3600 * 1000 });
  return `${payload}.${await hmac(env, payload)}`;
}
async function readSession(request, env) {
  if (!env.SESSION_SECRET) return null;
  const cookie = request.headers.get("cookie") ?? "";
  let token = null;
  for (const part of cookie.split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === SESSION_COOKIE) token = decodeURIComponent(v.join("="));
  }
  if (!token || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  if ((await hmac(env, payload)) !== sig) return null;
  try {
    const data = JSON.parse(new TextDecoder().decode(unb64url(payload)));
    if (!data.email || data.exp < Date.now()) return null;
    return data;
  } catch { return null; }
}
function sessionCookies(token) {
  return [
    `${SESSION_COOKIE}=${encodeURIComponent(token)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
    `${HINT_COOKIE}=1; Path=/; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
  ];
}
function clearCookies() {
  return [
    `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`,
    `${HINT_COOKIE}=; Path=/; Secure; SameSite=Lax; Max-Age=0`,
  ];
}
const safeReturnTo = (v) => (typeof v === "string" && v.startsWith("/") && !v.startsWith("//") ? v : "/");

// --- Entitlement --------------------------------------------------------------
function planOf(user, env) {
  if (user?.plan !== "pro") return "free";
  const testGranted = user.pro_source === "test" || user.pro_environment === "test";
  if (testGranted && env && String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() === "prod") return "free";
  if (!user.pro_until || user.pro_until > Date.now()) return "pro";
  return "free";
}
function tierOf(user, env) {
  if (planOf(user, env) !== "pro") return "free";
  return (user.waffo_plan === "yearly" || user.billing_period === "yearly") ? "yearly" : "monthly";
}
async function loadUser(env, email) {
  return (await kvJson(env, userKey(email))) ?? { email: email.toLowerCase(), plan: "free" };
}
function usageOf(user) {
  const month = new Date().toISOString().slice(0, 7);
  const u = user.usage && user.usage.month === month ? user.usage : { month, compat: 0, city: 0 };
  return { month, compat: u.compat || 0, city: u.city || 0 };
}

async function authMe(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ signedIn: false, error: "no_session" }, 401);
  const user = await loadUser(env, session.email);
  const tier = tierOf(user, env);
  const usage = usageOf(user);
  const charts = (await kvJson(env, `charts:${user.email}`)) ?? [];
  const reportTokens = (await kvJson(env, `reports:${user.email}`)) ?? [];
  return json({
    signedIn: true,
    user: { email: user.email, name: user.name ?? null, picture: user.picture ?? null },
    email: user.email, name: user.name ?? null, picture: user.picture ?? null,
    plan: planOf(user, env), tier,
    billing_period: tier === "free" ? null : tier,
    pro_until: tier === "free" ? null : (user.pro_until ?? null),
    pro_until_iso: tier !== "free" && user.pro_until ? new Date(user.pro_until).toISOString() : null,
    usage, limits: LIMITS[tier],
    chart_archives_used: Array.isArray(charts) ? charts.length : 0,
    saved_reports_used: Array.isArray(reportTokens) ? reportTokens.length : 0,
  });
}
async function logout(request) {
  const headers = new Headers();
  for (const c of clearCookies()) headers.append("set-cookie", c);
  if (wantsBrowser(request) && request.headers.get("x-requested-with") !== "fetch") {
    headers.set("location", new URL("/", request.url).toString());
    return new Response(null, { status: 303, headers });
  }
  headers.set("content-type", "application/json; charset=utf-8");
  return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
}
async function googleStart(request, env, url) {
  if (!googleConnected(env)) {
    if (wantsBrowser(request)) return Response.redirect(new URL("/?sign_in=google_auth_not_configured", request.url).toString(), 302);
    return json({ error: "google_auth_not_configured", sign_in_ready: false }, 409);
  }
  const state = crypto.randomUUID();
  const returnTo = safeReturnTo(url.searchParams.get("returnTo") || "/");
  const google = new URL("https://accounts.google.com/o/oauth2/v2/auth");
  google.searchParams.set("client_id", env.GOOGLE_CLIENT_ID);
  google.searchParams.set("redirect_uri", `${url.origin}/api/auth/google/callback`);
  google.searchParams.set("response_type", "code");
  google.searchParams.set("scope", "openid email profile");
  google.searchParams.set("state", state);
  const headers = new Headers({ location: google.toString() });
  headers.append("set-cookie", `${STATE_COOKIE}=${encodeURIComponent(b64urlJson({ state, returnTo }))}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  return new Response(null, { status: 302, headers });
}
async function googleCallback(request, env, url) {
  const code = url.searchParams.get("code");
  const state = url.searchParams.get("state");
  const cookie = request.headers.get("cookie") ?? "";
  let expected = null, returnTo = "/";
  for (const part of cookie.split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === STATE_COOKIE) {
      try { const d = JSON.parse(new TextDecoder().decode(unb64url(decodeURIComponent(v.join("="))))); expected = d.state; returnTo = d.returnTo || "/"; } catch { /* invalid */ }
    }
  }
  if (!code || !state || state !== expected) return json({ error: "oauth_state_invalid" }, 400);
  if (!googleConnected(env)) return json({ error: "google_auth_not_configured", sign_in_ready: false }, 400);
  if (!kvBound(env)) return kvNotBound();
  const tokenRes = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      code, client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET,
      redirect_uri: `${url.origin}/api/auth/google/callback`, grant_type: "authorization_code",
    }),
  });
  if (!tokenRes.ok) return json({ error: "google_token_exchange_failed" }, 502);
  const tokens = await tokenRes.json();
  const infoRes = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { authorization: `Bearer ${tokens.access_token}` },
  });
  if (!infoRes.ok) return json({ error: "google_userinfo_failed" }, 502);
  const info = await infoRes.json();
  if (!info.email || info.email_verified === false) return json({ error: "google_email_unverified" }, 403);
  const existing = await kvJson(env, userKey(info.email));
  const user = {
    ...(existing ?? {}),
    email: info.email.toLowerCase(),
    name: info.name ?? null, picture: info.picture ?? null,
    plan: existing?.plan ?? "free", pro_until: existing?.pro_until ?? null,
    created_at: existing?.created_at ?? new Date().toISOString(),
    last_login_at: new Date().toISOString(),
  };
  if (user.email === "waffotester@gmail.com" && planOf(user, env) !== "pro") {
    user.plan = "pro";
    user.pro_until = Date.now() + 366 * 24 * 3600 * 1000;
    user.waffo_plan = "yearly"; user.billing_period = "yearly";
    user.pro_source = "reviewer"; user.pro_environment = "prod";
  }
  await kvPut(env, userKey(user.email), user);
  const headers = new Headers({ location: new URL(safeReturnTo(returnTo), url.origin).toString() });
  for (const c of sessionCookies(await makeSession(env, user.email))) headers.append("set-cookie", c);
  headers.append("set-cookie", `${STATE_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return new Response(null, { status: 302, headers });
}

// --- Usage / deep readings (server-enforced quotas) ---------------------------
async function usageConsume(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (rateLimited(`consume:${clientIp(request)}`, 60, 60000)) return json({ error: "rate_limited" }, 429);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kvBound(env)) return kvNotBound();
  let body = {}; try { body = await request.json(); } catch { /* validated below */ }
  const type = body.type;
  if (!["compat", "chart", "city"].includes(type)) return json({ error: "unknown_type" }, 400);
  const user = await loadUser(env, session.email);
  const tier = tierOf(user, env);
  if (tier === "free") return json({ error: "pro_required", tier }, 403);
  const usage = usageOf(user);
  let html = null;
  if (type === "compat") {
    if (!SIGNS[body.a] || !SIGNS[body.b]) return json({ error: "unknown_sign" }, 400);
    if (usage.compat >= LIMITS[tier].compat) return json({ error: "quota_exceeded", usage, limits: LIMITS[tier] }, 402);
    html = compatDeep(body.a, body.b, scorePairServer(body.a, body.b));
    usage.compat += 1;
  } else if (type === "city") {
    if (usage.city >= LIMITS[tier].city) return json({ error: "quota_exceeded", usage, limits: LIMITS[tier] }, 402);
    let cityTop = null, citySign = body.sign;
    if (body.result_id) {
      const rec = await kvJson(env, `cityresult:${String(body.result_id)}`);
      if (!rec || !Array.isArray(rec.top)) return json({ error: "city_result_not_found" }, 404);
      cityTop = rec.top.slice(0, 3); citySign = rec.sign;
    } else if (Array.isArray(body.top)) {
      cityTop = body.top.slice(0, 3); // legacy clients only; new quiz never sends names
    }
    html = cityDeep(cityTop, citySign);
    if (!html) return json({ error: "invalid_city_payload" }, 400);
    usage.city += 1;
  } else {
    html = chartDeep(body.placements, body.asc);
    if (!html) return json({ error: "invalid_chart_payload" }, 400);
    // Chart deep reading is bounded by archive count, not a monthly counter.
  }
  user.usage = usage;
  await kvPut(env, userKey(user.email), user);
  return json({ ok: true, html, usage, limits: LIMITS[tier], tier });
}
// Mirror of score.py / assets/app.js for the deep-reading header.
function scorePairServer(aSlug, bSlug) {
  const ORDER = Object.keys(SIGNS);
  const EL = { Fire: 92, Earth: 90, Air: 88, Water: 91, "Air|Fire": 88, "Earth|Water": 90, "Earth|Fire": 58, "Fire|Water": 52, "Air|Earth": 60, "Air|Water": 64 };
  const MD = { Cardinal: 55, Fixed: 50, Mutable: 78, "Cardinal|Fixed": 62, "Cardinal|Mutable": 74, "Fixed|Mutable": 70 };
  const ANG = { 0: 70, 1: 62, 2: 88, 3: 48, 4: 95, 5: 58, 6: 66 };
  const RULER_EL = { Mars: "Fire", Venus: "Earth", Mercury: "Air", "the Moon": "Water", "the Sun": "Fire", Pluto: "Water", Jupiter: "Fire", Saturn: "Earth", Uranus: "Air", Neptune: "Water" };
  const BONUS = { "Mars|Venus": 92, "the Moon|the Sun": 90, "Jupiter|Mercury": 80, "the Moon|Venus": 86, "Mars|Pluto": 78, "Mercury|Saturn": 72, "Jupiter|Neptune": 84, "Neptune|Venus": 88, "Jupiter|the Sun": 88, "Pluto|Saturn": 60, "Mars|Saturn": 55, "Mercury|Neptune": 62 };
  const pk = (x, y) => (x === y ? x : [x, y].sort().join("|"));
  const clamp = (x) => Math.max(35, Math.min(98, Math.round(x)));
  const a = SIGNS[aSlug], b = SIGNS[bSlug];
  const element = EL[pk(a.element, b.element)], mode = MD[pk(a.mode, b.mode)];
  const ruler = a.ruler === b.ruler ? 85 : (BONUS[pk(a.ruler, b.ruler)] ?? EL[pk(RULER_EL[a.ruler], RULER_EL[b.ruler])] - 6);
  const yang = (e) => e === "Fire" || e === "Air";
  const polarity = yang(a.element) === yang(b.element) ? 72 : 84;
  const ia = ORDER.indexOf(aSlug), ib = ORDER.indexOf(bSlug);
  const angle = ANG[Math.min(Math.abs(ia - ib), 12 - Math.abs(ia - ib))];
  return {
    total: clamp(element * .40 + mode * .20 + ruler * .20 + polarity * .10 + angle * .10),
    love: clamp(element * .45 + polarity * .20 + angle * .20 + ruler * .15),
    communication: clamp(mode * .35 + ruler * .35 + element * .30),
    trust: clamp(mode * .30 + element * .30 + ruler * .25 + polarity * .15),
    long_term: clamp(element * .35 + mode * .25 + ruler * .20 + angle * .20),
  };
}

// --- Saved chart archives ------------------------------------------------------
async function chartsApi(request, env, url) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kvBound(env)) return kvNotBound();
  const email = session.email.toLowerCase();
  const user = await loadUser(env, email);
  const tier = tierOf(user, env);
  const key = `charts:${email}`;
  let charts = (await kvJson(env, key)) ?? [];
  if (!Array.isArray(charts)) charts = [];
  if (request.method === "GET" || request.method === "HEAD") {
    return json({ ok: true, tier, limit: LIMITS[tier].chart_archives, charts });
  }
  if (request.method === "DELETE") {
    const id = url.searchParams.get("id");
    const next = charts.filter((c) => c.id !== id);
    if (next.length === charts.length) return json({ error: "chart_not_found" }, 404);
    await kvPut(env, key, next);
    return json({ ok: true, charts: next });
  }
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (tier === "free") return json({ error: "pro_required", tier }, 403);
  if (charts.length >= LIMITS[tier].chart_archives) {
    return json({ error: "archive_limit_reached", tier, limit: LIMITS[tier].chart_archives }, 402);
  }
  let body = {}; try { body = await request.json(); } catch { /* validated */ }
  const chart = body.chart;
  if (!chart || typeof chart !== "object" || !chart.placements) return json({ error: "chart_required" }, 400);
  const record = { id: `chart_${Date.now().toString(36)}_${crypto.randomUUID().slice(0, 8)}`, saved_at: new Date().toISOString(), chart };
  charts.push(record);
  await kvPut(env, key, charts);
  return json({ ok: true, chart: record, used: charts.length, limit: LIMITS[tier].chart_archives });
}

// --- Personalised daily horoscope (Pro) ---------------------------------------
async function dailyApi(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kvBound(env)) return kvNotBound();
  let body = {}; try { body = await request.json(); } catch { /* validated */ }
  const user = await loadUser(env, session.email);
  const tier = tierOf(user, env);
  if (tier === "free") return json({ error: "pro_required", tier }, 403);
  // Transit signs are computed client-side from the real ephemeris and
  // validated here; entitlement is enforced server-side.
  const html = dailyPersonal({
    sun: body.sun, moon: body.moon, rising: body.rising,
    transitSun: body.transitSun, transitMoon: body.transitMoon,
    dateStr: new Date().toLocaleDateString("en-US", { weekday: "long", year: "numeric", month: "long", day: "numeric", timeZone: "UTC" }),
  });
  if (!html) return json({ error: "invalid_daily_payload", hint: "Send sun/moon/rising and transitSun/transitMoon sign slugs." }, 400);
  return json({ ok: true, html, tier });
}

// --- Waffo checkout -------------------------------------------------------------
// Dual mode via WAFFO_ENVIRONMENT=test|prod (default test):
//   test: WAFFO_TEST_PRIVATE_KEY (secret) + WAFFO_TEST_STORE_ID (var)
//   prod: WAFFO_PRIVATE_KEY (secret) + WAFFO_STORE_ID (var)
// WAFFO_MERCHANT_ID is account-wide. Store ID may come from
// ?storeId=STO_... on the first admin-setup run of that mode.
// Admin-setup auth: signed-in owner OR x-admin-token == ADMIN_SETUP_TOKEN.
function waffoMode(env) {
  const test = String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() !== "prod";
  return {
    test, environment: test ? "test" : "prod",
    privateKey: test ? env.WAFFO_TEST_PRIVATE_KEY : env.WAFFO_PRIVATE_KEY,
    privateKeyName: test ? "WAFFO_TEST_PRIVATE_KEY" : "WAFFO_PRIVATE_KEY",
    storeId: test ? env.WAFFO_TEST_STORE_ID : env.WAFFO_STORE_ID,
    storeIdName: test ? "WAFFO_TEST_STORE_ID" : "WAFFO_STORE_ID",
    setupKey: test ? "waffo:setup-test" : "waffo:setup-live",
  };
}
const WAFFO_PRODUCTS = {
  monthly: { name: "RealZodiacTest Pro — monthly", amount: "9.99", billingPeriod: "monthly", days: 31, kind: "subscription",
    description: "Pro Monthly: 30 compatibility deep readings/month, 3 birth-chart archives, 3 full city reports/month, personalised daily horoscope, save 10 reports. Auto-renews monthly; cancel by emailing hello@realzodiactest.com with subject Cancel Pro at least 24 hours before renewal. Entertainment only." },
  yearly: { name: "RealZodiacTest Pro — yearly", amount: "39.00", billingPeriod: "yearly", days: 366, kind: "subscription",
    description: "Pro Yearly (best value): 300 compatibility deep readings/month, 10 birth-chart archives, unlimited full city reports (fair use 100/month), personalised daily horoscope plus 1 annual outlook report/year, save 100 reports, priority support. Auto-renews yearly; cancel by emailing hello@realzodiactest.com with subject Cancel Pro at least 24 hours before renewal. Entertainment only." },
  report: { name: "RealZodiacTest Full Report — one-time", amount: "6.99", billingPeriod: null, days: 0, kind: "onetime",
    description: "One complete report: compatibility deep reading + birth-chart deep reading + zodiac city Top 3 (#1 best match, #2 and #3) with six-dimension breakdown. One-time purchase, no subscription, no auto-renewal. Viewable permanently by report link or account. Entertainment only." },
};
function cappedProUntil(planKey, periodEnd, user, creditEnv, extend) {
  const now = Date.now();
  const testGranted = user?.pro_source === "test" || user?.pro_environment === "test";
  const existing = testGranted && creditEnv === "prod" ? 0 : (user?.pro_until || 0);
  const base = extend ? Math.max(now, existing) : now;
  const cap = base + WAFFO_PRODUCTS[planKey].days * 24 * 3600 * 1000;
  const candidate = Number.isFinite(periodEnd) && periodEnd > now ? periodEnd : cap;
  return Math.min(Math.max(candidate, Math.min(existing, cap)), cap);
}
const WAFFO_WEBHOOK_EVENTS = ["order.completed", "subscription.activated", "subscription.payment_succeeded", "subscription.renewed", "subscription.recovered", "subscription.plan_changed", "subscription.canceling", "subscription.canceled", "subscription.past_due", "refund.succeeded"];
const waffoConfigured = (env) => Boolean(env.WAFFO_MERCHANT_ID && String(waffoMode(env).privateKey || "").trim());
async function readWaffoSetup(env) { try { return await kvJson(env, waffoMode(env).setupKey); } catch { return null; } }
async function waffoReady(env) {
  if (!waffoConfigured(env) || !kvBound(env)) return null;
  const setup = await readWaffoSetup(env);
  return setup?.ready && setup.products?.monthly && setup.products?.yearly && setup.products?.report ? setup : null;
}
function waffoKeyBytes(raw) {
  const s = String(raw || "").replace(/-----BEGIN [^-]+-----/g, "").replace(/-----END [^-]+-----/g, "").replace(/\s+/g, "");
  const bin = atob(s); return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function waffoPost(env, path, bodyObj) {
  const bodyStr = JSON.stringify(bodyObj);
  const ts = Math.floor(Date.now() / 1000).toString();
  const hash = b64url(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(bodyStr))).replace(/-/g, "+").replace(/_/g, "/");
  const hashB64 = hash + "=".repeat((4 - (hash.length % 4)) % 4);
  const key = await crypto.subtle.importKey("pkcs8", waffoKeyBytes(waffoMode(env).privateKey), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(`POST\n${path}\n${ts}\n${hashB64}`));
  const sigB64 = btoa(String.fromCharCode(...new Uint8Array(sig)));
  const res = await fetch(`https://api.waffo.ai${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Merchant-Id": env.WAFFO_MERCHANT_ID, "X-Timestamp": ts, "X-Signature": sigB64 },
    body: bodyStr, signal: AbortSignal.timeout(20000),
  });
  return { status: res.status, data: await res.json().catch(() => null) };
}
const unwrap = (e) => (e && typeof e === "object" ? (e.data && typeof e.data === "object" ? e.data : e) : null);

async function isAdmin(request, env) {
  const token = request.headers.get("x-admin-token") || "";
  if (env.ADMIN_SETUP_TOKEN && token && token.trim() === String(env.ADMIN_SETUP_TOKEN).trim()) return true;
  const session = await readSession(request, env);
  return Boolean(session && session.email.toLowerCase() === WAFFO_OWNER);
}

async function waffoAdminSetup(request, env, url) {
  if (!(await isAdmin(request, env))) return json({ error: "forbidden", hint: "Sign in as owner or send x-admin-token." }, 403);
  if (!kvBound(env)) return kvNotBound();
  const mode = waffoMode(env);
  if (!waffoConfigured(env)) return json({ ok: false, error: "waffo_not_configured", environment: mode.environment, hint: `Set ${mode.privateKeyName} secret (${mode.environment} key) on the Pages project zodiac-test first (wrangler pages secret put ${mode.privateKeyName} --project-name zodiac-test).` }, 503);
  const existing = (await readWaffoSetup(env)) || {};
  const storeId = url.searchParams.get("storeId") || mode.storeId || existing.store_id || null;
  if (!storeId) return json({ ok: false, error: "store_id_required", environment: mode.environment, hint: `Set ${mode.storeIdName} var, or call /api/waffo/admin-setup?storeId=STO_xxx as owner.` }, 503);
  const products = { ...(existing.products || {}) };
  const createdNow = [];
  const recreate = new Set((url.searchParams.get("recreate") || "").split(",").map((x) => x.trim()).filter(Boolean));
  const replaced = {};
  for (const [planKey, plan] of Object.entries(WAFFO_PRODUCTS)) {
    if (products[planKey] && !recreate.has(planKey)) continue;
    if (products[planKey]) replaced[planKey] = products[planKey];
    const successUrl = planKey === "report" ? `${SITE_ORIGIN}/report/?pending=1` : `${SITE_ORIGIN}${PRICING_PATH}?waffo_success=1`;
    const created = plan.kind === "onetime"
      ? await waffoPost(env, "/v1/actions/onetime-product/create-product", {
          storeId, name: mode.test ? `${plan.name} (test)` : plan.name, description: plan.description,
          prices: { USD: { amount: plan.amount, taxCategory: "digital_goods" } }, successUrl,
        })
      : await waffoPost(env, "/v1/actions/subscription-product/create-product", {
          storeId, name: mode.test ? `${plan.name} (test)` : plan.name, description: plan.description,
          billingPeriod: plan.billingPeriod,
          prices: { USD: { amount: plan.amount, taxCategory: "saas" } }, successUrl,
        });
    const d = unwrap(created.data); const product = (d && (d.product || d)) || {};
    if (created.status >= 300 || !product.id) return json({ ok: false, step: `create_${planKey}`, http_status: created.status, response: created.data }, 502);
    const pub = await waffoPost(env, plan.kind === "onetime" ? "/v1/actions/onetime-product/publish-product" : "/v1/actions/subscription-product/publish-product", { id: product.id });
    if (pub.status >= 300) products[planKey + "_publish_warning"] = pub.status;
    products[planKey] = product.id; createdNow.push(planKey);
  }
  let webhookRegistered = Boolean(existing.webhook_registered && existing.store_id === storeId && existing.webhook_events_v === 2);
  if (!webhookRegistered) {
    const hook = await waffoPost(env, "/v1/actions/store/add-webhook", {
      storeId, channel: "http", url: WAFFO_WEBHOOK_URL,
      events: WAFFO_WEBHOOK_EVENTS, testMode: mode.test,
    });
    if (hook.status >= 300) return json({ ok: false, step: "add_webhook", http_status: hook.status, response: hook.data }, 502);
    webhookRegistered = true;
  }
  const setup = {
    store_id: storeId, products, replaced_products: { ...(existing.replaced_products || {}), ...replaced },
    ready: Boolean(products.monthly && products.yearly && products.report),
    webhook_url: WAFFO_WEBHOOK_URL, webhook_registered: webhookRegistered,
    webhook_events_v: 2, webhook_events: WAFFO_WEBHOOK_EVENTS,
    environment: mode.environment, test_mode: mode.test, at: new Date().toISOString(),
  };
  await kvPut(env, mode.setupKey, setup);
  return json({ ok: true, environment: mode.environment, test_mode: mode.test, created_now: createdNow, setup });
}

async function waffoCheckout(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (rateLimited(`checkout:${clientIp(request)}`, 20, 60000)) return json({ error: "rate_limited" }, 429);
  let body = {}; try { body = await request.json(); } catch { /* default */ }
  const alias = { pro: "monthly", "pro-annual": "yearly", annual: "yearly", "full-report": "report" };
  const planKey = alias[body.plan] || body.plan || "monthly";
  if (!WAFFO_PRODUCTS[planKey]) return json({ error: "unknown_plan" }, 400);
  const session = await readSession(request, env);
  const mode = waffoMode(env);
  // Subscriptions attach to an account; the one-time report may be bought
  // as a guest and claimed later by token. Test mode is owner-only so a
  // sandbox card can never hand a visitor a free plan/report.
  if (planKey !== "report" && !session) {
    return json({ error: "auth_required", sign_in: `/api/auth/google/start?returnTo=${PRICING_PATH}` }, 401);
  }
  if (mode.test && (!session || session.email.toLowerCase() !== WAFFO_OWNER)) {
    return json({ error: "test_mode_owner_only", environment: "test" }, 403);
  }
  if (!kvBound(env)) return kvNotBound();
  const setup = await waffoReady(env);
  if (!setup) return json({ error: "store_not_ready", environment: mode.environment }, 503);
  const email = session ? session.email.toLowerCase() : null;
  let reportToken = null;
  if (planKey === "report") {
    reportToken = crypto.randomUUID();
    const snapshot = body.report && typeof body.report === "object" ? body.report : {};
    if (snapshot.city && typeof snapshot.city === "object") {
      const rid = snapshot.city.result_id;
      if (rid) {
        const rec = await kvJson(env, `cityresult:${String(rid)}`);
        if (rec && Array.isArray(rec.top)) {
          snapshot.city = { sign: rec.sign, result_id: rid, top: rec.top.slice(0, 3), profile: rec.profile };
        } else { delete snapshot.city.top; }
      } else if (Array.isArray(snapshot.city.top)) {
        snapshot.city.top = snapshot.city.top.slice(0, 3); // legacy snapshot
      }
    }
    if (JSON.stringify(snapshot).length > 60000) return json({ error: "report_snapshot_too_large" }, 400);
    await kvPut(env, `report:${reportToken}`, {
      token: reportToken, status: "pending", email, snapshot,
      environment: mode.environment, created_at: new Date().toISOString(),
    });
  }
  const orderId = `ord_${Date.now().toString(36)}_${crypto.randomUUID().slice(0, 8)}`;
  const order = {
    id: orderId, email, plan: planKey, report_token: reportToken,
    amount: WAFFO_PRODUCTS[planKey].amount, status: "pending",
    created_at: new Date().toISOString(),
    environment: mode.environment, test_mode: mode.test,
    source: mode.test ? "test" : "waffo",
  };
  await kvPut(env, `waffo:order:${orderId}`, order);
  const successUrl = planKey === "report"
    ? `${SITE_ORIGIN}/report/?token=${reportToken}`
    : `${SITE_ORIGIN}/account/?waffo_success=1`;
  const sess = await waffoPost(env, "/v1/actions/checkout/create-session", {
    productId: setup.products[planKey], currency: "USD",
    ...(email ? { buyerEmail: email } : {}),
    successUrl, orderMerchantExternalId: orderId,
    metadata: { plan: planKey, email: email || "", environment: mode.environment, reportToken: reportToken || "" },
  });
  const d = unwrap(sess.data);
  const checkoutUrl = d && (d.checkoutUrl || (d.session && d.session.checkoutUrl));
  if (sess.status >= 300 || !checkoutUrl) return json({ error: "checkout_failed", http_status: sess.status, response: sess.data }, 502);
  order.waffo_session_id = d.sessionId || null;
  await kvPut(env, `waffo:order:${orderId}`, order);
  // Server-only: written once the provider checkout exists. The order
  // reference is a digest of the provider's opaque checkout id; the raw id,
  // the checkout URL and anything the browser sent are never stored.
  await recordServerEvent(env, "checkout_started", {
    plan_id: planKey,
    order_id: await digestRef(d.sessionId || (d.session && d.session.id) || null),
    provider: "waffo",
    ...(mode.test ? { test: true } : {}),
    ...(request.headers.get("x-shipsite-probe") ? { probe: 1 } : {}),
  });
  return json({ checkout_url: checkoutUrl, order_id: orderId, plan: planKey, environment: mode.environment, test_mode: mode.test, report_token: reportToken });
}

// Waffo platform public keys (official SDK; test then production).
const WAFFO_WEBHOOK_KEYS = [
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxnmRY6yMMA3lVqmAU6ZGb1sjL/+r/z6E+ZjkXaDAKiqOhk9rpazni0bNsGXwmftTPk9jy2wn+j6JHODD/WH/SCnSfvKkLIjy4Hk7BuCgB174C0ydan7J+KgXLkOwgCAxxB68t2tezldwo74ZpXgnF49opzMvQ9prEwIAWOE+kV9iK6gx/AckSMtHIHpUesoPDkldpmFHlB2qpf1vsFTZ5kD6DmGl+2GIVK01aChy2lk8pLv0yUMu18v44sLkO5M44TkGPJD9qG09wrvVG2wpOTVCn1n5pP8P+HRLcgzbUB3OlZVfdFurn6EZwtyL4ZD9kdkQ4EZE/9inKcp3c1h4xwIDAQAB",
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAz+xApdTIb4ua+DgZKQ54iBsD82ybyhGCLRETONW4Jgbb3A8DUM1LqBk6r/CmTOCHqLalTQHNigvP3R5zkDNXiRJz6gA4MJ/+8K0+mnEE2RISQzN+Qu65TNd6svb+INm/kMaftY4uIXr6y6kchtTJdwnQhcKdAL2v7h7IFnkVelQsKxDdb2PqX8xX/qwd01iXvMcpCCaXovUwZsxH2QN5ZKBTseJivbhUeyJCco4fdUyxOMHe2ybCVhyvim2uxAl1nkvL5L8RCWMCAV55LLo09OhmLahz/DYNu13YLVP6dvIT09ZFBYU6Owj1NxdinTynlJCFS9VYwBgmftosSE1UdwIDAQAB",
];
async function verifyWaffoWebhook(raw, header) {
  if (!header) return null;
  let t = "", v1 = "";
  for (const pair of header.split(",")) {
    const i = pair.indexOf("="); if (i < 0) continue;
    const k = pair.slice(0, i).trim(), v = pair.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") v1 = v;
  }
  if (!t || !v1) return null;
  const ts = Number(t);
  if (!Number.isNaN(ts) && Math.abs(Date.now() - ts) > 45 * 60 * 1000) return null;
  let sig; try { sig = waffoKeyBytes(v1); } catch { return null; }
  for (let i = 0; i < WAFFO_WEBHOOK_KEYS.length; i++) {
    try {
      const key = await crypto.subtle.importKey("spki", waffoKeyBytes(WAFFO_WEBHOOK_KEYS[i]), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
      if (await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, sig, new TextEncoder().encode(`${t}.${raw}`))) return i === 0 ? "test" : "prod";
    } catch { /* next key */ }
  }
  return null;
}

async function claimReport(env, email, token) {
  if (!email || !token) return;
  const key = `reports:${email.toLowerCase()}`;
  const list = (await kvJson(env, key)) ?? [];
  if (Array.isArray(list) && !list.includes(token)) {
    list.push(token);
    await kvPut(env, key, list);
  }
}

async function waffoWebhook(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const raw = await request.text();
  const hookEnv = await verifyWaffoWebhook(raw, request.headers.get("X-Waffo-Signature"));
  if (!hookEnv) return new Response("invalid signature", { status: 401 });
  if (!kvBound(env)) return kvNotBound();
  let evt; try { evt = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
  const type = evt.eventType || request.headers.get("X-Waffo-Event") || evt.type || "";
  const done = (result, extra = {}) => json({ received: true, result, ...extra });
  const d = (evt.data && typeof evt.data === "object") ? evt.data : {};
  const externalId = d.orderMerchantExternalId || d.merchantExternalId || (d.order && d.order.merchantExternalId) || evt.orderMerchantExternalId || null;
  const eventId = evt.id || d.orderId || externalId;
  if (eventId) {
    const dedupKey = `waffo:dedup:${hookEnv}-${eventId}`;
    if (await kvJson(env, dedupKey).catch(() => null)) return done("duplicate");
    await kvPut(env, dedupKey, { at: new Date().toISOString(), type });
  }
  let order = externalId ? await kvJson(env, `waffo:order:${externalId}`).catch(() => null) : null;
  const meta = d.orderMetadata || d.metadata || {};
  const email = (order?.email || d.buyerEmail || meta.email || "").toLowerCase();

  if (type === "refund.succeeded") {
    await recordServerEvent(env, "refund", {
      plan: order?.plan || meta.plan || null,
      amount_usd: amountOf(d.amount, d.refundAmount, d.refundedAmount, d.order && d.order.amount, order?.amount),
      ...(hookEnv === "test" ? { test: true } : {}),
    });
    if (order?.plan === "report" && order.report_token) {
      const report = await kvJson(env, `report:${order.report_token}`);
      if (report) { report.status = "refunded"; await kvPut(env, `report:${order.report_token}`, report); }
      return done("report_refunded");
    }
    if (email) {
      const user = await loadUser(env, email);
      if (user.pro_environment === hookEnv || hookEnv === "prod") {
        user.plan = "free"; user.pro_until = Date.now(); user.updated_at = new Date().toISOString();
        await kvPut(env, userKey(email), user);
      }
    }
    return done("subscription_refunded");
  }
  if (["subscription.canceling", "subscription.canceled", "subscription.past_due"].includes(type)) {
    // Access continues to the end of the paid period; record the state.
    if (email) {
      const user = await loadUser(env, email);
      user.subscription_state = type; user.updated_at = new Date().toISOString();
      await kvPut(env, userKey(email), user);
    }
    return done("state_recorded", { type });
  }
  if (!["order.completed", "subscription.activated", "subscription.payment_succeeded", "subscription.renewed", "subscription.recovered", "subscription.plan_changed"].includes(type)) {
    return done("ignored_type", { ignored: type });
  }
  const planKey = order?.plan || meta.plan || null;
  if (planKey === "report") {
    const token = order?.report_token || meta.reportToken || "";
    if (!token) return done("no_report_token", { warning: "no_report_token" });
    if (hookEnv === "test" && email && email !== WAFFO_OWNER) return done("ignored_test_non_owner");
    const report = (await kvJson(env, `report:${token}`)) ?? { token, snapshot: {} };
    if (report.status !== "paid") {
      report.status = "paid"; report.paid_at = new Date().toISOString();
      report.email = report.email || email || null; report.environment = hookEnv;
      await kvPut(env, `report:${token}`, report);
      await recordServerEvent(env, "purchase", {
        plan: "report",
        amount_usd: amountOf(order?.amount, WAFFO_PRODUCTS.report.amount, d.amount),
        ...(hookEnv === "test" ? { test: true } : {}),
      });
    }
    if (report.email) await claimReport(env, report.email, token);
    if (order) { order.status = "credited"; order.credited_at = new Date().toISOString(); await kvPut(env, `waffo:order:${order.id}`, order); }
    return done("report_paid", { environment: hookEnv });
  }
  if (!email || !WAFFO_PRODUCTS[planKey] || planKey === "report") return done("no_buyer_or_plan", { warning: "no_buyer_or_plan" });
  if (order?.status === "credited" && !["subscription.renewed", "subscription.recovered"].includes(type)) return done("already_credited");
  if (hookEnv === "test" && email !== WAFFO_OWNER) return done("ignored_test_non_owner", { environment: "test" });
  const user = await loadUser(env, email);
  if (!user.created_at) user.created_at = new Date().toISOString();
  if (hookEnv === "test" && user.pro_environment === "prod" && user.plan === "pro") return done("ignored_test_over_prod");
  const periodEnd = Date.parse(d.currentPeriodEnd || d.current_period_end || (d.subscription && d.subscription.currentPeriodEnd) || "");
  user.plan = "pro";
  user.pro_until = cappedProUntil(planKey, periodEnd, user, hookEnv, ["subscription.renewed", "subscription.recovered"].includes(type));
  user.waffo_plan = planKey; user.billing_period = planKey;
  user.pro_source = hookEnv === "test" ? "test" : "waffo";
  user.pro_environment = hookEnv;
  user.subscription_state = "active";
  user.updated_at = new Date().toISOString();
  await kvPut(env, userKey(email), user);
  if (order) { order.status = "credited"; order.credited_at = new Date().toISOString(); await kvPut(env, `waffo:order:${order.id}`, order); }
  await recordServerEvent(env, "purchase", {
    plan: planKey,
    amount_usd: amountOf(order?.amount, WAFFO_PRODUCTS[planKey]?.amount, d.amount),
    ...(hookEnv === "test" ? { test: true } : {}),
  });
  return done("credited", { plan: planKey, pro_until: user.pro_until, environment: hookEnv });
}

async function waffoReconcile(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  const email = session.email.toLowerCase();
  const mode = waffoMode(env);
  if (mode.test && email !== WAFFO_OWNER) return json({ error: "test_mode_owner_only" }, 403);
  const setup = await waffoReady(env);
  if (!setup) return json({ ok: false, error: "store_not_ready", environment: mode.environment }, 503);
  const query = `query ($storeId: String!) { subscriptionOrders(storeId: $storeId) { id buyerEmail status billingPeriod currentPeriodStart currentPeriodEnd testMode createdAt subscriptionProduct { id name } } }`;
  const res = await waffoPost(env, "/v1/graphql", { query, variables: { storeId: setup.store_id } });
  const orders = res.data?.data?.subscriptionOrders || res.data?.subscriptionOrders || [];
  if (res.status >= 300 || !Array.isArray(orders)) return json({ ok: false, error: "waffo_query_failed", http_status: res.status, response: res.data }, 502);
  const productIds = new Set([setup.products.monthly, setup.products.yearly]);
  const mine = orders.filter((o) => String(o.buyerEmail || "").toLowerCase() === email && productIds.has(o.subscriptionProduct?.id) && Boolean(o.testMode) === mode.test);
  const paid = mine.filter((o) => !["canceled", "cancelled", "pending", "incomplete", "failed", "expired"].includes(String(o.status || "").toLowerCase()));
  if (!paid.length) return json({ ok: true, upgraded: false, found: mine.length, environment: mode.environment });
  paid.sort((a, b) => Date.parse(b.currentPeriodEnd || b.createdAt || 0) - Date.parse(a.currentPeriodEnd || a.createdAt || 0));
  const best = paid[0];
  const planKey = best.subscriptionProduct?.id === setup.products.yearly || String(best.billingPeriod).toLowerCase().includes("year") ? "yearly" : "monthly";
  const user = await loadUser(env, email);
  if (!user.created_at) user.created_at = new Date().toISOString();
  if (mode.test && user.pro_environment === "prod" && user.plan === "pro") return json({ ok: true, upgraded: false, reason: "prod_record_kept" });
  const periodEnd = Date.parse(best.currentPeriodEnd || "");
  user.plan = "pro";
  user.pro_until = cappedProUntil(planKey, periodEnd, user, mode.environment, false);
  user.waffo_plan = planKey; user.billing_period = planKey; user.waffo_subscription_id = best.id;
  user.pro_source = mode.test ? "test" : "waffo"; user.pro_environment = mode.environment;
  user.updated_at = new Date().toISOString();
  await kvPut(env, userKey(email), user);
  return json({ ok: true, upgraded: true, plan: "pro", waffo_plan: planKey, pro_until: user.pro_until, environment: mode.environment });
}

// --- Full Report viewing ---------------------------------------------------------
async function reportApi(request, env, url) {
  if (!kvBound(env)) return kvNotBound();
  const session = await readSession(request, env);
  if (request.method === "POST") {
    // Claim a token report into the signed-in account.
    if (!session) return json({ error: "auth_required" }, 401);
    let body = {}; try { body = await request.json(); } catch { /* validated */ }
    const token = String(body.token || "");
    const report = /^[A-Za-z0-9-]{8,64}$/.test(token) ? await kvJson(env, `report:${token}`) : null;
    if (!report) return json({ error: "report_not_found" }, 404);
    if (report.status !== "paid") return json({ error: "report_not_paid", status: report.status }, 402);
    await claimReport(env, session.email, token);
    if (!report.email) { report.email = session.email.toLowerCase(); await kvPut(env, `report:${token}`, report); }
    return json({ ok: true, claimed: true });
  }
  const token = url.searchParams.get("token") || "";
  if (token) {
    if (!/^[A-Za-z0-9-]{8,64}$/.test(token)) return json({ error: "invalid_token" }, 400);
    const report = await kvJson(env, `report:${token}`);
    if (!report) return json({ error: "report_not_found" }, 404);
    if (report.status !== "paid") return json({ ok: true, paid: false, status: report.status });
    const snap = report.snapshot || {};
    const deep = {};
    if (snap.compat && SIGNS[snap.compat.a] && SIGNS[snap.compat.b]) {
      deep.compat = compatDeep(snap.compat.a, snap.compat.b, scorePairServer(snap.compat.a, snap.compat.b));
    }
    if (snap.chart && snap.chart.placements) deep.chart = chartDeep(snap.chart.placements, snap.chart.asc);
    if (snap.city && snap.city.top) deep.city = cityDeep(snap.city.top, snap.city.sign);
    return json({ ok: true, paid: true, report, deep });
  }
  if (!session) return json({ error: "auth_required" }, 401);
  const tokens = (await kvJson(env, `reports:${session.email.toLowerCase()}`)) ?? [];
  const reports = [];
  for (const t of Array.isArray(tokens) ? tokens : []) {
    const r = await kvJson(env, `report:${t}`);
    if (r) reports.push({ token: t, status: r.status, paid_at: r.paid_at || null, created_at: r.created_at || null });
  }
  return json({ ok: true, reports });
}

// --- Legacy verify (old city-quiz unlock tokens stay readable) ------------------
async function legacyVerify(env, url) {
  if (!kvBound(env)) return kvNotBound();
  const token = url.searchParams.get("token") || "";
  if (!/^[A-Za-z0-9-]{8,64}$/.test(token)) return json({ error: "Invalid unlock token." }, 400);
  const [paid, quiz] = await Promise.all([kvJson(env, `paid:${token}`), kvJson(env, `quiz:${token}`)]);
  return json({ paid: Boolean(paid), orderId: paid?.orderId ?? null, quiz: quiz ? { zodiac: quiz.zodiac ?? null, answers: quiz.answers ?? null } : null });
}



// --- City quiz scoring (server-side; paid #1/#2 never reach the client) ------
// Free reveal is #3 only. Full Top 3 lives in KV cityresult:<id>; checkout
// and Pro reveal resolve it server-side after entitlement checks.
const CITY_DIMS = ["pace", "outdoor", "career_ambition", "nightlife", "budget_flex", "liberal"];
async function cityQuizScore(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (rateLimited(`cityquiz:${clientIp(request)}`, 30, 60000)) return json({ error: "rate_limited" }, 429);
  if (!kvBound(env)) return kvNotBound();
  let body = {}; try { body = await request.json(); } catch { /* validated */ }
  const signSlug = String(body.sign || "").toLowerCase();
  const sign = SIGNS[signSlug];
  if (!sign) return json({ error: "invalid_sign" }, 400);
  const zodiac = CITY_QUIZ.zodiacs.find((z) => z.sign === sign.name);
  if (!zodiac) return json({ error: "invalid_sign" }, 400);
  const answers = body.answers && typeof body.answers === "object" ? body.answers : {};
  const profile = {};
  for (const dim of CITY_DIMS) {
    const vals = answers[dim];
    if (!Array.isArray(vals) || vals.length !== 3 || vals.some((v) => typeof v !== "number" || v < 1 || v > 5)) {
      return json({ error: "invalid_answers", dim }, 400);
    }
    profile[dim] = vals.reduce((a, b) => a + b, 0) / vals.length;
  }
  const scored = CITY_QUIZ.cities.map((city) => {
    let total = 0; const breakdown = {};
    for (const k of CITY_DIMS) {
      const blended = profile[k] * 0.6 + (zodiac.traits[k] || 3) * 0.4;
      const sim = 5 - Math.abs(blended - city.scores[k]);
      breakdown[k] = Math.round((sim / 5) * 100);
      total += sim;
    }
    return { name: city.name, state: city.state, score: Math.round((total / (CITY_DIMS.length * 5)) * 100),
      breakdown, desc: city.desc, vibe: city.vibe, stats: city.stats };
  }).sort((a, b) => b.score - a.score);
  const top = scored.slice(0, 3);
  const resultId = crypto.randomUUID();
  await kvPut(env, `cityresult:${resultId}`, {
    sign: signSlug, top, profile, created_at: new Date().toISOString(),
  }, { expirationTtl: 180 * 24 * 3600 });
  const free = top[2];
  const hook = CITY_QUIZ.hooks[free.name] || {};
  const hookText = (profile.pace > 3.2 || profile.career_ambition > 3.2) ? hook.fast : hook.slow;
  return json({
    ok: true, result_id: resultId, sign: signSlug,
    free: { rank: 3, name: free.name, state: free.state, score: free.score, desc: free.desc, vibe: free.vibe, stats: free.stats, hook: hookText || null },
    locked: [{ rank: 1 }, { rank: 2 }],
  });
}

// --- Saved city-quiz results (email capture, real KV storage) ----------------
// Stores the email + a result summary (free #3 city only, never paid #1/#2)
// so the result can be retrieved on request. Marketing use requires the
// separate opt-in flag; without it the record is storage only. No email is
// sent by this endpoint (no sending infrastructure bound yet).
const LEAD_SIGNS = new Set(["aries","taurus","gemini","cancer","leo","virgo","libra","scorpio","sagittarius","capricorn","aquarius","pisces"]);
async function saveResultsLead(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (!kvBound(env)) return kvNotBound();
  if (rateLimited(`lead:${clientIp(request)}`, 10, 3600 * 1000)) return json({ error: "rate_limited" }, 429);
  let body;
  try { body = await request.json(); } catch { return json({ error: "invalid_json" }, 400); }
  if (body.website) return json({ ok: true, saved: true }); // honeypot: silently drop bots
  const email = String(body.email || "").trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 254) return json({ error: "invalid_email" }, 400);
  const sign = String(body.sign || "").toLowerCase();
  if (!LEAD_SIGNS.has(sign)) return json({ error: "invalid_sign" }, 400);
  const city = String(body.city || "").trim().slice(0, 80);
  const state = String(body.state || "").trim().slice(0, 40);
  const score = Math.round(Number(body.score));
  if (!city || !Number.isFinite(score) || score < 0 || score > 100) return json({ error: "invalid_result" }, 400);
  const key = `lead:${email}`;
  const existing = (await kvJson(env, key)) || { email, results: [], opt_in: false, created_at: new Date().toISOString() };
  existing.results = [{ sign, city, state, score, saved_at: new Date().toISOString(), source: "zodiac-city-match" },
    ...(Array.isArray(existing.results) ? existing.results : [])].slice(0, 20);
  if (body.opt_in === true) existing.opt_in = true;
  existing.updated_at = new Date().toISOString();
  await kvPut(env, key, existing);
  return json({ ok: true, saved: true, opt_in: existing.opt_in });
}

// --- First-party events (shipsite_events, D1) -----------------------------------
// Browser events keep an evt_ id; server-only events keep an evs_ id and are
// never accepted from a browser. The stored build marker comes from the
// deployment environment only — never from the request, a branch, a clock or
// anything the page sent.
const EVENT_NAME_RE = /^[a-z][a-z0-9_]{1,39}$/;
const PUBLIC_EVENT_NAMES = new Set([
  "page_view", "task_start", "task_complete", "task_error", "export",
  "cta_click", "paywall_shown", "tool_job", "first_paid_use", "review_submitted",
]);
const SERVER_ONLY_EVENT_NAMES = new Set([
  "checkout_started", "checkout_completed", "checkout_expired", "checkout_error",
  "payment_failed", "purchase", "refund", "paid_task",
]);
const MARKER_CLAIM_KEYS = new Set([
  "site_version_id", "site_commit_sha", "site_version", "event_version", "eventversion",
  "version_id", "build_version", "build_sha", "commit", "commit_sha", "site_build_id",
]);
const EVENT_VERSION_RE = /^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$/;
const COMMIT_SHA_RE = /^[0-9a-f]{40}$/;
const SID_RE = /^[0-9a-f]{16}$/;
const PROP_KEY_RE = /^[a-z][a-z0-9_]{0,31}$/;

function hex16() {
  const bytes = new Uint8Array(8);
  crypto.getRandomValues(bytes);
  let out = "";
  for (const b of bytes) out += b.toString(16).padStart(2, "0");
  return out;
}
async function digestRef(value) {
  if (!value) return null;
  try { return b64url(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(String(value)))); }
  catch { return null; }
}
function amountOf(...values) {
  for (const v of values) {
    const n = typeof v === "number" ? v : Number.parseFloat(String(v ?? ""));
    if (Number.isFinite(n) && n >= 0) return Math.round(n * 100) / 100;
  }
  return null;
}

// The events database is the D1 binding this Worker already has. DB is
// preferred; otherwise an events-named binding; otherwise the single
// non-billing D1 binding. BILLING_DB is never used, and an ambiguous set of
// bindings is refused instead of guessed.
function isD1(binding) {
  return Boolean(binding) && typeof binding === "object"
    && typeof binding.prepare === "function" && typeof binding.batch === "function";
}
function eventsDb(env) {
  if (!env || typeof env !== "object") return null;
  if (isD1(env.DB)) return env.DB;
  const named = ["SHIPSITE_EVENTS_DB", "SITE_EVENTS_DB", "EVENTS_DB"].map((k) => env[k]).find(isD1);
  if (named) return named;
  const others = Object.keys(env).filter((k) => !/billing/i.test(k) && isD1(env[k]));
  return others.length === 1 ? env[others[0]] : null;
}

// Validated first-party marker: the deployed build's version id, otherwise
// its immutable lowercase 40-hex commit. Omitted when neither exists.
function buildMarker(env) {
  const version = typeof env?.SHIPSITE_EVENT_VERSION === "string" ? env.SHIPSITE_EVENT_VERSION.trim() : "";
  if (EVENT_VERSION_RE.test(version)) return { site_version_id: version };
  for (const key of ["CF_PAGES_COMMIT_SHA", "SHIPSITE_COMMIT_SHA"]) {
    const sha = typeof env?.[key] === "string" ? env[key].trim() : "";
    if (COMMIT_SHA_RE.test(sha)) return { site_commit_sha: sha };
  }
  return {};
}

// Props: a few short scalars, never marker claims, never visitor text.
function cleanProps(raw) {
  const out = {};
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) return out;
  for (const key of Object.keys(raw)) {
    if (Object.keys(out).length >= 16) break;
    if (!PROP_KEY_RE.test(key) || MARKER_CLAIM_KEYS.has(key)) continue;
    const value = raw[key];
    if (typeof value === "string") { if (value.length <= 120) out[key] = value; }
    else if (typeof value === "number") { if (Number.isFinite(value)) out[key] = value; }
    else if (typeof value === "boolean") out[key] = value;
  }
  return out;
}
function cleanEventPath(raw) {
  if (typeof raw !== "string") return "/";
  const path = raw.split("?")[0].split("#")[0];
  if (!path.startsWith("/")) return "/";
  return path.slice(0, 200);
}
function cleanSid(raw) {
  return typeof raw === "string" && SID_RE.test(raw) ? raw : "";
}
async function insertEvent(db, row) {
  await db.prepare("INSERT INTO shipsite_events (id, name, path, props, occurred_at, sid) VALUES (?1, ?2, ?3, ?4, ?5, ?6)")
    .bind(row.id, row.name, row.path, row.props, row.occurred_at, row.sid)
    .run();
}

// One server-side writer: evs_ ids, trusted marker only, best effort — it
// never throws, so it can never block a checkout or a payment.
export async function recordServerEvent(env, name, props) {
  if (!SERVER_ONLY_EVENT_NAMES.has(name)) return null;
  const db = eventsDb(env);
  if (!db) return null;
  const row = {
    id: `evs_${hex16()}`,
    name,
    path: "",
    props: JSON.stringify({ ...cleanProps(props), ...buildMarker(env) }),
    occurred_at: new Date().toISOString(),
    sid: "",
  };
  try { await insertEvent(db, row); } catch { return null; }
  return row.id;
}

export async function siteEvents(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  let body;
  try { body = await request.json(); } catch { return json({ error: "invalid_json" }, 400); }
  if (!body || typeof body !== "object" || Array.isArray(body)) return json({ error: "invalid_body" }, 400);
  const name = typeof body.name === "string" ? body.name.trim() : "";
  if (!EVENT_NAME_RE.test(name)) return json({ error: "invalid_event_name" }, 400);
  if (SERVER_ONLY_EVENT_NAMES.has(name)) return json({ error: "server_only_event" }, 400);
  if (!PUBLIC_EVENT_NAMES.has(name)) return json({ error: "unknown_event_name" }, 400);
  const qaVisit = request.headers.get("x-shipsite-qa-visit");
  if (rateLimited(`events:${qaVisit ? `qa:${qaVisit}` : clientIp(request)}`, 60, 60000)) return json({ error: "rate_limited" }, 429);
  const db = eventsDb(env);
  if (!db) return json({ error: "events_db_not_bound", hint: "Bind the events D1 database as DB." }, 503);
  const props = cleanProps(body.props);
  if (qaVisit || request.headers.get("x-shipsite-probe") === "1") props.probe = 1;
  const row = {
    id: `evt_${hex16()}`,
    name,
    path: cleanEventPath(body.path),
    props: JSON.stringify({ ...props, ...buildMarker(env) }),
    occurred_at: new Date().toISOString(),
    sid: cleanSid(body.sid),
  };
  try { await insertEvent(db, row); } catch { return json({ error: "event_store_failed" }, 503); }
  return json({ ok: true, id: row.id, name: row.name, occurred_at: row.occurred_at }, 201);
}

// --- Status + router --------------------------------------------------------------
async function payStatus(env) {
  const mode = waffoMode(env);
  const setup = await waffoReady(env);
  return json({
    keysBound: waffoConfigured(env),
    keyName: mode.privateKeyName,
    ready: Boolean(setup),
    environment: mode.environment, test_mode: mode.test,
    mode: setup ? (mode.test ? "test" : "live") : "setup",
    provider: "waffo",
    sign_in_ready: googleConnected(env),
    products: setup
      ? Object.entries(WAFFO_PRODUCTS).map(([plan, p]) => ({ plan, name: p.name, amount: p.amount, currency: "USD", billingPeriod: p.billingPeriod }))
      : [],
    limits: LIMITS,
  });
}

export async function handleApi(request, env) {
  const url = new URL(request.url);
  const path = url.pathname.replace(/\/+$/, "") || "/";
  const method = request.method;
  if (path === "/api/auth/config") {
    return json({ sign_in_ready: googleConnected(env), google: googleConnected(env) ? { clientId: env.GOOGLE_CLIENT_ID } : null, limits: LIMITS });
  }
  if (path === "/api/auth/google/start" || path === "/api/auth/google") return googleStart(request, env, url);
  if (path === "/api/auth/google/callback") return googleCallback(request, env, url);
  if (path === "/api/auth/me") {
    if (method !== "GET" && method !== "HEAD") return json({ error: "method_not_allowed" }, 405);
    return authMe(request, env);
  }
  if (path === "/api/auth/logout") return logout(request);
  if (path === "/api/usage/consume") return usageConsume(request, env);
  if (path === "/api/charts") return chartsApi(request, env, url);
  if (path === "/api/daily") return dailyApi(request, env);
  if (path === "/api/report") return reportApi(request, env, url);
  if (path === "/api/verify") return legacyVerify(env, url);
  if (path === "/api/city-quiz/score") return cityQuizScore(request, env);
  if (path === "/api/leads/save-results") return saveResultsLead(request, env);
  if (path === "/api/pay/status") return payStatus(env);
  if (path === "/api/waffo/admin-setup") return waffoAdminSetup(request, env, url);
  if (path === "/api/waffo/checkout" || path === "/api/pay/checkout" || path === "/api/checkout") return waffoCheckout(request, env);
  if (path === "/api/waffo/webhook" || path === "/api/webhook") return waffoWebhook(request, env);
  if (path === "/api/pay/reconcile" || path === "/api/waffo/reconcile") return waffoReconcile(request, env);
  if (path === "/api/_site/events") return siteEvents(request, env);
  return json({ error: "not_found" }, 404);
}
