#!/usr/bin/env python3
"""Builds the static Null Overflow site (studio redesign).
Run:  python3 _build/build.py   (from the site root). Output is written next to _build/.
Shared header/footer and all page content live here so every page stays consistent."""
import json, os, html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from posts import POSTS
from scenes import S as SCENE
from seo_overrides import LAB as LAB_SEO, POST as POST_SEO
from svcdetail import D as SVCD, WEB, NEW_SVCS, ASK, STAGED, WEEKS
import datetime, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.load(open(ROOT / "_build" / "content.json"))
EMAIL = "contact@null-overflow.com"
CSSV = 5
SAMEAS = ["https://www.linkedin.com/in/rudhvish-patel","https://x.com/RudhvishP","https://github.com/RudhvishPatel"]
ADDRESSES = [
 dict(label="Chicago, USA", street="220 N Green St", city="Chicago", region="IL", zip="60607", country="US"),
 dict(label="Ahmedabad, India", street="501, Solitaire Building, opp. Meghdoot Petrol Pump, Shahibag", city="Ahmedabad", region="Gujarat", zip="380004", country="IN"),
]
SITE = "https://null-overflow.com"
YEAR = 2026
e = html.escape

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
DOWN = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v11M3.5 8.5 8 13l4.5-4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
WORD = 'Null<span class="o">Ø</span>verflow<span class="dot">.</span>'

NAV = [("Work", "/work/"), ("Services", "/services/"), ("Lab", "/lab/"), ("About", "/about/"), ("FAQ", "/faq/")]

# ---------------------------------------------------------------- icons
ICO = {
 "chat": '<svg viewBox="0 0 72 72"><rect x="6" y="10" width="44" height="30" rx="2"/><path d="M16 40v10l10-10"/><circle class="lf" cx="56" cy="44" r="10"/><path d="M14 20h28M14 28h18"/><path d="M52 44h8M56 40v8"/></svg>',
 "flow": '<svg viewBox="0 0 72 72"><rect x="4" y="8" width="20" height="16"/><rect class="lf" x="4" y="48" width="20" height="16"/><rect x="48" y="28" width="20" height="16"/><path d="M24 16h10v40H24M34 36h14"/><path d="M44 32l4 4-4 4"/></svg>',
 "eye": '<svg viewBox="0 0 72 72"><path d="M4 36s12-20 32-20 32 20 32 20-12 20-32 20S4 36 4 36z"/><circle class="lf" cx="36" cy="36" r="10"/><path d="M8 8h10M8 8v10M64 8H54M64 8v10M8 64h10M8 64V54M64 64H54M64 64V54"/></svg>',
 "chart": '<svg viewBox="0 0 72 72"><path d="M6 64h60M6 64V8"/><rect x="14" y="40" width="10" height="24"/><rect class="lf" x="30" y="26" width="10" height="38"/><rect x="46" y="14" width="10" height="50"/><path d="M12 34 28 20l14 8 18-18"/></svg>',
 "shield": '<svg viewBox="0 0 72 72"><path d="M36 6 60 14v18c0 16-10 28-24 34C22 60 12 48 12 32V14z"/><path class="lf" d="M36 16 50 21v12c0 10-6 18-14 22V16z"/><path d="M28 36l6 6 12-12"/></svg>',
 # audiences
 "home": '<svg viewBox="0 0 72 72"><path d="M8 34 36 10l28 24"/><path d="M14 30v32h44V30"/><rect class="lf" x="30" y="42" width="12" height="20"/><path d="M48 14v10"/></svg>',
 "food": '<svg viewBox="0 0 72 72"><path d="M10 40h52a26 14 0 0 1-52 0z"/><path class="lf" d="M14 40c4-10 12-14 22-14s18 4 22 14z"/><path d="M24 22c0-6 6-6 6-12M36 22c0-6 6-6 6-12"/></svg>',
 "coin": '<svg viewBox="0 0 72 72"><ellipse cx="36" cy="18" rx="22" ry="8"/><path d="M14 18v12c0 4 10 8 22 8s22-4 22-8V18"/><path d="M14 30v12c0 4 10 8 22 8s22-4 22-8V30"/><path class="lf" d="M14 42v12c0 4 10 8 22 8s22-4 22-8V42c0 4-10 8-22 8s-22-4-22-8z"/></svg>',
 "bag": '<svg viewBox="0 0 72 72"><path d="M12 24h48l-4 40H16z"/><path d="M26 24v-6a10 10 0 0 1 20 0v6"/><circle class="lf" cx="36" cy="44" r="8"/></svg>',
 "bldg": '<svg viewBox="0 0 72 72"><path d="M10 64h52M16 64V20h24v44M40 30h16v34"/><rect class="lf" x="22" y="26" width="5" height="5"/><rect x="29" y="26" width="5" height="5"/><rect x="22" y="36" width="5" height="5"/><rect class="lf" x="29" y="36" width="5" height="5"/><rect x="22" y="46" width="5" height="5"/><rect x="29" y="46" width="5" height="5"/><path d="M28 64v-6"/></svg>',
 "ent": '<svg viewBox="0 0 72 72"><rect x="8" y="10" width="56" height="40"/><path d="M8 18h56"/><rect class="lf" x="16" y="26" width="16" height="16"/><path d="M38 28h18M38 34h18M38 40h10M24 50v12M48 50v12M16 62h40"/></svg>',
}

AICO = {
 "shop": '<svg viewBox="0 0 96 96"><path d="M10 84h76"/><path d="M16 84V40M80 84V40"/><path class="lf" d="M12 22h72l6 18H6z"/><path d="M20 22l-4 18M36 22l-2 18M52 22v18M68 22l2 18M76 22l4 18" /><path d="M6 40c0 6 5 10 10.5 10S27 46 27 40c0 6 5 10 10.5 10S48 46 48 40c0 6 5 10 10.5 10S69 46 69 40c0 6 5 10 10.5 10S90 46 90 40"/><rect x="24" y="58" width="18" height="26"/><rect x="52" y="58" width="22" height="16" rx="1"/><path d="M56 66h14" /><circle cx="38" cy="72" r="1.6" class="lf"/><path d="M12 14h72v8H12z"/></svg>',
 "food": '<svg viewBox="0 0 96 96"><path d="M8 66h80"/><path class="lf" d="M16 66a32 32 0 0 1 64 0z"/><path d="M48 34v-6M42 28h12"/><path d="M14 76h68"/><path d="M84 18v28M80 18v12a4 4 0 0 0 8 0V18"/><path d="M12 18c-3 6-3 14 2 18v10M12 18v28"/></svg>',
 "firm": '<svg viewBox="0 0 96 96"><rect x="10" y="30" width="76" height="50" rx="3"/><path d="M36 30v-8a4 4 0 0 1 4-4h16a4 4 0 0 1 4 4v8"/><path d="M10 50h76"/><rect class="lf" x="40" y="44" width="16" height="12" rx="1"/><path d="M60 64l8 8 16-16" style="stroke-width:2.4"/></svg>',
 "build": '<svg viewBox="0 0 96 96"><path class="lf" d="M18 62a30 30 0 0 1 60 0z"/><path d="M10 62h76v8H10z"/><path d="M40 34v-8h16v8"/><path d="M48 26v36M30 40v22M66 40v22" /><path d="M14 84h68M22 84v-6M36 84v-6M50 84v-6M64 84v-6M74 84v-6"/></svg>',
 "estate": '<svg viewBox="0 0 96 96"><path d="M8 46 40 18l32 28"/><path d="M14 40v42h52V40"/><rect x="32" y="56" width="16" height="26"/><rect class="lf" x="20" y="48" width="8" height="8"/><path d="M80 82V30"/><rect class="lf" x="68" y="34" width="24" height="16"/><path d="M72 42h16"/><path d="M4 82h88"/></svg>',
 "pin": '<svg viewBox="0 0 96 96"><path class="lf" d="M60 10a18 18 0 0 0-18 18c0 14 18 32 18 32s18-18 18-32a18 18 0 0 0-18-18z"/><circle cx="60" cy="28" r="6" style="fill:#F2F0E7"/><path d="M14 72c10-8 20 10 32 2s18-10 26-4" stroke-dasharray="4 5"/><circle cx="14" cy="72" r="5"/><path d="M8 88h80"/></svg>',
 "trade": '<svg viewBox="0 0 96 96"><path d="M62 14a16 16 0 0 0-15 21L16 66a7 7 0 1 0 10 10l31-31a16 16 0 0 0 21-15l-9 9-9-3-3-9z"/><circle class="lf" cx="21" cy="71" r="4"/><path d="M58 62l20 20M66 58l-8-8 6-6 8 8M72 70l8 8"/><rect class="lf" x="62" y="62" width="6" height="18" transform="rotate(-45 65 71)"/></svg>',
 "cart": '<svg viewBox="0 0 96 96"><path d="M6 14h12l10 46h50l8-32H24"/><circle cx="34" cy="76" r="6"/><circle cx="72" cy="76" r="6"/><rect class="lf" x="38" y="30" width="22" height="20"/><path d="M38 38h22M49 30v8"/></svg>',
 "ent": '<svg viewBox="0 0 96 96"><rect x="34" y="8" width="28" height="18" rx="2"/><rect class="lf" x="40" y="14" width="16" height="6"/><path d="M48 26v14M18 40h60M18 40v12M48 40v12M78 40v12"/><rect x="6" y="52" width="24" height="18" rx="2"/><rect x="36" y="52" width="24" height="18" rx="2"/><rect x="66" y="52" width="24" height="18" rx="2"/><path d="M12 80h72" stroke-dasharray="3 4"/></svg>',
}

