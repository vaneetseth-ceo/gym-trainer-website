#!/usr/bin/env python3
"""Assemble ELITE PERFORMANCE static site from Stitch prototypes with shared header/footer."""
import re, os, sys, shutil

SRC = "/Users/rivescaile/Downloads/stitch_gym_instructor_website"
OUT = "/Users/rivescaile/RiveScaile AI Hub/Projects/Gym Trainer Website"

PAGES = {
    "index.html":      ("home",       "elite_performance_prototype/code.html", "Elite Performance | Architect of Transformations", "Celebrity fitness trainer & transformation expert. Proof-first results, disciplined precision, and uncompromising standards for high-net-worth individuals."),
    "about.html":      ("about",      "about_the_trainer_elite_performance/code.html", "About the Trainer | Elite Performance", "The mission, mantra, and credentials behind the most certified authority in physical transformation. KISSS methodology."),
    "services.html":   ("services",   "services_programs_elite_performance/code.html", "Services & Programs | Elite Performance", "Precision training for every goal: 1-on-1 studio, online coaching, corporate resilience, and high-performance group sessions."),
    "results.html":    ("results",    "transformations_clients_elite_performance/code.html", "Results & Transformations | Elite Performance", "The proof is in the progress. Case studies, physical transformations, and the elite roster who trusted the process."),
    "techniques.html": ("techniques", "mastered_techniques_elite_performance/code.html", "Mastered Techniques | Elite Performance", "Mastery of kinetic disciplines: Animal Flow, Kalaripayattu, Pilates, Calisthenics, Weight Training, and Mobility."),
    "contact.html":    ("contact",    "contact_consultation_elite_performance/code.html", "Contact & Consultation | Elite Performance", "Begin your transformation. Request a consultation at our Bandra West, Mumbai studio. Serious inquiries only."),
}

NAV = [
    ("home", "Home", "index.html"),
    ("about", "About", "about.html"),
    ("services", "Services", "services.html"),
    ("results", "Results", "results.html"),
    ("techniques", "Techniques", "techniques.html"),
    ("contact", "Contact", "contact.html"),
]

TAILWIND_CFG = r'''tailwind.config = {
  darkMode: "class",
  theme: { extend: {
    colors: {
      "on-primary-fixed":"#241a00","tertiary-fixed":"#dbe1ff","primary-container":"#d4af37",
      "primary":"#f2ca50","error-container":"#93000a","surface-tint":"#e9c349","surface":"#121414",
      "tertiary":"#bfcdff","on-error-container":"#ffdad6","secondary-fixed":"#e5e2e1",
      "surface-bright":"#37393a","secondary":"#c8c6c5","on-secondary":"#313030",
      "outline-variant":"#4d4635","primary-fixed":"#ffe088","tertiary-fixed-dim":"#b4c5ff",
      "primary-fixed-dim":"#e9c349","surface-container-low":"#1a1c1c","on-secondary-container":"#bab8b7",
      "status-error":"#FF4B2B","surface-dim":"#121414","on-secondary-fixed-variant":"#474646",
      "on-surface":"#e2e2e2","charcoal-surface":"#1A1A1A","on-tertiary-container":"#254188",
      "surface-container":"#1e2020","charcoal-muted":"#2A2A2A","electric-blue":"#2E5BFF",
      "inverse-on-surface":"#2f3131","secondary-fixed-dim":"#c8c6c5","on-tertiary":"#082b72",
      "on-tertiary-fixed":"#00174b","on-primary-container":"#554300","on-surface-variant":"#d0c5af",
      "surface-container-high":"#282a2b","tertiary-container":"#97b0ff","outline":"#99907c",
      "on-primary":"#3c2f00","on-secondary-fixed":"#1c1b1b","on-background":"#e2e2e2",
      "surface-container-highest":"#333535","on-tertiary-fixed-variant":"#274188",
      "background":"#121414","inverse-primary":"#735c00","surface-container-lowest":"#0c0f0f",
      "secondary-container":"#4a4949","surface-variant":"#333535","inverse-surface":"#e2e2e2",
      "on-primary-fixed-variant":"#574500","on-error":"#690005","error":"#ffb4ab"
    },
    borderRadius: {"DEFAULT":"0.25rem","lg":"0.5rem","xl":"0.75rem","full":"9999px"},
    spacing: {"section-padding-desktop":"120px","container-max":"1280px","gutter":"24px","unit":"8px","section-padding-mobile":"64px"},
    fontFamily: {
      "body-md":["Hanken Grotesk"],"body-lg":["Hanken Grotesk"],"label-caps":["JetBrains Mono"],
      "mantra-italic":["Hanken Grotesk"],"headline-lg-mobile":["Oswald"],"headline-lg":["Oswald"],
      "headline-xl":["Oswald"],"headline-md":["Oswald"]
    },
    fontSize: {
      "body-md":["16px",{"lineHeight":"24px","fontWeight":"400"}],
      "body-lg":["18px",{"lineHeight":"28px","fontWeight":"400"}],
      "label-caps":["14px",{"lineHeight":"20px","letterSpacing":"0.1em","fontWeight":"500"}],
      "mantra-italic":["24px",{"lineHeight":"36px","fontWeight":"300"}],
      "headline-lg-mobile":["32px",{"lineHeight":"40px","fontWeight":"700"}],
      "headline-lg":["48px",{"lineHeight":"56px","fontWeight":"700"}],
      "headline-xl":["72px",{"lineHeight":"80px","letterSpacing":"-0.02em","fontWeight":"700"}],
      "headline-md":["32px",{"lineHeight":"40px","fontWeight":"600"}]
    }
  }}
};'''

