# -*- coding: utf-8 -*-
"""Deterministic zodiac compatibility scoring model (mirrored in assets/app.js).
Element 40% + mode 20% + rulers 20% + polarity 10% + sign-angle 10%.
Same pair always gets the same score. Entertainment model, stated on-page.
"""
from content import SIGNS, BY_SLUG

ELEMENT_SCORE = {
    frozenset(["Fire"]): 92, frozenset(["Earth"]): 90,
    frozenset(["Air"]): 88, frozenset(["Water"]): 91,
    frozenset(["Fire", "Air"]): 88, frozenset(["Earth", "Water"]): 90,
    frozenset(["Fire", "Earth"]): 58, frozenset(["Fire", "Water"]): 52,
    frozenset(["Air", "Earth"]): 60, frozenset(["Air", "Water"]): 64,
}
MODE_SCORE = {
    frozenset(["Cardinal"]): 55, frozenset(["Fixed"]): 50, frozenset(["Mutable"]): 78,
    frozenset(["Cardinal", "Fixed"]): 62, frozenset(["Cardinal", "Mutable"]): 74,
    frozenset(["Fixed", "Mutable"]): 70,
}
ANGLE_SCORE = {0: 70, 1: 62, 2: 88, 3: 48, 4: 95, 5: 58, 6: 66}
RULER_ELEMENT = {"Mars": "Fire", "Venus": "Earth", "Mercury": "Air", "the Moon": "Water",
                 "the Sun": "Fire", "Pluto": "Water", "Jupiter": "Fire", "Saturn": "Earth",
                 "Uranus": "Air", "Neptune": "Water"}
RULER_PAIR_BONUS = {
    frozenset(["Venus", "Mars"]): 92, frozenset(["the Sun", "the Moon"]): 90,
    frozenset(["Mercury", "Jupiter"]): 80, frozenset(["Venus", "the Moon"]): 86,
    frozenset(["Mars", "Pluto"]): 78, frozenset(["Saturn", "Mercury"]): 72,
    frozenset(["Jupiter", "Neptune"]): 84, frozenset(["Venus", "Neptune"]): 88,
    frozenset(["the Sun", "Jupiter"]): 88, frozenset(["Saturn", "Pluto"]): 60,
    frozenset(["Mars", "Saturn"]): 55, frozenset(["Mercury", "Neptune"]): 62,
}
YANG = {"Fire", "Air"}


def _clamp(x):
    import math
    return max(35, min(98, int(math.floor(x + 0.5))))  # match JS Math.round


def score_pair(a_slug, b_slug):
    a, b = BY_SLUG[a_slug], BY_SLUG[b_slug]
    ia, ib = SIGNS.index(a), SIGNS.index(b)
    element = ELEMENT_SCORE[frozenset([a["element"], b["element"]])]
    mode = MODE_SCORE[frozenset([a["mode"], b["mode"]])]
    if a["ruler"] == b["ruler"]:
        ruler = 85
    elif frozenset([a["ruler"], b["ruler"]]) in RULER_PAIR_BONUS:
        ruler = RULER_PAIR_BONUS[frozenset([a["ruler"], b["ruler"]])]
    else:
        ruler = ELEMENT_SCORE[frozenset([RULER_ELEMENT[a["ruler"]], RULER_ELEMENT[b["ruler"]]])] - 6
    polarity = 72 if (a["element"] in YANG) == (b["element"] in YANG) else 84
    d = min(abs(ia - ib), 12 - abs(ia - ib))
    angle = ANGLE_SCORE[d]
    total = _clamp(element * .40 + mode * .20 + ruler * .20 + polarity * .10 + angle * .10)
    love = _clamp(element * .45 + polarity * .20 + angle * .20 + ruler * .15)
    comm = _clamp(mode * .35 + ruler * .35 + element * .30)
    trust = _clamp(mode * .30 + element * .30 + ruler * .25 + polarity * .15)
    longterm = _clamp(element * .35 + mode * .25 + ruler * .20 + angle * .20)
    return dict(total=total, love=love, communication=comm, trust=trust,
                long_term=longterm, element=element, mode=mode, ruler=ruler,
                polarity=polarity, angle=angle, distance=d)


def pair_slug(a, b):
    ia = [s["slug"] for s in SIGNS].index(a)
    ib = [s["slug"] for s in SIGNS].index(b)
    return f"{a}-{b}" if ia <= ib else f"{b}-{a}"


def verdict(total):
    if total >= 85:
        return "A rare, naturally harmonious match"
    if total >= 75:
        return "A strong match with real staying power"
    if total >= 65:
        return "A workable match that rewards effort"
    if total >= 55:
        return "A challenging match with genuine growth in it"
    return "A difficult match — chemistry must do heavy lifting"