# ---------------------------------------------------------------- data
PROJECTS = [
 dict(slug="yogi", n="01", title="Yogi Heating & Cooling", kind="Website, online booking & field-service CRM",
      blurb="A service website with online booking, a customer portal and a field-service CRM behind it, for an HVAC company in the Chicago suburbs.",
      img="hvac", url="yogi-hvac.com", tint="t-navy", stack=["Astro","Laravel","PHP","MySQL","cPanel"]),
 dict(slug="updown", n="02", title="UPdown", kind="Intercity carpooling app",
      blurb="Cost-sharing rides on the Himmatnagar–Ahmedabad corridor, built for the 1,800-member WhatsApp community that already shares the road. Driver and passenger portals on one account, live trip tracking, and price bounds tied to real travel cost.",
      img="updown", url="updown", tint="t-green", stack=["React","TypeScript","Express","WebSocket","Leaflet","Zod"]),
 dict(slug="ascend", n="03", title="Ascend Wealth & Life", kind="Advisory website & secure intake",
      blurb="A plain-language website for a wealth and insurance practice, with an illustrated climb, accessible pages and a rate-limited contact endpoint kept outside the web root.",
      img="ascend", url="ascendwealthlife.com", tint="t-sage", stack=["Static","PHP","Accessibility","Security"]),
 dict(slug="natures-soul", n="04", title="Nature's Soul", kind="Supplement brand & online store",
      blurb="A D2C store for six single-purpose supplements, with full facts panels on every product.",
      img="naturessoul2", url="purenaturessoul.com", tint="t-lime", stack=["Next.js","Prisma","SQLite","Stripe"]),
 dict(slug="lintel", n="05", title="Lintel", kind="Property management software",
      blurb="Rent, repairs and residents in one place, with an AI copilot that drafts the follow-ups.",
      img="lintel2", mobile=False, url="lintel.null-overflow.com", tint="t-navy", stack=["Next.js","Postgres","AI copilot"]),
 dict(slug="indian-food-solutions", n="06", title="Indian Food Solutions", kind="Food safety consultancy website & digital marketing",
      blurb="A redesigned website for a food safety consultancy in Ahmedabad serving kitchens, canteens and food businesses across Gujarat, with SEO and social media campaigns to bring in leads.",
      img="ifs", mobile=False, url="indianfoodsolutions.com", tint="t-lime", stack=["Website redesign","SEO","Social media","Lead capture"]),
 dict(slug="infotrex", n="07", title="Infotrex Services", kind="Inspection & audit website redesign",
      blurb="A redesign of the Infotrex Services website for an inspection and audit company, built around verifiable inspection records.",
      img="infotrex", mobile=False, url="infotrex-preview.pages.dev", tint="t-sage", stack=["Redesign","Static site","Cloudflare Pages"]),
 dict(slug="dhvani", n="08", title="Dhvani Computer Classes", kind="Coding & AI training institute website",
      blurb="A website for a coding and AI training institute in Ahmedabad.",
      img="dhvani", mobile=False, url="dhvani-computer-classes.pages.dev", tint="t-green", stack=["Website","Static site","Cloudflare Pages"]),
]
SYSTEMS = [
 dict(n="01", org="IAP · GenAI / SAP · 2025–", title="Commercial Intelligence OS", p="Eight AI modules for an SAP consulting sales team, from account dossiers and meeting automation to a daily brief. Billing NLP runs in production inside SAP Joule workflows.", tags=["Claude","Bedrock","SAP","Python","M365"], ico="ent"),
 dict(n="02", org="RUSH / DePaul · Research · 2025", title="Syndemics · IEEE eScience", p="Ensemble clustering for syndemic patterns in hospital data, published at IEEE eScience 2025.", tags=["PyTorch","scikit-learn","HPC"], ico="chart"),
 dict(n="03", org="ReDDDoT · LLM · 2024–", title="Multilingual LLM + recs", p="Multilingual generation and ranking tuned for live user journeys.", tags=["Transformers","FastAPI"], ico="chat"),
 dict(n="04", org="Techify · ML platform · 2023–", title="SageMaker lead ML", p="Lead scoring plus voice follow-up that closed the score loop.", tags=["SageMaker","Lambda"], ico="flow"),
 dict(n="05", org="CV / OCR · Systems", title="Road-sign vision pipeline", p="Detection and OCR shipped as one AWS system.", tags=["YOLO","OCR","AWS"], ico="eye"),
 dict(n="06", org="Education · Recsys", title="Education video recommender", p="Ranking that respects pedagogy, not just clicks.", tags=["Recsys","Feature store"], ico="chart"),
]
LABS = [
 ("01","Scale Arena","Bet how many times bigger, on a log scale. A powers-of-ten zoom reveals the truth.","ratio bets · powers of ten"),
 ("02","Magnitude Run","Bracket eight estimates with 90% intervals and find out if you're overconfident.","90% intervals · calibration"),
 ("03","Eval Harness","Set a ship threshold with live ROC and PR curves, then grade borderline outputs.","threshold · ROC · κ"),
 ("04","Prompt Forge","Forge a prompt under a token budget, survive three red-team injection waves, version it.","token budget · red team"),
 ("05","Secure Ops","Defend five gates from real attack traffic and write your own WAF regex.","tower defence · WAF"),
 ("06","Gradient Descent Golf","Six real loss surfaces in 3D. SGD, Momentum, Nesterov, RMSProp and Adam are your clubs.","3D · optimisers as clubs"),
 ("07","Overfit or Not","Ridge, kNN or trees: cross-validate, see the variance fan, find double descent.","bias vs variance · CV"),
 ("08","Attention Lens","Interrogate twelve attention heads to find who “it” really is.","12 heads · Winograd"),
 ("09","Neuron Foundry","Design a neural net and train it live in your browser. Hit 95% with the fewest params.","live training · backprop"),
 ("10","Embedding Galaxy","Fly through 8,000 words placed by meaning and solve analogies like king − man + woman.","word vectors · 3-D"),
 ("11","CNN Vision Lab","Draw a digit, watch every filter develop, then fool the network with a few pixels.","real CNN · adversary"),
 ("12","RL Arena","Train a knight live in pixel dungeons. Cliffs, wind, a key vault, and a decoy chest.","Q-learning · SARSA"),
]
GROUPS = [
 ("AI & language","Assistants, retrieval and agents that answer from your data.","svc-ai",["llm-rag","multilingual-chatbots","agents"]),
 ("Automation","Remove repetitive work between the tools you already use.","svc-auto",["n8n","workflow-automation","documents"]),
 ("Vision & security","Cameras and signals turned into alerts people act on.","svc-vision",["theft-detection","cv-ocr","anomaly"]),
 ("Data & ML","Models and pipelines that hold up under real traffic.","svc-data",["ml-engineering","data-platforms","recs-forecasting"]),
 ("Research, hardening & training","Evidence before you build, attacks before someone else runs them, and teams that know how it works.","svc-research",["applied-research","llm-security","ai-readiness","training-workshops"]),
 ("Web, mobile, cloud & growth","Websites, apps and the cloud they run on, plus the search and marketing that bring people in.","shop",["web-apps","mobile-apps","cloud-devops","digital-marketing-seo"]),
]
SVC = {s["id"]: s for s in DATA["services"] + [WEB] + NEW_SVCS}
NSVC = sum(len(g[3]) for g in GROUPS)
WORDS = {5:"Five",6:"Six",15:"Fifteen",16:"Sixteen",19:"Nineteen",20:"Twenty"}
AUD = [
 ("shop","Local businesses","A fast, findable website and the small automations that save the owner an hour a day.",None,None),
 ("food","Restaurants & retail","Menus, pickup ordering, catering requests and local search that brings people in.",None,None),
 ("firm","Professional firms","Plain-language sites, careful client intake and compliance-aware copy.","/work/#ascend","Ascend Wealth & Life"),
 ("build","Contractors & builders","Project sites, quote requests, and job tracking from photos and notes on site.",None,None),
 ("estate","Real estate","Property sites, tenant and repair workflows, rent tracking with an AI copilot.","/work/#lintel","Lintel"),
 ("pin","New locations","Launch-ready site, maps, hours and booking before the doors open.",None,None),
 ("trade","Home services & trades","Online booking, follow-ups and a field-service CRM your techs actually use.","/work/#yogi","Yogi Heating & Cooling"),
 ("cart","E-commerce & D2C brands","Stores with clear product facts, and automation behind every order.","/work/#natures-soul","Nature's Soul"),
 ("ent","Enterprise & SAP teams","GenAI, RAG and agents inside governed systems, with evals and audit trails.","/work/#systems","Commercial Intelligence OS"),
]
STEPS = [
 ("Talk it through","Email the problem, the data and systems involved, and your timeline. You get a direct reply from me, not a sales funnel."),
 ("Written plan","A short readiness review: what to build first, what to skip, the cost drivers, build vs buy. You approve it before any build starts."),
 ("Pilot, then build","A narrow slice first, measured on your own data. Production rollout only once the pilot hits the agreed accuracy and cost."),
 ("Launch & watch","Monitoring that pages a person, drift and cost tracking, retraining loops, and regression tests so quality doesn't slide."),
]
CLIENTS = (ROOT/"_build"/"clients_block.html").read_text(encoding="utf-8")
NOTES = [(p["date"],p["slug"],p["title"],p["dek"]) for p in POSTS[:3]]
CREDS = ["MS CS (AI) · DePaul","AWS AI Practitioner","AWS Cloud Practitioner","CompTIA Security+","IEEE eScience 2025"]