def head(page_key, title, desc):
    return f'''<!DOCTYPE html>
<html class="dark" lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#121414">
<title>{title}</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300&family=JetBrains+Mono:wght@400;500;700&family=Oswald:wght@400;500;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
<script id="tailwind-config">{TAILWIND_CFG}</script>
</head>
'''

def nav_links(active, cls):
    out = []
    for key, label, href in NAV:
        out.append(f'<a data-nav="{key}" class="{cls}" href="{href}">{label}</a>')
    return "\n      ".join(out)

def header(active):
    desk = nav_links(active, "text-on-surface-variant font-label-caps text-label-caps hover:text-primary transition-colors duration-300")
    mob = nav_links(active, "font-label-caps text-label-caps text-on-surface-variant hover:text-primary transition-colors")
    return f'''<!-- Shared Header -->
<header class="fixed top-0 w-full z-50 bg-background/95 border-b border-outline-variant/10 backdrop-blur-md">
  <div class="flex justify-between items-center px-gutter py-4 max-w-container-max mx-auto">
    <a class="font-headline-md text-headline-md font-bold text-primary tracking-tighter uppercase" href="index.html">ELITE PERFORMANCE</a>
    <nav class="hidden md:flex gap-8 items-center">
      {desk}
    </nav>
    <a href="contact.html" class="hidden md:inline-flex bg-primary text-on-primary font-headline-md text-base px-6 py-2 uppercase font-bold tracking-wide hover:bg-white transition-colors duration-300">Start Transformation</a>
    <button data-menu-toggle aria-label="Open menu" aria-expanded="false" class="md:hidden text-primary p-2">
      <span class="material-symbols-outlined text-3xl">menu</span>
    </button>
  </div>
</header>
<!-- Mobile drawer -->
<div data-overlay class="ep-overlay fixed inset-0 bg-black/60 z-[60] md:hidden"></div>
<aside data-drawer class="ep-drawer fixed top-0 right-0 h-full w-72 bg-charcoal-surface border-l border-outline-variant/20 z-[70] md:hidden flex flex-col p-6">
  <div class="flex justify-between items-center mb-8">
    <span class="font-headline-md text-primary font-bold uppercase tracking-tighter">Menu</span>
    <button data-drawer-close aria-label="Close menu" class="text-on-surface-variant hover:text-primary"><span class="material-symbols-outlined text-3xl">close</span></button>
  </div>
  <nav class="flex flex-col gap-5">
    {mob}
  </nav>
  <a href="contact.html" class="mt-auto bg-primary text-on-primary font-headline-md text-center py-3 uppercase font-bold mt-8">Book Session</a>
</aside>
'''

