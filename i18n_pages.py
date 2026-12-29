#!/usr/bin/env python3
"""Multilingual core pages (2026-12-29): es/pt/de/fr/it/nl/pl.
Each language: home (compat calculator), pricing, compat, city, guide.
English site untouched except hreflang/switcher. Prices $6.99/$9.99/$39."""
import json

try:
    from i18n_content_a import CONTENT as _A
except ImportError:
    _A = {}
try:
    from i18n_content_b import CONTENT as _B
except ImportError:
    _B = {}
CONTENT = {}
CONTENT.update(_A)
CONTENT.update(_B)
LANGS = ["es", "pt", "de", "fr", "it", "nl", "pl"]
GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓"


def _nav(lang, c):
    return {
        "compat": (c["nav_compat"], f"/{lang}/compat/"),
        "chart": (c["nav_chart"], "/birth-chart-calculator/"),
        "city": (c["nav_city"], f"/{lang}/city/"),
        "pricing": (c["nav_pricing"], f"/{lang}/pricing/"),
    }


def _i18n_js(c):
    payload = {k: c[k] for k in ("signs", "elements", "verdicts", "bars",
                                 "match_word", "guide_link_text", "deep_btn",
                                 "free_note", "login") if k in c}
    return ("<script>window.RZT_I18N=" +
            json.dumps(payload, ensure_ascii=False) + ";</script>")


def _pricing_cards(c):
    def items(xs):
        return "".join(f"<li>{x}</li>" for x in xs)
    return f"""<div class="cards cards4">
<div class="price-card"><h3>{c['plan_free']}</h3><div class="price">$0</div>
<ul>{items(c['free_items'])}</ul>
<button class="btn ghost" data-plan="free">{c['start_free']}</button></div>
<div class="price-card"><h3>{c['plan_report']}</h3><div class="price">$6.99<small> {c['one_time']}</small></div>
<ul>{items(c['report_items'])}</ul>
<button class="btn" data-plan="report">{c['get_report']} — $6.99</button></div>
<div class="price-card"><h3>{c['plan_monthly']}</h3><div class="price">$9.99<small>{c['per_month']}</small></div>
<ul>{items(c['monthly_items'])}</ul>
<button class="btn" data-plan="monthly">{c['go_monthly']} — $9.99</button></div>
<div class="price-card best"><span class="badge">{c['best_value']}</span><h3>{c['plan_yearly']}</h3><div class="price">$39<small>{c['per_year']}</small></div>
<ul>{items(c['yearly_items'])}</ul>
<button class="btn" data-plan="yearly">{c['go_yearly']} — $39</button></div>
</div>
<div data-checkout-msg></div>
<p class="small">{c['cancel_note']} {c['refund_note']}</p>"""