SYSICO = {"ent":SCENE["ent"],"chart":SCENE["svc-data"],"chat":SCENE["svc-ai"],"flow":SCENE["svc-auto"],"eye":SCENE["svc-vision"]}

# ---------------------------------------------------------------- chrome
ORG = {"@type":"Organization","@id":SITE+"/#org","name":"Null Overflow","url":SITE+"/","email":EMAIL,
       "logo":SITE+"/icon-512.png","founder":{"@id":SITE+"/about/#rudhvish"},"sameAs":SAMEAS,
       "address":[{"@type":"PostalAddress","streetAddress":a["street"],"addressLocality":a["city"],"addressRegion":a["region"],"postalCode":a["zip"],"addressCountry":a["country"]} for a in ADDRESSES],
       "description":"AI/ML studio: web and app development, AI integration, machine learning and data analysis."}
PERSON = {"@type":"Person","@id":SITE+"/about/#rudhvish","name":"Rudhvish Patel","url":SITE+"/about/","jobTitle":"AI/ML Engineer (Technical Lead)","worksFor":{"@id":SITE+"/#org"},"sameAs":SAMEAS}
WEBSITE = {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Null Overflow","publisher":{"@id":SITE+"/#org"}}

def crumbs_ld(crumbs):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(crumbs)]}

def org_full():
    o = dict(ORG)
    o["knowsAbout"] = ["Web development","Mobile app development","AI integration","Large language models","Retrieval-augmented generation","AI agents","Workflow automation","Machine learning","Computer vision","Data analysis","MLOps","SEO"]
    o["hasOfferCatalog"] = {"@type":"OfferCatalog","name":"Null Overflow services","itemListElement":[
        {"@type":"Offer","itemOffered":{"@type":"Service","name":SVC[sid]["title"],"url":f"{SITE}/services/{sid}/"}} for g in GROUPS for sid in g[3]]}
    return o

def ld_script(path, crumbs=None, items=()):
    g = [org_full(), WEBSITE, PERSON] + ([crumbs_ld(crumbs)] if crumbs else []) + list(items)
    return '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@graph":g}) + '</script>'

def head(title, desc, path, extra="", crumbs=None, items=(), ogtype="website"):
    url = SITE + path
    extra = ld_script(path, crumbs, items) + "\n" + extra
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#DCE87A">
<meta property="og:site_name" content="Null Overflow"><meta property="og:type" content="{ogtype}"><meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Null Overflow, AI and ML studio">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="icon" href="/favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/icon-v2-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon-v2.png"><link rel="manifest" href="/site.webmanifest?v=2">
<link rel="preload" href="/assets/fonts/hanken-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
<script>document.documentElement.className='js'</script>
{extra}
</head>
'''

def header(active=""):
    links = "".join(
        ('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if active==h else '', t)) for t, h in NAV)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
 <div class="wrap">
  <a class="logo" href="/" aria-label="Null Overflow home">{WORD}</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu +</button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn sm" href="/contact/">Let’s talk</a></nav>
 </div>
</header>
<main id="main">
'''

def cta():
    return f'''<section class="cta" aria-labelledby="cta-h">
 <div class="wrap">
  <p class="eyebrow">Contact Null Overflow</p>
  <a class="big" href="mailto:{EMAIL}" style="text-decoration:none">
   <h2 id="cta-h">Let’s<span class="serif">talk.</span></h2>
   <span class="arr">{ARROW}</span>
  </a>
  <div class="small">
   <p>An AI system, an app, a website, or a written plan for which one you need.<br>Tell me the problem, the data involved and your timeline. No forms, no auto-pricing.</p>
   <div class="r"><a class="btn ghost sm" href="mailto:{EMAIL}">Email me {ARROW}</a><p>or write to <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
  </div>
 </div>
</section>
'''

def footer():
    links = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV + [("Lab blog","/lab/blog/"),("Contact","/contact/")])
    return f'''</main>
<footer class="ftr">
 <div class="wrap">
  <div class="top">
   <a class="logo" href="/">{WORD}</a>
   <div>AI/ML studio: production AI, apps and websites.<br>Led by Rudhvish Patel.</div>
   <div><a href="mailto:{EMAIL}">{EMAIL}</a><br>Inquiry only · scope set per project</div>
   <address style="font-style:normal">{"<br>".join(f'<strong>{e(a["label"])}</strong><br>{e(a["street"])}, {e(a["city"])}, {e(a["region"])} {e(a["zip"])}' for a in ADDRESSES)}</address>
  </div>
  <nav aria-label="Footer">{links}</nav>
  <p class="copy">© {YEAR} Null Overflow</p>
  <div class="mark" aria-hidden="true">NullØverflow<span class="sq"></span></div>
 </div>
</footer>
<script src="/assets/site.js?v=2" defer></script>
</body>
</html>
'''

def sec_head(eyebrow, big, serif, lede="", hid=""):
    return f'''<div class="head rv"><p class="eyebrow">{eyebrow}</p><h2 class="h2"{f' id="{hid}"' if hid else ''}>{big}<span class="serif">{serif}</span></h2><p class="lede">{lede}</p></div>'''

# ---------------------------------------------------------------- components
def mock(p, cls=""):
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{e(p["url"])}</span></div>'
            f'<img src="/assets/img/{p["img"]}-d.webp" width="1200" height="750" alt="{e(p["title"])} desktop screen" loading="lazy"></div>'
            + (f'<div class="phone"><img src="/assets/img/{p["img"]}-m.webp" width="390" height="844" alt="{e(p["title"])} mobile screen" loading="lazy"></div>' if p.get("mobile", True) else ""))

def work_card(p, wide=False, offset=False, href=None):
    href = href or f'/work/#{p["slug"]}'
    cls = "card rv" + (" wide" if wide else "") + (" offset" if offset else "")
    return f'''<a class="{cls}" href="{href}">
 <div class="panel {p["tint"]}">{mock(p)}<span class="arr">{ARROW}</span></div>
 <div class="meta"><span class="num">{p["n"]}</span><div><h3>{e(p["title"])}</h3><p class="kind">{e(p["kind"])}</p></div></div>
</a>'''

def cios_card(href="/work/#systems", n="07"):
    return f'''<a class="card rv" href="{href}">
 <div class="panel t-dark"><div class="tpanel"><div class="big">8 AI<span class="serif">modules.</span></div>
 <ul><li>Account dossier</li><li>Meeting automation</li><li>Content arsenal</li><li>Pipeline tracker</li><li>Outreach composer</li><li>SAP event mgmt</li><li>Knowledge base</li><li>Daily brief</li></ul></div><span class="arr">{ARROW}</span></div>
 <div class="meta"><span class="num">{n}</span><div><h3>Commercial Intelligence OS</h3><p class="kind">AI sales platform · GenAI inside SAP workflows (IAP)</p></div></div>
</a>'''

def paper_card(href="/work/#systems", n="08", offset=True):
    return f'''<a class="card rv{' offset' if offset else ''}" href="{href}">
 <div class="panel t-blush"><div class="tpanel ink"><div class="big">IEEE<span class="serif">eScience 2025.</span></div>
 <ul><li>Ensemble clustering</li><li>Syndemic patterns</li><li>RUSH × DePaul</li><li>PyTorch · HPC</li></ul></div><span class="arr">{ARROW}</span></div>
 <div class="meta"><span class="num">{n}</span><div><h3>Syndemics research</h3><p class="kind">Published paper · applied ML research</p></div></div>
</a>'''

def lab_card(n, t, d, skill):
    return f'''<a class="lab rv" href="/lab/{n}/">
 <div class="shot"><img src="/assets/img/lab{n}-d.webp" width="1200" height="750" alt="Screenshot of the {e(t)} interactive lab" loading="lazy"><span class="tag"><i></i>Live</span></div>
 <div class="row"><span class="n">{n}</span><div><h3>{e(t)}</h3><p>{e(d)}</p><span class="skill">{e(skill)}</span></div><span class="play" aria-hidden="true">{ARROW}</span></div>
</a>'''

def service_row(gi, g, link=True):
    name, lede, ico, ids = g
    tag = "a" if link else "div"
    hrefattr = f' href="/services/{ids[0]}/"' if link else ""
    items = " · ".join(SVC[i]["title"] for i in ids)
    return f'''<{tag} class="rowi rv"{hrefattr}>
 <span class="n">0{gi}</span><h3>{e(name)}</h3><span class="ico">{SCENE[ico]}</span>
 <div><p>{e(lede)}</p><p class="muted" style="font-size:13px;margin-top:8px">{e(items)}</p></div>
 <span class="go">{ARROW}</span>
</{tag}>'''

def faq_item(i, q, a, open_=False):
    return f'''<details{' open' if open_ else ''}><summary><span class="n">{i:02d}</span><h3>{e(q)}</h3><span class="pm" aria-hidden="true">+</span></summary><div class="ans">{a}</div></details>'''