def footer():
    return '''<!-- Shared Footer -->
<footer class="w-full bg-charcoal-surface border-t border-outline-variant/20">
  <div class="grid grid-cols-1 md:grid-cols-4 gap-8 px-gutter py-section-padding-desktop max-w-container-max mx-auto">
    <div class="md:col-span-2">
      <a href="index.html" class="font-headline-md text-headline-md text-primary block mb-4 uppercase tracking-tighter">ELITE PERFORMANCE</a>
      <p class="font-body-md text-body-md text-on-surface-variant max-w-sm mb-6">Engineering physical dominance through science, discipline, and uncompromising execution. KISSS Methodology.</p>
      <p class="font-label-caps text-[12px] text-on-surface-variant uppercase tracking-widest">&copy; <span data-year>2024</span> ELITE PERFORMANCE. ALL RIGHTS RESERVED. BANDRA WEST, MUMBAI.</p>
    </div>
    <div>
      <h5 class="font-label-caps text-label-caps text-on-background mb-6 uppercase tracking-widest border-b border-outline-variant/20 pb-2">Navigate</h5>
      <ul class="space-y-3 font-body-md text-body-md">
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="index.html">Home</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="about.html">About</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="services.html">Services</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="results.html">Results</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="techniques.html">Techniques</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="contact.html">Contact</a></li>
      </ul>
    </div>
    <div>
      <h5 class="font-label-caps text-label-caps text-on-background mb-6 uppercase tracking-widest border-b border-outline-variant/20 pb-2">Connect</h5>
      <ul class="space-y-3 font-body-md text-body-md">
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="contact.html">Studio Access</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="contact.html">Press Kit</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="contact.html">Privacy Policy</a></li>
        <li><a class="text-on-surface-variant hover:text-white transition-opacity" href="contact.html">Terms of Service</a></li>
      </ul>
    </div>
  </div>
</footer>
<!-- Sticky mobile booking bar -->
<div class="md:hidden fixed bottom-0 w-full bg-black border-t border-charcoal-muted p-3 z-40 flex items-center gap-3">
  <span class="font-headline-md text-[14px] text-white uppercase flex-1 leading-tight">Ready to Commit?</span>
  <a href="contact.html" class="bg-primary text-on-primary font-headline-md text-[14px] px-5 py-3 uppercase font-bold">Book Session</a>
</div>
'''

def extract_main(html):
    """Return inner content between the top nav and the footer."""
    # find footer start
    fidx = html.find("<footer")
    if fidx == -1:
        fidx = len(html)
    body = html[:fidx]
    # find first <main or hero start after nav
    # locate end of top nav: first </nav> or </header> that precedes content
    # We'll find the first <main occurrence; if none, find hero header/section
    m = re.search(r'<main\b[^>]*>', body)
    if m:
        start = m.start()
        end = body.rfind("</main>")
        if end == -1: end = len(body)
        inner = body[start:end+len("</main>")]
        return inner
    # index page: no <main>. Find hero: first <header class="relative or <section after nav
    # remove the top nav block first
    nav_end = body.find("</nav>")
    if nav_end != -1:
        after = body[nav_end+len("</nav>"):]
    else:
        after = body
    # strip leading comments/whitespace
    after = after.lstrip()
    return after

def strip_data_alt_attrs(html):
    # convert data-alt="..." to alt="..." for accessibility on <img>, keep on divs
    def repl_img(m):
        tag = m.group(0)
        if ' alt=' in tag: return tag
        am = re.search(r'data-alt="([^"]*)"', tag)
        if am:
            tag = tag.replace('data-alt="'+am.group(1)+'"', 'data-alt="'+am.group(1)+'" alt="'+am.group(1)+'"')
        return tag
    return re.sub(r'<img\b[^>]*>', repl_img, html)

def fix_internal_links(html):
    # point generic "#" CTAs toward contact.html where appropriate
    return html

def build():
    os.makedirs(OUT, exist_ok=True)
    for fname, (page, src, title, desc) in PAGES.items():
        with open(os.path.join(SRC, src), encoding="utf-8") as f:
            src_html = f.read()
        main = extract_main(src_html)
        main = strip_data_alt_attrs(main)
        # point remaining placeholder links to sensible pages
        main = main.replace('href="#">VIEW ALL DISCIPLINES', 'href="techniques.html">VIEW ALL DISCIPLINES')
        main = main.replace('href="#">View All Archives', 'href="results.html">View All Archives')
        main = main.replace('href="#">View All 20+ Certifications', 'href="about.html">View All 20+ Certifications')
        main = main.replace('href="#"', 'href="contact.html"')
        # contact form: enable shared styling + JS handler
        if page == "contact":
            main = main.replace(
                '<form class="bg-charcoal-surface border border-charcoal-muted p-8 md:p-12 relative overflow-hidden">',
                '<form class="ep-form bg-charcoal-surface border border-charcoal-muted p-8 md:p-12 relative overflow-hidden" data-lead-form>')
            main = main.replace('</form>', '<div class="ep-form-note" data-form-note></div></form>', 1)
        # ensure top padding so fixed header doesn't overlap (pages with <main> already have pt)
        # For index (no <main>), wrap
        if "<main" not in main:
            main = '<main>\n' + main + "\n</main>"
        body_class = "bg-background text-on-background font-body-md antialiased overflow-x-hidden selection:bg-primary selection:text-on-primary"
        doc = head(page, title, desc)
        doc += f'<body data-page="{page}" class="{body_class} pb-16 md:pb-0">\n'
        doc += header(page)
        doc += main + "\n"
        doc += footer()
        doc += '<script src="js/main.js" defer></script>\n'
        doc += "</body>\n</html>\n"
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(doc)
        print("wrote", fname, len(doc), "bytes")

if __name__ == "__main__":
    build()
    print("DONE")
