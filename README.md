# RealZodiacTest — realzodiactest.com

Zodiac compatibility engine (78 pair guides), real birth-chart calculator
(Big Three, rising/moon signs, whole-sign houses), Cosmic City Match quiz,
and daily horoscope. Live: https://realzodiactest.com

- Free: unlimited compatibility scores, Big Three + full placements,
  city quiz #1 match, Sun-sign daily horoscope.
- Full Report $6.99 one-time: compatibility + chart + city Top 5 deep readings.
- Pro Monthly $4.99/month · Pro Yearly $39/year (best value).
- Entertainment only. Birth charts computed in-browser (Astronomy Engine, MIT).

## Build & deploy

```bash
python3 build.py            # regenerates 119 sitemap pages from content.py/score.py
wrangler pages deploy . --project-name zodiac-test   # run inside this directory
```

Never hand-edit generated HTML; edit `build.py` / `content.py` / `assets/`
and re-run. Backend: `functions/_lib/api.js` (Google OAuth, Waffo test/prod,
usage quotas, reports) — see `AUTH-PAYMENTS.md`.

Contact: hello@realzodiactest.com