PIPE = '''<svg viewBox="0 0 1440 360" role="img" aria-label="How a system moves through the studio: data, model, eval, ship, watch">
 <path d="M60 60h1320" opacity=".5"/><path d="M60 52v16M324 52v16M588 52v16M852 52v16M1116 52v16M1380 52v16" opacity=".5"/>
 <text x="1182" y="40" class="on">∅ SHIPS HERE</text>
 <!-- data -->
 <g transform="translate(130 120)"><ellipse cx="64" cy="18" rx="56" ry="16"/><path d="M8 18v100c0 9 25 16 56 16s56-7 56-16V18"/><path d="M8 52c0 9 25 16 56 16s56-7 56-16M8 86c0 9 25 16 56 16s56-7 56-16"/></g>
 <!-- model -->
 <g transform="translate(400 112)"><circle cx="14" cy="30" r="9"/><circle cx="14" cy="80" r="9"/><circle cx="14" cy="130" r="9"/><circle cx="84" cy="20" r="9"/><circle cx="84" cy="70" r="9"/><circle cx="84" cy="120" r="9"/><circle cx="84" cy="160" r="9" opacity=".4"/><circle cx="150" cy="80" r="11"/>
  <path d="M23 30 75 20M23 30 75 70M23 30 75 120M23 80 75 20M23 80 75 70M23 80 75 120M23 130 75 70M23 130 75 120M93 20 139 80M93 70 139 80M93 120 139 80" opacity=".7"/></g>
 <!-- eval -->
 <g transform="translate(660 118)"><rect x="0" y="0" width="150" height="160"/><path d="M18 30l8 8 14-16M18 70l8 8 14-16M18 110l8 8 14-16"/><path d="M54 30h76M54 70h60M54 110h70"/><path d="M18 140h112" opacity=".4"/></g>
 <!-- ship (highlighted) -->
 <g transform="translate(948 92)"><rect x="0" y="0" width="190" height="64" class="fill-lime"/><text x="24" y="41" style="fill:#181A17;font:900 26px var(--display);letter-spacing:-1.5px">NullØverflow.</text>
  <rect x="-20" y="64" width="230" height="140" class="lime"/><path d="M-20 92h230" class="lime"/><rect x="70" y="128" width="50" height="76" class="lime"/><path d="M8 116h44v40H8zM138 116h44v40h-44z" class="lime"/></g>
 <!-- watch -->
 <g transform="translate(1250 120)"><circle cx="60" cy="70" r="58"/><circle cx="60" cy="70" r="36" opacity=".6"/><circle cx="60" cy="70" r="12" opacity=".6"/><path d="M60 70 104 34"/><circle class="fill-lime blink" cx="88" cy="48" r="6"/></g>
 <path d="M40 300h1360"/>
 <g opacity=".45"><path d="M90 340l24-30M150 340l24-30M210 340l24-30M270 340l24-30M330 340l24-30M390 340l24-30M450 340l24-30M510 340l24-30M570 340l24-30M630 340l24-30M690 340l24-30M750 340l24-30M810 340l24-30M870 340l24-30M930 340l24-30M990 340l24-30M1050 340l24-30M1110 340l24-30M1170 340l24-30M1230 340l24-30M1290 340l24-30M1350 340l24-30"/></g>
 <g class="packet"><rect x="-26" y="-34" width="52" height="30" rx="3" class="fill-lime"/><text x="-12" y="-12" style="fill:#181A17;font:900 18px var(--display);letter-spacing:0">Ø</text><circle cx="-14" cy="0" r="6" style="fill:#181A17;stroke:#DCE87A"/><circle cx="14" cy="0" r="6" style="fill:#181A17;stroke:#DCE87A"/></g>
 <text x="170" y="290">01 DATA</text><text x="440" y="290">02 MODEL</text><text x="700" y="290">03 EVAL</text><text x="1000" y="290" class="on">04 SHIP</text><text x="1262" y="290">05 WATCH</text>
</svg>'''

HERO_ILL = '''<div class="hero-ill" aria-hidden="true">
 <figure><svg viewBox="0 0 212 112"><rect x="1" y="1" width="210" height="110"/><path d="M1 17h210"/><circle cx="12" cy="9" r="2"/><circle cx="20" cy="9" r="2"/><circle cx="28" cy="9" r="2"/>
  <rect x="14" y="30" width="96" height="22" rx="2"/><path d="M22 41h60"/><rect x="100" y="60" width="98" height="22" rx="2"/><path d="M110 71h70"/><path d="M14 96h160"/><path d="M180 92l8 4-8 4"/></svg><figcaption>AI SYSTEMS</figcaption></figure>
 <figure><svg viewBox="0 0 140 112"><rect x="1" y="6" width="56" height="100"/><path d="M12 22h34M12 34h34M12 46h24M12 58h34M12 70h28"/><path d="M64 56h12M72 50l6 6-6 6"/><rect x="83" y="6" width="56" height="100"/><path d="M93 24l4 4 7-8M93 44l4 4 7-8M93 64l4 4 7-8M110 26h20M110 46h20M110 66h20"/></svg><figcaption>AUTOMATION</figcaption></figure>
 <figure><svg viewBox="0 0 120 112"><rect x="1" y="1" width="118" height="88" rx="6"/><rect x="11" y="11" width="98" height="64" rx="3"/><path d="M22 58l14-14 12 10 18-22 16 12 14-10"/><path d="M40 89l-6 20h52l-6-20"/></svg><figcaption>AI LABS</figcaption></figure>
</div>'''

