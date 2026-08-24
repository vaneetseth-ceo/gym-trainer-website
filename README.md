# ELITE PERFORMANCE — Gym Instructor Website

A premium, dark-themed static website for a celebrity personal trainer / gym instructor.
Design language: "Elite Performance" — charcoal backgrounds, gold (#f2ca50) accents,
Oswald display headlines + Hanken Grotesk body, JetBrains Mono caps labels.

## Pages

| File             | Page                    |
| ---------------- | ----------------------- |
| `index.html`     | Home                    |
| `about.html`     | About the Trainer       |
| `services.html`  | Services & Programs     |
| `results.html`   | Results & Transformations |
| `techniques.html`| Mastered Techniques     |
| `contact.html`   | Contact & Consultation  |

Shared assets: `css/styles.css`, `js/main.js` (mobile drawer, active-nav, scroll reveal,
demo contact-form handler, footer year).

## Tech

- Dependency-free static HTML/CSS/JS
- Tailwind via CDN (`cdn.tailwindcss.com`) with a custom design-token config
- Google Fonts + Material Symbols via CDN
- No build step — deployable as-is on GitHub Pages

## Regenerating pages from Stitch prototypes

`build.py` re-assembles the pages from the original Stitch exports in
`~/Downloads/stitch_gym_instructor_website/` with a shared header/footer:

```bash
python3 build.py
```

## Content placeholders to replace before going live

- Trainer name (site currently uses generic "ELITE PERFORMANCE" branding)
- Hero/section photography (currently Stitch-hosted placeholder images)
- Client names, testimonials, and transformation stats
- Studio address, phone, email, WhatsApp link
- Contact form is a front-end demo only — wire it to a real endpoint
  (e.g. Formspree, a serverless function, or a WhatsApp deep link)

## Deployment

Hosted on GitHub Pages from the `main` branch root.