CROSS_HD = {
 "es": '<h2>Tu arcano de 2027: el año que viene, según tu fecha de nacimiento</h2><p>Tu signo dice quién eres; tu arcano del año dice qué te pide 2027. En nuestro sitio hermano, la <a href="https://humandesignchart.online/es/calculadora-de-arcanos/">calculadora de arcanos</a> es gratis y sin registro: tu arcano personal, de talento, central y tu tema de 2027 mes a mes. Y la <a href="https://humandesignchart.online/es/matriz-del-destino/">Matriz del Destino completa</a> suma corazón, línea del dinero y cola kármica. Como aquí, los cálculos son gratis; solo los informes profundos cuestan.</p>',
 "pt": '<h2>Seu arcano de 2027: o ano que vem, pela sua data de nascimento</h2><p>Seu signo diz quem você é; seu arcano do ano diz o que 2027 pede de você. No nosso site irmão, a <a href="https://humandesignchart.online/pt/calculadora-de-arcanos/">calculadora de arcanos</a> é grátis e sem cadastro: seu arcano pessoal, de talento, central e seu tema de 2027 mês a mês. E a <a href="https://humandesignchart.online/pt/matriz-do-destino/">Matriz do Destino completa</a> soma coração, linha do dinheiro e cauda cármica. Como aqui, os cálculos são grátis; só os relatórios profundos custam.</p>',
}
def build_i18n(page, compat_widget, faq_html, faq_schema, esc):
    for lang in LANGS:
        c = CONTENT.get(lang)
        if not c:
            print(f"i18n missing {lang}, skipped")
            continue
        nav, js = _nav(lang, c), _i18n_js(c)
        labels = {"your_sign": c["your_sign"], "their_sign": c["their_sign"],
                  "calc_btn": c["calc_btn"]}
        faqs = [tuple(x) for x in c["faq"]]
        sign_cards = "".join(
            f'<div class="card" style="margin:0;text-align:center">'
            f'<div style="font-size:40px;color:var(--wine2)">{GLYPHS[i]}</div>'
            f'<div class="serif" style="font-size:24px">{esc(name)}</div></div>'
            for i, name in enumerate(c["signs"]))

        # home
        body = f"""<section class="hero"><div><h1>{esc(c['h1'])}</h1>
<p class="sub">{esc(c['sub'])}</p>
<ul class="hero-points"><li>{esc(c['free_note'])}</li></ul></div>
<div>{compat_widget(labels=labels)}</div></section>
<div class="grid3">{sign_cards}</div>
{CROSS_HD.get(lang, "")}
<h2>{esc(c['pricing_h1'])}</h2>
{_pricing_cards(c)}
{faq_html(faqs, c.get('faq_heading', 'FAQ'))}"""
        page(f"/{lang}/", c["home_title"], c["home_desc"], body, 0.9,
             schema=faq_schema(faqs), lang=lang, alt_key="home", nav=nav,
             i18n_js=js)

        # pricing
        body = f"""<h1>{esc(c['pricing_h1'])}</h1>
<p class="sub">{esc(c['pricing_sub'])}</p>
{_pricing_cards(c)}
{faq_html(faqs, c.get('faq_heading', 'FAQ'))}"""
        page(f"/{lang}/pricing/", c["pricing_title"], c["pricing_desc"],
             body, 0.85, schema=faq_schema(faqs), lang=lang,
             alt_key="pricing", nav=nav, i18n_js=js)

        # compat
        body = f"""<section class="hero"><div><h1>{esc(c['compat_h1'])}</h1>
<p class="sub">{esc(c['compat_sub'])}</p></div>
<div>{compat_widget(labels=labels)}</div></section>
<div class="grid3">{sign_cards}</div>
{faq_html(faqs, c.get('faq_heading', 'FAQ'))}"""
        page(f"/{lang}/compat/", c["compat_title"], c["compat_desc"], body,
             0.85, schema=faq_schema(faqs), lang=lang, alt_key="compat",
             nav=nav, i18n_js=js)

        # city
        body = f"""<h1>{esc(c['city_h1'])}</h1>
<p class="sub">{esc(c['city_sub'])}</p>
<p><a class="btn" href="/zodiac-city-match/">{esc(c['city_cta'])}</a></p>
<div class="grid3">{sign_cards}</div>
{faq_html(faqs, c.get('faq_heading', 'FAQ'))}"""
        page(f"/{lang}/city/", c["city_title"], c["city_desc"], body, 0.8,
             schema=faq_schema(faqs), lang=lang, alt_key="city", nav=nav,
             i18n_js=js)

        # guide
        paras = "".join(f"<p>{p}</p>" for p in c["guide_paras"])
        body = f"""<h1>{esc(c['guide_h1'])}</h1>
{paras}
<p><a class="btn" href="/{lang}/compat/">{esc(c['calc_btn'])}</a>
<a class="btn ghost" href="/{lang}/city/">{esc(c['city_cta'])}</a></p>
{faq_html(faqs, c.get('faq_heading', 'FAQ'))}"""
        page(f"/{lang}/guide/", c["guide_title"], c["guide_desc"], body,
             0.8, schema=faq_schema(faqs), lang=lang, alt_key="guide",
             nav=nav, i18n_js=js)