# ---------------------------------------------------------------- pages
def page_home():
    title = "Null Overflow: Web & App Development, AI, ML & Data Analysis"
    desc = "Null Overflow builds websites and web apps, integrates AI chatbots, RAG and agents into your business, and ships machine learning and data analysis on AWS."
    extra = ""
    yogi = PROJECTS[0]
    work = []
    rest = PROJECTS[1:]
    work.append(work_card(rest[0]))
    work.append(work_card(rest[1], offset=True))
    work.append(work_card(rest[2], wide=True))
    work.append(work_card(rest[3]))
    work.append(cios_card(n="06"))
    work.append(paper_card(n="07"))
    faq_all = [it for g in DATA["faq"] for it in g["items"]]
    pick = [0,1,4,5,8,14,16,17]
    faqs = "".join(faq_item(i+1, faq_all[k]["q"], faq_all[k]["a"], i==0) for i,k in enumerate(pick) if k < len(faq_all))
    return head(title, desc, "/", extra) + header() + f'''
<section class="hero" data-hdr>
 <div class="wrap">
  <p class="eyebrow">AI/ML engineering, apps &amp; websites / Led by Rudhvish Patel</p>
  <div class="hero-grid">
   <h1><span>AI &amp; ML</span><span>STUDIO.</span></h1>
   <div>{HERO_ILL}
    <div class="hero-ctas"><a class="btn" href="/contact/">Let’s talk {ARROW}</a><a class="btn ghost" href="#work">See the work</a></div>
   </div>
  </div>
  <div class="hero-foot">
   <p>Production AI, apps and websites, designed, built and hardened for businesses that need them to work on Monday.</p>
   <div class="proof"><q>Research that survives contact with reality.</q><div>Published at IEEE eScience 2025</div></div>
  </div>
 </div>
</section>

<section class="featured" aria-label="Featured project">
 <div class="wrap">
  <a class="feat rv" href="/work/#yogi">
   <div class="feat-stage"><div class="monitor"><div class="screen"><img src="/assets/img/hvac-d.webp" width="1200" height="750" alt="Yogi Heating &amp; Cooling website on a desktop monitor"></div><div class="stand"></div></div></div>
   <div class="feat-copy"><p class="eyebrow">Featured project</p>
    <h3>Yogi<span class="serif">Heating &amp; Cooling.</span></h3>
    <p>{e(yogi["blurb"])}</p>
    <div class="row"><span>Website + field-service CRM</span><span class="arr">{ARROW}</span></div></div>
  </a>
  <div class="feat-cap"><span>Yogi Heating &amp; Cooling / HVAC, Chicago suburbs</span><a href="#work">Explore the work {DOWN}</a></div>
{CLIENTS} </div>
</section>

<section class="band" aria-label="From data to a watched production system">
 <div class="wrap">{PIPE}</div>
</section>

<section class="sec" id="work" aria-labelledby="work-h">
 <div class="wrap">
  {sec_head("Selected work","Selected","work.","Apps, websites, AI platforms and research I have designed and built.","work-h")}
  <div class="work-grid">{"".join(work)}</div>
 </div>
</section>

<section class="sec dark" id="lab" aria-labelledby="lab-h">
 <div class="wrap">
  {sec_head("AI Lab / Play","12 live","labs.","Small browser-only ML experiments. Daily seeds, real models, and nothing leaves your machine. Pick one.","lab-h")}
  <div class="lab-grid">{"".join(lab_card(*l) for l in LABS)}</div>
  <div class="lab-note"><span>Every lab runs entirely in your browser: no sign-up, no tracking of what you type.</span><a class="btn sm" href="/lab/">Open the lab {ARROW}</a></div>
 </div>
</section>

<section class="sec sand" id="services" aria-labelledby="svc-h">
 <div class="wrap">
  {sec_head("Services","Services.","",f"{WORDS[NSVC]} services in {WORDS[len(GROUPS)].lower()} groups. Pick the problem, not the buzzword.","svc-h")}
  <div class="rows">{"".join(service_row(i+1,g) for i,g in enumerate(GROUPS))}</div>
  <p class="note rv">Also: websites and web apps for small businesses, from restaurants and retail to <a href="/work/#yogi">home services</a> and <a href="/work/#ascend">advisory firms</a>, and an <a href="/services/ai-readiness/">AI readiness review</a> when you're not sure what to build yet.</p>
 </div>
</section>

<section class="sec" aria-labelledby="who-h">
 <div class="wrap">
  {sec_head("Who I work with","Who I","work with.","Owners and teams who need software that does a real job, from a one-location business to an enterprise SAP landscape.","who-h")}
  <div class="aud rv">{"".join(f'<a href="{h or "/contact/"}"><div class="top">{SCENE[ic]}<span class="box">{ARROW}</span></div><span class="n">0{i+1}</span><h3>{e(t)}</h3><p>{e(p)}</p>' + (f'<p class="ex">See: {e(ex)}</p>' if h else '<p class="ex">Start a project</p>') + '</a>' for i,(ic,t,p,h,ex) in enumerate(AUD))}</div>
 </div>
</section>

<section class="sec dark" aria-labelledby="how-h">
 <div class="wrap">
  {sec_head("Process","How a project","works.","Four steps. Each one is approved before the next begins.","how-h")}
  <div class="steps rv">{"".join(f'<div><span class="n">0{i+1}</span><h3>{e(t)}</h3><p>{e(p)}</p></div>' for i,(t,p) in enumerate(STEPS))}</div>
  <p class="approve rv">One point of contact from first email to launch: <mark>the person who writes the code is the person who answers your email.</mark></p>
 </div>
</section>

<section class="sec" aria-labelledby="meet-h">
 <div class="wrap founder">
  <figure class="portrait rv" data-photo>
   <img src="/assets/img/rudhvish-formal.webp" width="900" height="1125" alt="Rudhvish Patel, founder of Null Overflow" loading="lazy">
   <figcaption>Rudhvish Patel<span>Founder · AI/ML Engineer</span></figcaption>
  </figure>
  <div class="rv">
   <p class="eyebrow">Meet Rudhvish</p>
   <h2 class="h2" id="meet-h" style="margin-top:20px">The person<span class="serif">behind it.</span></h2>
   <p>I'm an AI/ML Engineer and Technical Lead at IAP in Schaumburg, IL, with an MS in Computer Science (AI) from DePaul. By day I build autonomous SAP Joule agents, a private on-premise LLM platform and AI sales automation; Null Overflow is where I take on production AI, apps and websites end to end.</p>
   <p>My work spans agents and RAG, ML platforms on AWS, computer vision, and research published at IEEE eScience 2025.</p>
   <div class="creds">{"".join(f"<span>{e(c)}</span>" for c in CREDS)}</div>
   <a class="btn ghost" href="/about/">More about me {ARROW}</a>
  </div>
 </div>
</section>

<section class="sec sand" aria-labelledby="num-h">
 <div class="wrap">
  {sec_head("In numbers","Shipped,","counted.","A few numbers from work that is live or published.","num-h")}
  <div class="nums rv">
   <a href="/lab/"><div class="top"><span class="viz">{"".join('<i class="on"></i>' for _ in range(12))}</span>{ARROW}</div><b>12</b><h3>Live browser AI labs</h3><p>From gradient descent golf to a red-team prompt forge.</p></a>
   <a href="/work/#systems"><div class="top"><span class="viz">{"".join('<i class="on"></i>' for _ in range(6))}{"".join('<i></i>' for _ in range(6))}</span>{ARROW}</div><b>6</b><h3>Production ML systems</h3><p>GenAI in SAP, SageMaker scoring, CV/OCR on AWS and more.</p></a>
   <a href="/work/#updown"><div class="top"><span class="viz">{"".join('<i class="on"></i>' for _ in range(9))}{"".join('<i></i>' for _ in range(3))}</span>{ARROW}</div><b>1,800</b><h3>Riders in UPdown's seed community</h3><p>The WhatsApp group the carpooling app was built for.</p></a>
  </div>
 </div>
</section>

<section class="sec" aria-labelledby="notes-h">
 <div class="wrap notes">
  <div class="rv"><p class="eyebrow">Lab blog</p><h2 class="h2" id="notes-h" style="margin-top:20px">Field<span class="serif">notes.</span></h2></div>
  <div class="list rv">{"".join(f'<a href="/lab/blog/{s}/"><span class="date">{d}</span><div><h3>{e(t)}</h3><p>{e(p)}</p></div>{ARROW}</a>' for d,s,t,p in NOTES)}<a href="/lab/blog/"><span class="date">All notes</span><div><h3>Read the lab blog</h3></div>{ARROW}</a></div>
 </div>
</section>

<section class="sec sand" aria-labelledby="faq-h">
 <div class="wrap">
  {sec_head("FAQ","Questions,","answered.","Straight answers before you email. <a href=\"/faq/\">All 18 questions →</a>","faq-h")}
  <div class="faq rv">{faqs}</div>
 </div>
</section>
''' + cta() + footer()

def page_work():
    title = "Web, App and AI/ML Case Studies and Projects · Null Overflow"
    desc = "Selected work: apps and websites for HVAC, restaurant, advisory and D2C businesses, GenAI in SAP workflows, IEEE eScience 2025 research, and ML systems on AWS."
    blocks = []
    for p in PROJECTS:
        blocks.append(f'''<article class="sec" id="{p["slug"]}" style="padding-bottom:0">
 <div class="wrap">
  <div class="card wide rv"><div class="panel {p["tint"]}">{mock(p)}</div></div>
  <div class="rowi" style="border-bottom:0;padding-top:28px"><span class="n">{p["n"]}</span><h3>{e(p["title"])}</h3><span class="ico"></span>
   <div><p style="font-size:16px;color:var(--ink)">{e(p["blurb"])}</p><div class="tags">{"".join(f"<span>{e(t)}</span>" for t in p["stack"])}</div></div><span></span></div>
 </div>
</article>''')
    sysrows = "".join(f'''<div class="rowi rv"><span class="n">{s["n"]}</span><div class="ttl"><h3>{e(s["title"])}</h3><p class="muted" style="font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-top:10px">{e(s["org"])}</p></div><span class="ico">{SYSICO[s["ico"]]}</span><div><p>{e(s["p"])}</p><div class="tags">{"".join(f"<span>{e(t)}</span>" for t in s["tags"])}</div></div><span></span></div>''' for s in SYSTEMS)
    return head(title, desc, "/work/", crumbs=[("Home","/"),("Work","/work/")]) + header("/work/") + f'''
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / Work</p>
 <h1>Selected<span class="serif">work.</span></h1>
 <div class="sub"><p>Apps and websites for real businesses, AI platforms in production, and published research.</p><a class="btn" href="#systems">ML systems {DOWN}</a></div></div></section>
{"".join(blocks)}
<section class="sec" id="systems" aria-labelledby="sys-h"><div class="wrap">
 {sec_head("AI/ML systems","Systems,","shipped.","Production ML and research, mostly inside other organisations' stacks.","sys-h")}
 <div class="rows">{sysrows}</div></div></section>
''' + cta() + footer()

def page_services():
    title = "AI Chatbot, RAG and Automation Services · Null Overflow"
    desc = "AI/ML services: LLM and RAG chatbots, multilingual and WhatsApp bots, n8n automation, document AI, CCTV theft detection, MLOps and LLM security testing."
    out = []
    k = 0
    for gi,(name,lede,ico,ids) in enumerate(GROUPS):
        rows = []
        for sid in ids:
            k += 1; s = SVC[sid]
            rows.append(f'''<div class="rowi svc rv" id="{sid}"><span class="n">{k:02d}</span><h3><a href="/services/{sid}/">{e(s["title"])}</a></h3><span class="ico">{SCENE[ico]}</span>
 <div class="det"><p>{e(s["problem"])}</p><details><summary>Approach &amp; deliverable</summary><dl><div><dt>Approach</dt><dd>{e(s["approach"])}</dd></div><div><dt>Deliverable</dt><dd>{e(s["deliverable"])}</dd></div></dl></details>
 <div class="tags">{"".join(f"<span>{e(t)}</span>" for t in s["tags"])}</div></div><a class="go" href="/services/{sid}/" aria-label="{e(s["title"])}: details and FAQ">{ARROW}</a></div>''')
        out.append(f'<div class="group-h rv"><h2>0{gi+1} {e(name)}</h2><p>{e(lede)}</p></div><div class="rows">{"".join(rows)}</div>')
    return head(title, desc, "/services/", crumbs=[("Home","/"),("Services","/services/")]) + header("/services/") + f'''
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / Services</p>
 <h1>Services.</h1>
 <div class="sub"><p>{WORDS[len(GROUPS)]} groups, {WORDS[NSVC].lower()} services. Scope is set per project; there are no packages and no public price list.</p><a class="btn" href="/contact/">Start with a problem {ARROW}</a></div></div></section>
<section class="sec"><div class="wrap">{"".join(out)}
 <p class="note rv">Websites and web apps: see <a href="/services/web-apps/">websites &amp; web apps</a> and <a href="/work/">the work</a>. Not sure which of these you need? Start with the <a href="/services/ai-readiness/">AI readiness review</a>.</p></div></section>
''' + cta() + footer()

def page_lab():
    title = "AI Lab: 12 Free Machine Learning Games · Null Overflow"
    desc = "Play 12 free browser-based AI and machine learning experiments: gradient descent golf, attention heads, CNN digits, embeddings, RL agents and prompt security."
    return head(title, desc, "/lab/", crumbs=[("Home","/"),("Lab","/lab/")]) + header("/lab/") + f'''
<section class="phero dark" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / Lab</p>
 <h1>AI Lab<span class="serif">/ play.</span></h1>
 <div class="sub"><p>Twelve small, browser-only machine learning experiments. Daily seeds, real models, scores you can beat. Nothing leaves your machine.</p><a class="btn ghost" style="color:var(--cream);border-color:var(--cream)" href="/lab/blog/">Lab blog {ARROW}</a></div></div></section>
<section class="sec dark" style="padding-top:64px"><div class="wrap"><div class="lab-grid">{"".join(lab_card(*l) for l in LABS)}</div>
 <div class="lab-note"><span>Built to teach the ideas behind the production work: calibration, evals, prompt security, optimisers, attention, embeddings, CNNs and RL.</span><a class="btn sm" href="/services/">See the services {ARROW}</a></div></div></section>
''' + cta() + footer()

def page_about():
    title = "Rudhvish Patel, AI/ML Engineer and Tech Lead · Null Overflow"
    desc = "Rudhvish Patel, AI/ML Engineer and Technical Lead at IAP in Schaumburg, IL, and founder of Null Overflow: SAP Joule agents, private LLMs and AI automation."
    prof = json.load(open(ROOT/"_build"/"about_profile.json")); prof.pop("@context",None)
    prof["mainEntity"]["sameAs"] = SAMEAS
    body = (ROOT/"_build"/"about_body.html").read_text(encoding="utf-8")
    return head(title, desc, "/about/", crumbs=[("Home","/"),("About","/about/")], items=[prof], ogtype="profile") + header("/about/") + "\n" + body + cta() + footer()

def page_faq():
    title = "AI Chatbot, Automation and Cost FAQ · Null Overflow"
    desc = "Answers to common questions about AI chatbots, RAG, n8n automation, document AI, CCTV theft detection, data safety, cost drivers and timelines."
    import re
    ent = []; body = []; i = 0
    for g in DATA["faq"]:
        items = []
        for it in g["items"]:
            i += 1; items.append(faq_item(i, it["q"], it["a"], i==1))
            ent.append({"@type":"Question","name":it["q"],"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>","",it["a"])}})
        body.append(f'<h2 class="faq-group-h">{e(g["group"])}</h2><div class="faq">{"".join(items)}</div>')
    ld = {"@type":"FAQPage","@id":SITE+"/faq/#faq","mainEntity":ent}
    return head(title, desc, "/faq/", crumbs=[("Home","/"),("FAQ","/faq/")], items=[ld]) + header("/faq/") + f'''
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / FAQ</p>
 <h1>Questions,<span class="serif">answered.</span></h1>
 <div class="sub"><p>Direct answers to what businesses ask before starting an AI chatbot, RAG, automation, computer vision or ML project. Not covered? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></div></section>
<section class="sec"><div class="wrap">{"".join(body)}</div></section>
''' + cta() + footer()

def page_contact():
    title = "Contact Null Overflow: Start a Web, App or AI/ML Project"
    desc = "Start an AI/ML project with Null Overflow. Email the problem, the data and systems involved, and your timeline for a direct reply. No forms, no auto-pricing."
    return head(title, desc, "/contact/", crumbs=[("Home","/"),("Contact","/contact/")]) + header("/contact/") + f'''
<section class="phero lime" data-hdr style="border-bottom:0"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Contact</p>
 <h1>Let’s<span class="serif">talk.</span></h1>
 <div class="sub"><p>Tell me what you're building. Email is the best first contact: no form, no automated pricing.</p><a class="btn" href="mailto:{EMAIL}">{EMAIL} {ARROW}</a></div></div></section>
<section class="sec"><div class="wrap two"><div><p class="eyebrow">What to include</p></div>
 <div class="tl rv">
  <div><b>01</b><div><h3>The problem</h3><p>What should work differently after this project? Who uses it?</p></div></div>
  <div><b>02</b><div><h3>Data &amp; systems</h3><p>Gmail, a CRM, SAP, PDFs, CCTV, a website: whatever is involved.</p></div></div>
  <div><b>03</b><div><h3>Timeline</h3><p>When you need a first result, and any hard dates.</p></div></div>
 </div></div></section>
<section class="sec sand"><div class="wrap two"><div><p class="eyebrow">Offices</p></div>
 <div class="tl rv">{"".join(f'<div><b>{"US" if a["country"]=="US" else "IN"}</b><div><h3>{e(a["label"])}</h3><p>{e(a["street"])}, {e(a["city"])}, {e(a["region"])} {e(a["zip"])}</p></div></div>' for a in ADDRESSES)}</div></div></section>
''' + footer()


def fmt_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%b %d, %Y")

def page_blog():
    title = "AI and ML Engineering Blog: Field Notes · Null Overflow"
    desc = "Field notes from the Null Overflow bench: RAG permissions, evals, embedding drift, tool calling, latency budgets and computer vision pilots."
    items = "".join(f'<a href="/lab/blog/{p["slug"]}/"><span class="date">{fmt_date(p["date"])}</span><div><h3>{e(p["title"])}</h3><p>{e(p["dek"])}</p></div>{ARROW}</a>' for p in POSTS)
    return head(title, desc, "/lab/blog/", crumbs=[("Home","/"),("Lab","/lab/"),("Blog","/lab/blog/")]) + header("/lab/") + f"""
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/lab/">Lab</a> / Blog</p>
 <h1>Field<span class="serif">notes.</span></h1>
 <div class="sub"><p>Short, practical notes from building production AI: what broke, what fixed it, and what to measure.</p><a class="btn" href="/lab/">Play the labs {ARROW}</a></div></div></section>
<section class="sec"><div class="wrap notes"><div><p class="eyebrow">{len(POSTS)} notes</p></div><div class="list">{items}</div></div></section>
""" + cta() + footer()

def page_post(i):
    p = POSTS[i]
    title, pdesc = POST_SEO[p["slug"]]
    ld = {"@type":"BlogPosting","headline":p["title"],"description":p["dek"],"datePublished":p["date"],
          "author":{"@type":"Person","name":"Rudhvish Patel","url":SITE+"/about/"},"publisher":{"@id":SITE+"/#org"},
          "mainEntityOfPage":SITE+f'/lab/blog/{p["slug"]}/'}
    words = len(re.sub("<[^>]+>"," ",p["body"]).split())
    lab = next((l for l in LABS if l[0]==p["lab"]), None)
    side = f'<a class="lab" href="/lab/{lab[0]}/" style="margin-top:32px"><div class="shot"><img src="/assets/img/lab{lab[0]}-d.webp" width="1200" height="750" alt="Screenshot of the {e(lab[1])} interactive lab" loading="lazy"><span class="tag"><i></i>Try it</span></div><div class="row"><span class="n">{lab[0]}</span><div><h3>{e(lab[1])}</h3><p>{e(lab[2])}</p></div><span class="play">{ARROW}</span></div></a>' if lab else ""
    nxt = POSTS[(i+1) % len(POSTS)]
    return head(title, pdesc, f'/lab/blog/{p["slug"]}/', crumbs=[("Home","/"),("Lab","/lab/"),("Blog","/lab/blog/"),(p["title"],f'/lab/blog/{p["slug"]}/')], items=[ld], ogtype="article", extra=f'<meta property="article:published_time" content="{p["date"]}">') + header("/lab/") + f"""
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/lab/">Lab</a> / <a href="/lab/blog/">Blog</a></p>
 <h1 class="post-h">{e(p["title"])}</h1>
 <div class="sub"><p>{e(p["dek"])}</p><p class="eyebrow">{fmt_date(p["date"])} · {max(1,round(words/220))} min read · Rudhvish Patel</p></div></div></section>
<article class="sec"><div class="wrap two"><aside><p class="eyebrow">Lab blog</p>{side}</aside><div class="prose post">{p["body"]}
 <p class="post-next"><span class="eyebrow">Next note</span><a href="/lab/blog/{nxt["slug"]}/">{e(nxt["title"])} {ARROW}</a></p></div></div></article>
""" + cta() + footer()

# ---------------------------------------------------------------- lab pages (reskin)
def prefix_css(css):
    """Scope the main stylesheet under .ns so it can sit next to the lab games' own CSS without clashes."""
    out=[]; i=0; n=len(css)
    def scope(sel):
        parts=[]
        for x in sel.split(","):
            x=x.strip()
            if not x: continue
            if x in (":root","body","html"): parts.append(".ns"); continue
            if x.startswith("body.menu-open"): parts.append("body.menu-open .ns"+x[len("body.menu-open"):]); continue
            if x.startswith(".js "): x=x[4:]
            parts.append(".ns "+x)
        return ",".join(parts)
    def walk(block):
        res=[]; j=0
        while j < len(block):
            k=block.find("{",j)
            if k<0: break
            sel=block[j:k].strip()
            if sel.startswith("@media") or sel.startswith("@supports"):
                depth=1; m=k+1
                while depth: 
                    if block[m]=="{": depth+=1
                    elif block[m]=="}": depth-=1
                    m+=1
                res.append(sel+"{"+walk(block[k+1:m-1])+"}"); j=m; continue
            if sel.startswith("@keyframes") or sel.startswith("@font-face"):
                depth=1; m=k+1
                while depth:
                    if block[m]=="{": depth+=1
                    elif block[m]=="}": depth-=1
                    m+=1
                res.append(block[j:m].strip()); j=m; continue
            m=block.find("}",k)
            res.append(scope(sel)+block[k:m+1]); j=m+1
        return "".join(res)
    css=re.sub(r"/\*.*?\*/","",css,flags=re.S)
    return walk(css)

LAB_SHELL_EXTRA = """
.ns *{font-family:var(--display)!important;text-shadow:none!important;text-transform:none;letter-spacing:normal;box-shadow:none}
.ns .serif,.ns em.s{font-family:var(--serif)!important}
.ns .logo .o{color:inherit!important;opacity:1!important;font-family:var(--display)!important}
.ns .browser,.ns .phone{box-shadow:0 24px 50px rgba(24,26,23,.22)}
.ns .wrap{max-width:var(--maxw);width:auto;margin:0 auto;padding:0 var(--pad)}
.ns .btn{border-radius:0;min-height:0;font-family:var(--display)}
.ns a{color:inherit}
.ns{color:var(--ink);font-family:var(--display);line-height:1.55;-webkit-font-smoothing:antialiased}
.ns.ns-top{position:sticky;top:0;z-index:400}
.ns .hdr{position:relative;background:var(--cream)}
.ns .labbar{background:var(--ink);color:var(--cream);font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.ns .labbar .wrap{display:flex;justify-content:space-between;align-items:center;height:44px;gap:16px}
.ns .labbar a{text-decoration:none;color:var(--cream);display:inline-flex;gap:8px;align-items:center}
.ns .labbar a:hover{color:var(--lime)}
.ns .labbar b{color:var(--lime)}
.ns .labbar svg{width:12px;height:12px}
.ns.ns-bottom{background:var(--cream)}
@media (max-width:700px){.ns .labbar .mid{display:none}}
main .lab-page-nav{display:none!important}
"""

def page_lab_game(n):
    src = (ROOT/"_build"/"labsrc"/f"lab{n}.html").read_text(encoding="utf-8")
    headpart = src[:src.index("</head>")]
    mainpart = src[src.index("<main>"):src.index("</main>")+7]
    mainpart = re.sub(r'<p class="lab-page-nav">.*?</p>', "", mainpart, flags=re.S)
    idx = [l[0] for l in LABS].index(n)
    prv, nxt = LABS[idx-1], LABS[(idx+1) % len(LABS)]
    lab = LABS[idx]
    more = [LABS[(idx+k) % len(LABS)] for k in (1,2,3)]
    links = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h=="/lab/" else "", t) for t,h in NAV)
    headpart = headpart.replace('<meta name="theme-color" content="#050805"/>','<meta name="theme-color" content="#F2F0E7"/>')
    headpart = headpart.replace('href="/favicon.ico"','href="/favicon.ico?v=2"').replace('href="/icon-32.png"','href="/icon-v2-32.png"').replace('href="/apple-touch-icon.png"','href="/apple-touch-icon-v2.png"').replace('href="/site.webmanifest"','href="/site.webmanifest?v=2"')
    headpart += '<link rel="preload" href="/assets/fonts/hanken-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/lab-shell.css?v=3">\n'
    lt, ld_ = LAB_SEO[n]
    headpart = re.sub(r"<title>.*?</title>", "<title>"+e(lt)+"</title>", headpart, flags=re.S)
    for attr in ('name="description"','property="og:description"','name="twitter:description"'):
        headpart = re.sub(r'(<meta '+re.escape(attr)+r' content=")[^"]*(")', lambda m: m.group(1)+e(ld_)+m.group(2), headpart)
    for attr in ('property="og:title"','name="twitter:title"'):
        headpart = re.sub(r'(<meta '+re.escape(attr)+r' content=")[^"]*(")', lambda m: m.group(1)+e(lt)+m.group(2), headpart)
    headpart += ld_script(f"/lab/{n}/", [("Home","/"),("Lab","/lab/"),(LABS[[l[0] for l in LABS].index(n)][1], f"/lab/{n}/")]) + "\n"
    top = f"""<body>
<div class="ns ns-top">
<a class="skip" href="#main">Skip to the game</a>
<header class="hdr"><div class="wrap">
  <a class="logo" href="/" aria-label="Null Overflow home">{WORD}</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu +</button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn sm" href="/contact/">Let’s talk</a></nav>
</div></header>
<div class="labbar"><div class="wrap"><a href="/lab/{prv[0]}/"><span aria-hidden="true">←</span> {prv[0]} {e(prv[1])}</a><span class="mid"><a href="/lab/">AI Lab</a> / <b>{n} {e(lab[1])}</b></span><a href="/lab/{nxt[0]}/">{nxt[0]} {e(nxt[1])} <span aria-hidden="true">→</span></a></div></div>
</div>
"""
    mainpart = mainpart.replace("<main>", '<main id="main">', 1)
    bottom = f"""
<div class="ns ns-bottom">
<section class="sec dark" aria-labelledby="more-h"><div class="wrap">
 {sec_head("Keep playing","More","labs.","Every lab runs in your browser. Nothing you type leaves your machine.","more-h").replace(' rv"','"')}
 <div class="lab-grid">{"".join(lab_card(*l).replace(' rv"','"') for l in more)}</div>
 <div class="lab-note"><span>Twelve labs, one idea each: the concepts behind production AI, made playable.</span><a class="btn sm" href="/lab/">All 12 labs {ARROW}</a></div>
</div></section>
{cta()}
""" + footer().replace("</main>\n","",1).replace('<script src="/assets/site.js?v=2" defer></script>','</div>\n<script src="/assets/site.js?v=2" defer></script>')
    return headpart + "</head>\n" + top + mainpart + bottom


def page_service(sid):
    s = SVC[sid]; d = SVCD[sid]
    gi, g = next((i,g) for i,g in enumerate(GROUPS) if sid in g[3])
    path = f"/services/{sid}/"
    service_ld = {"@type":"Service","@id":SITE+path+"#service","name":s["title"],"serviceType":s["title"],"description":d["seo_desc"],
                  "provider":{"@id":SITE+"/#org"},"areaServed":"Worldwide","url":SITE+path}
    faq_ld = {"@type":"FAQPage","@id":SITE+path+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["faqs"]]}
    crumbs = [("Home","/"),("Services","/services/"),(s["title"],path)]
    today = datetime.date.today().isoformat()
    short = f'{s["title"]} from Null Overflow: {s["approach"]} You get {s["deliverable"][0].lower()+s["deliverable"][1:]} Typical timeline: {WEEKS[sid]}.'
    webpage = {"@type":"WebPage","@id":SITE+path,"url":SITE+path,"name":d["seo_title"],"description":short,"dateModified":today,
               "author":{"@id":SITE+"/about/#rudhvish"},"publisher":{"@id":SITE+"/#org"},"about":{"@id":SITE+path+"#service"},"isPartOf":{"@id":SITE+"/#website"},
               "speakable":{"@type":"SpeakableSpecification","cssSelector":["#in-short"]}}
    others = [x for x in g[3] if x != sid] or [x for x in ["ai-readiness","llm-rag","web-apps"] if x != sid][:2]
    def lst(items): return "".join(f'<div><b>{i+1:02d}</b><div><p style="font-size:17px;color:var(--ink)">{e(t)}</p></div></div>' for i,t in enumerate(items))
    steps = "".join(f'<div><b>{i+1:02d}</b><div><h3>{e(t)}</h3><p>{e(p)}</p></div></div>' for i,(t,p) in enumerate(STEPS))
    faqs = "".join(f'<div><b>Q{i+1}</b><div><h3>{e(q)}</h3><p>{e(a)}</p></div></div>' for i,(q,a) in enumerate(d["faqs"]))
    rel = "".join(f'<a class="btn ghost sm" href="/services/{x}/">{e(SVC[x]["title"])} {ARROW}</a> ' for x in others)
    return head(d["seo_title"], d["seo_desc"], path, crumbs=crumbs, items=[service_ld, faq_ld, webpage]) + header("/services/") + f"""
<section class="phero lime" data-hdr><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/services/">Services</a> / {e(s["title"])}</p>
 <h1 class="post-h">{e(s["title"])}</h1>
 <div class="sub"><p>{e(s["problem"])}</p><a class="btn" href="mailto:{EMAIL}?subject={e(s["title"])}">Ask about this {ARROW}</a></div></div></section>
<section class="sec" style="padding-bottom:0"><div class="wrap two"><div><p class="eyebrow">In short</p></div>
 <div><p id="in-short" style="font-size:clamp(19px,1.6vw,23px);line-height:1.5;color:var(--ink)">{e(short)}</p>
 <p class="muted" style="font-size:13px;margin-top:14px">By <a href="/about/">Rudhvish Patel</a>, AI/ML Engineer · Last updated <time datetime="{today}">{fmt_date(today)}</time></p></div></div></section>
<section class="sec"><div class="wrap two"><div><p class="eyebrow">What it is</p></div>
 <div class="prose rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin-bottom:20px">What is included in {e(s["title"].lower())}?</h2><p>{e(s["approach"])}</p><p><strong>What you get:</strong> {e(s["deliverable"])}</p></div></div></section>
<section class="sec sand"><div class="wrap two"><div><p class="eyebrow">Who it's for</p></div>
 <div class="rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin-bottom:20px">Who is it for?</h2><div class="tl">{lst(d["who"])}</div></div></div></section>
<section class="sec"><div class="wrap two"><div><p class="eyebrow">How we work</p></div>
 <div class="rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin-bottom:20px">How does the work run?</h2><div class="tl">{steps}</div></div></div></section>
<section class="sec sand"><div class="wrap two"><div><p class="eyebrow">Typical timeline</p></div>
 <div class="rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin-bottom:12px">How long does it take?</h2><p style="font-size:22px;font-weight:800;letter-spacing:-.02em;margin-bottom:20px">{e(WEEKS[sid])}</p><div class="tl">{lst(d["timeline"])}<p class="muted" style="margin-top:16px">{e(STAGED)}</p></div></div></div></section>
<section class="sec"><div class="wrap two"><div><p class="eyebrow">Tech stack</p></div>
 <div class="rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin-bottom:20px">Which technologies are used?</h2><div class="stack">{"".join(f"<span>{e(t)}</span>" for t in s["tags"])}</div></div></div></section>
<section class="sec sand" aria-labelledby="faq-h"><div class="wrap two"><div><p class="eyebrow">FAQ</p></div>
 <div class="rv"><h2 class="h2" id="faq-h" style="font-size:clamp(28px,3vw,40px);margin-bottom:20px">Questions clients ask</h2><div class="tl">{faqs}</div></div></div></section>
<section class="sec"><div class="wrap"><p class="eyebrow" style="margin-bottom:16px">Related services</p><div>{rel}<a class="btn sm" href="/services/">All services {ARROW}</a></div></div></section>
""" + cta() + footer()

AI_BOTS = ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","Applebot-Extended","Bingbot","CCBot"]
ROBOTS = ("# Search engines and AI assistants are welcome to read and cite this site.\n"
          "User-agent: *\nAllow: /\nDisallow: /404/\nDisallow: /404.html\n\n"
          + "".join(f"User-agent: {b}\n" for b in AI_BOTS) + "Allow: /\nDisallow: /404/\nDisallow: /404.html\n\n"
          + f"Sitemap: {SITE}/sitemap.xml\n")
INDEXNOW_KEY = "85f9de349a67c92ffbecc0a6a6a6f812"

def strip_tags(h): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",h)).strip()

def llms_txt(full=False):
    L = ["# Null Overflow", "",
         "> Null Overflow is a studio led by Rudhvish Patel (AI/ML Engineer and Technical Lead, MS Computer Science in AI from DePaul University) that builds websites, web and mobile apps, AI integrations (chatbots, RAG, agents, automation), machine learning systems and data analysis for businesses. Offices in Chicago, USA and Ahmedabad, India. Contact: "+EMAIL+".", "",
         "Delivery is fast: typical first scopes ship in days to a few weeks (see each service). Scope is set per project; there is no public price list.", "",
         "## Services"]
    for g in GROUPS:
        for sid in g[3]:
            s_ = SVC[sid]; d = SVCD[sid]
            L.append(f"- [{s_['title']}]({SITE}/services/{sid}/): {d['seo_desc']} Typical timeline: {WEEKS[sid]}.")
    L += ["", "## Key pages",
          f"- [Home]({SITE}/): overview, featured work and client sites",
          f"- [Work]({SITE}/work/): client websites and apps, AI/ML systems and published research",
          f"- [About Rudhvish Patel]({SITE}/about/): experience, credentials and current work",
          f"- [FAQ]({SITE}/faq/): cost drivers, timelines, data safety, chatbots, automation, computer vision",
          f"- [Contact]({SITE}/contact/): email {EMAIL}; offices " + "; ".join(f"{a['street']}, {a['city']}, {a['region']} {a['zip']}" for a in ADDRESSES),
          "", "## Lab and writing",
          f"- [AI Lab]({SITE}/lab/): 12 free browser-based machine learning games"]
    L += [f"- [{p['title']}]({SITE}/lab/blog/{p['slug']}/): {p['dek']}" for p in POSTS]
    L += ["", "## Profiles"] + [f"- {u}" for u in SAMEAS]
    if full:
        L += ["", "---", "", "# Full service details"]
        for g in GROUPS:
            for sid in g[3]:
                s_ = SVC[sid]; d = SVCD[sid]
                L += ["", f"## {s_['title']}", f"URL: {SITE}/services/{sid}/", "", s_["problem"], "", s_["approach"], "", f"Deliverable: {s_['deliverable']}",
                      f"Typical timeline: {WEEKS[sid]}", f"Tech: {', '.join(s_['tags'])}", "", "Who it is for:"] + [f"- {w}" for w in d["who"]] + ["", "FAQ:"]
                for q,a in d["faqs"]: L += [f"- Q: {q}", f"  A: {a}"]
        L += ["", "# General FAQ"]
        for g in DATA["faq"]:
            L += ["", f"## {g['group']}"]
            for it in g["items"]: L += [f"- Q: {it['q']}", f"  A: {strip_tags(it['a'])}"]
    return "\n".join(L) + "\n"


HTACCESS = r"""# Null Overflow — generated by _build/build.py. Edit there, not here.
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
  RewriteEngine On
  # Force HTTPS and the canonical host (www -> non-www) in one hop
  RewriteCond %{HTTPS} off [OR]
  RewriteCond %{HTTP_HOST} ^www\. [NC]
  RewriteRule ^ https://null-overflow.com%{REQUEST_URI} [L,R=301]
  # Old URLs
  RewriteRule ^capabilities/?$ /services/ [L,R=301]
  # Static site: real files and folders are served as-is; unknown paths fall to the 404 page (no SPA fallback, so no soft-404s)
</IfModule>

<IfModule mod_brotli.c>
  AddOutputFilterByType BROTLI_COMPRESS text/html text/plain text/css text/xml application/javascript application/json application/xml image/svg+xml application/manifest+json
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/plain text/css text/xml application/javascript application/json application/xml image/svg+xml application/manifest+json
</IfModule>

<IfModule mod_mime.c>
  AddType application/manifest+json .webmanifest
  AddType image/webp .webp
  AddType font/woff2 .woff2
</IfModule>

<IfModule mod_headers.c>
  Header always set Strict-Transport-Security "max-age=31536000"
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  # Assets referenced with ?v= or hashed names: cache for a year
  <FilesMatch "\.(css|js|woff2?|webp|png|jpg|jpeg|svg|ico)$">
    Header set Cache-Control "public, max-age=31536000, immutable"
  </FilesMatch>
  # HTML and crawl files: always revalidate
  <FilesMatch "\.(html|xml|txt|webmanifest)$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
</IfModule>
"""

def write_sitemap(urls):
    """lastmod = the date a page's built HTML last changed (tracked in _build/lastmod.json)."""
    store_p = ROOT/"_build"/"lastmod.json"
    store = json.loads(store_p.read_text()) if store_p.exists() else {}
    today = datetime.date.today().isoformat()
    for u in urls:
        f = ROOT/(u.strip("/")+"/index.html" if u != "/" else "index.html")
        h = hashlib.sha1(f.read_bytes()).hexdigest()
        if store.get(u,{}).get("hash") != h: store[u] = {"hash":h,"date":today}
    store_p.write_text(json.dumps(store, indent=1, sort_keys=True))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{store[u]['date']}</lastmod></url>\n" for u in urls) + "</urlset>\n")

def page_redirect(to):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}"><meta http-equiv="refresh" content="0; url={to}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>'''

def write(rel, s):
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8")

if __name__ == "__main__":
    write("index.html", page_home())
    write("work/index.html", page_work())
    write("services/index.html", page_services())
    write("lab/index.html", page_lab())
    write("about/index.html", page_about())
    write("faq/index.html", page_faq())
    write("contact/index.html", page_contact())
    write("capabilities/index.html", page_redirect("/services/"))
    write("lab/blog/index.html", page_blog())
    for i,p in enumerate(POSTS): write(f'lab/blog/{p["slug"]}/index.html', page_post(i))
    for l in LABS: write(f"lab/{l[0]}/index.html", page_lab_game(l[0]))
    css = (ROOT/"assets"/"site.css").read_text()
    write("assets/lab-shell.css", prefix_css(css) + LAB_SHELL_EXTRA)
    for sid in SVC: write(f"services/{sid}/index.html", page_service(sid))
    urls = ["/","/work/","/services/"] + [f"/services/{sid}/" for g in GROUPS for sid in g[3]] + ["/lab/","/about/","/faq/","/contact/","/lab/blog/"] + [f'/lab/blog/{p["slug"]}/' for p in POSTS] + [f"/lab/{l[0]}/" for l in LABS]
    write_sitemap(urls)
    write("robots.txt", ROBOTS)
    write("llms.txt", llms_txt())
    write("llms-full.txt", llms_txt(full=True))
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write(".htaccess", HTACCESS)
    if ASK: print("Open questions for Rudhvish (not on site):", *ASK, sep="\n - ")
    print("built")
