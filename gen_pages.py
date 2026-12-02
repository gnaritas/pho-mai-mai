#!/usr/bin/env python3
"""gen_pages.py — build remaining template-v2 pages for Phở Mãi Mãi (t_fa72596f, 2026-12-01).
Reuses the header/footer blocks lifted verbatim from index.html so the identical-NAP
footer gate passes by construction. Hand-written: index.html, menu.html.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://pho-mai-mai-demo.up.railway.app"
BUILT = "2026-12-01"

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
m = re.search(r"(<header class=\"site\">[\s\S]*?</header>)", idx)
header = m.group(1)
m = re.search(r"(<footer class=\"site\">[\s\S]*?</footer>)", idx)
footer = m.group(1)

def head(title, desc, canonical, og_title, og_desc, ld_blocks):
    ld = "".join(f'<script type="application/ld+json">\n{blk}\n</script>\n' for blk in ld_blocks)
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Phở Mãi Mãi">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{ORIGIN}{canonical}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header}
<main id="main">
{main}
</main>
{footer}
</body>
</html>
'''

MAP_IFRAME = ('<iframe src="https://www.google.com/maps?q=1898%20W%203500%20S%20Ste%2010%2C%20West%20Valley%20City%2C%20UT%2084119&amp;output=embed" '
              'title="Map showing Phở Mãi Mãi at 1898 W 3500 S Ste 10 in West Valley City, Utah"></iframe>')

def crumb(a, b):
    return f'<p class="crumbs"><a href="/">Home</a> · {b}</p>'

def bld(name, pos2):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":f"{ORIGIN}/"},
        {"@type":"ListItem","position":2,"name":name,"item":f"{ORIGIN}/{pos2}"}]}, ensure_ascii=False)

PROVIDER = {"@type":"Restaurant","name":"Phở Mãi Mãi","telephone":"+1-801-739-3449",
            "address":{"@type":"PostalAddress","streetAddress":"1898 W 3500 S, Ste 10","addressLocality":"West Valley City","addressRegion":"UT","postalCode":"84119","addressCountry":"US"}}

pages = {}

# ---- detail 1: northern-style pho ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("/", "Northern-style pho") + '''
    <p class="kicker">Northern-style pho</p>
    <h1>The northern way at the table.</h1>
    <p class="lead">Phở is Vietnam's national bowl — and there isn't one way to cook it. The north, around Hanoi, keeps the broth savory and the bowl focused. The south, around Ho Chi Minh City, leans sweeter and passes a long table of herbs and sauces. Phở Mãi Mãi drives north.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>In Utah right now, the pho you see most is the southern kind: brighter, sweeter, with a mountain of garnish on the side. That style has its place. This kitchen chose the other one.</p>
        <div class="pull">More savory, simpler, and rustic — a deeply beefy broth doing the work.</div>
        <p>Northern-style pho strips the bowl back to what matters: broth simmered deep into beef, rice noodles, sliced meat, onion, and herb — nothing layered on top to hide the stock. The seasoning lives <em>in</em> the pot, not in squeeze bottles on the table.</p>
        <p>Pho is the specialty of the house here — the reason the shop exists. And everything at Phở Mãi Mãi is house-made, from the pot to the plate.</p>
        <p class="ctas">
          <a class="btn" href="tel:+180****3449">Call (801) 739-3449</a>
          <a class="btn-ghost" href="/menu">See the menu</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Order this</h3>
        <p>The quickest way to a bowl: phone the shop.</p>
        <a class="btn" href="tel:+180****3449">Call to order</a>
        <a class="btn-ghost" href="https://www.doordash.com/store/pho-mai-mai-west-valley-city-51636241/" rel="noopener">Order on DoorDash</a>
        <p style="margin-top:18px">Or come by on 35th South — call for today's hours.</p>
        <p style="margin-bottom:0"><a href="/takeout-delivery-west-valley-city">Takeout &amp; delivery options →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>
      <div class="infocard">
        <h3>Find the shop</h3>
        <dl>
          <dt>Address</dt><dd>1898 W 3500 S, Ste 10<br>West Valley City, UT 84119</dd>
          <dt>Phone</dt><dd><a href="tel:+180****3449">(801) 739-3449</a></dd>
          <dt>Email</dt><dd><a href="mailto:phomaimai.slc@gmail.com">phomaimai.slc@gmail.com</a></dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''
pages["pho-northern-style-west-valley-city.html"] = head(
    "Northern-Style Pho — Phở Mãi Mãi, West Valley City UT",
    "What northern Vietnamese-style pho means at Phở Mãi Mãi in West Valley City — a savory, simple, rustic bowl built on a deeply beefy broth. The specialty of the house. Call (801) 739-3449.",
    "/pho-northern-style-west-valley-city",
    "Northern-style pho — Phở Mãi Mãi, West Valley City",
    "Savory, simple, rustic — a deeply beefy broth doing the work. This is what northern-style pho means at Phở Mãi Mãi.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Northern-Style Pho","serviceType":"Pho",
                 "description":"Northern Vietnamese-style pho with a deeply beefy broth — savory, simple, rustic. The specialty of the house at Phở Mãi Mãi, West Valley City.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"West Valley City","address":{"@type":"PostalAddress","addressLocality":"West Valley City","addressRegion":"UT","postalCode":"84119","addressCountry":"US"}},
                 "url":f"{ORIGIN}/pho-northern-style-west-valley-city"}, ensure_ascii=False), bld("Northern-style pho","pho-northern-style-west-valley-city")])

# ---- detail 2: takeout & delivery ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("/", "Takeout &amp; delivery") + '''
    <p class="kicker">Takeout &amp; delivery</p>
    <h1>Take it home.</h1>
    <p class="lead">Takeout and contactless delivery run every service — phone orders are the quickest way in, and delivery plus pickup are up on DoorDash.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p><strong>By phone:</strong> call <a href="tel:+180****3449">(801) 739-3449</a> for takeout or contactless delivery. Call ahead and your bowls get packed the second the pot says ready.</p>
        <p><strong>By DoorDash:</strong> delivery and pickup through DoorDash — order online, track it live, and it arrives at your door.</p>
        <div class="pull">Order online and track your order live.</div>
        <p><strong>In person:</strong> 1898 W 3500 S, Suite 10, West Valley City — on 35th South. Call for today's hours before you head over.</p>
        <p class="ctas">
          <a class="btn" href="tel:+180****3449">Call (801) 739-3449</a>
          <a class="btn-ghost" href="https://www.doordash.com/store/pho-mai-mai-west-valley-city-51636241/" rel="noopener">Open DoorDash</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Order right now</h3>
        <p>Phone, DoorDash, or the front door — all three work.</p>
        <a class="btn" href="tel:+180****3449">Call to order</a>
        <a class="btn-ghost" href="https://www.doordash.com/store/pho-mai-mai-west-valley-city-51636241/" rel="noopener">Order on DoorDash</a>
        <p style="margin-top:18px">Questions first? <a href="/contact">Send us a note</a>.</p>
        <p style="margin-bottom:0"><a href="/pho-northern-style-west-valley-city">What makes our pho different →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>
      <div class="infocard">
        <h3>Pickup spot</h3>
        <dl>
          <dt>Address</dt><dd>1898 W 3500 S, Ste 10<br>West Valley City, UT 84119</dd>
          <dt>Phone</dt><dd><a href="tel:+180****3449">(801) 739-3449</a></dd>
          <dt>Delivery</dt><dd>Contactless by phone · <a href="https://www.doordash.com/store/pho-mai-mai-west-valley-city-51636241/" rel="noopener">DoorDash</a></dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''
pages["takeout-delivery-west-valley-city.html"] = head(
    "Takeout &amp; Delivery — Phở Mãi Mãi, West Valley City UT",
    "Order pho to go at Phở Mãi Mãi in West Valley City — takeout and contactless delivery by phone at (801) 739-3449, plus delivery and pickup through DoorDash.",
    "/takeout-delivery-west-valley-city",
    "Takeout &amp; delivery — Phở Mãi Mãi, West Valley City",
    "Takeout and contactless delivery by phone, or delivery and pickup through DoorDash. 1898 W 3500 S, Ste 10.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Takeout &amp; Delivery","serviceType":"Takeout · Contactless delivery · DoorDash delivery",
                 "description":"Takeout and contactless delivery by phone, plus delivery and pickup through DoorDash, from Phở Mãi Mãi in West Valley City, Utah.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"West Valley City","address":{"@type":"PostalAddress","addressLocality":"West Valley City","addressRegion":"UT","postalCode":"84119","addressCountry":"US"}},
                 "url":f"{ORIGIN}/takeout-delivery-west-valley-city"}, ensure_ascii=False), bld("Takeout &amp; Delivery","takeout-delivery-west-valley-city")])

# ---- contact ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("/", "Visit &amp; contact") + '''
    <p class="kicker">Visit &amp; contact</p>
    <h1>Come by, call, or write.</h1>
    <p class="lead">The quickest line to the kitchen is the phone. For anything else — a question, a big order, feedback — the form below lands with the shop.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div>
        <h2>Send a note</h2>
        <hr class="goldrule">
        <form class="cform" method="post" action="/contact">
          <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" required></textarea></div>
          <p style="margin:0"><button class="btn" type="submit">Send it</button></p>
          <p class="fine">Your note goes straight to the shop and nothing else. No newsletters, no spam, no lists.</p>
        </form>
      </div>
      <div class="sidecard">
        <h3>The shop</h3>
        <dl style="margin:0;font-size:15px;color:#d5c8b2">
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e8b25f;margin-top:14px">Address</dt>
          <dd style="margin:4px 0 0">1898 W 3500 S, Ste 10<br>West Valley City, UT 84119</dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e8b25f;margin-top:14px">Phone</dt>
          <dd style="margin:4px 0 0"><a href="tel:+180****3449">(801) 739-3449</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e8b25f;margin-top:14px">Email</dt>
          <dd style="margin:4px 0 0"><a href="mailto:phomaimai.slc@gmail.com">phomaimai.slc@gmail.com</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e8b25f;margin-top:14px">Find online</dt>
          <dd style="margin:4px 0 0"><a href="https://www.facebook.com/profile.php?id=61579423845303" rel="noopener">Facebook</a> · <a href="https://www.instagram.com/phomaimai.slc/" rel="noopener">Instagram</a> · <a href="https://www.doordash.com/store/pho-mai-mai-west-valley-city-51636241/" rel="noopener">DoorDash</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#e8b25f;margin-top:14px">Hours</dt>
          <dd style="margin:4px 0 0">Open — call for today's hours</dd>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapframe" style="min-height:420px">''' + MAP_IFRAME + '''</div>
  </div>
</section>
'''
pages["contact.html"] = head(
    "Visit &amp; Contact — Phở Mãi Mãi, West Valley City UT",
    "Visit Phở Mãi Mãi at 1898 W 3500 S, Ste 10, West Valley City, UT — call (801) 739-3449, email phomaimai.slc@gmail.com, or send a note with the contact form.",
    "/contact",
    "Visit &amp; contact — Phở Mãi Mãi, West Valley City",
    "1898 W 3500 S, Ste 10 — call (801) 739-3449 or send the shop a note. Directions, phone, email, and a map.",
    [json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Visit &amp; Contact — Phở Mãi Mãi","url":f"{ORIGIN}/contact",
                 "about":PROVIDER}, ensure_ascii=False), bld("Visit &amp; Contact","contact")])

# ---- privacy ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("/", "Privacy") + '''
    <p class="kicker">Privacy</p>
    <h1>Plain-words privacy.</h1>
    <p class="lead">This site belongs to Phở Mãi Mãi, a pho restaurant in West Valley City, Utah. It collects as little as it can — here's all of it.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <h2>What the form collects</h2>
        <hr class="goldrule">
        <p>The contact form takes your name and message, plus an optional phone number and email — nothing else. It sends that to the shop so the shop can answer you. The note is kept only as long as it takes to reply and settle the matter, and it isn't added to any list.</p>
        <h2>No trackers</h2>
        <hr class="goldrule">
        <p>No analytics scripts, no advertising pixels, no third-party cookies. The site runs on one stylesheet and nothing that watches you. Nothing is sold, shared, or traded.</p>
        <h2>Questions</h2>
        <hr class="goldrule">
        <p>Write to <a href="mailto:phomaimai.slc@gmail.com">phomaimai.slc@gmail.com</a> or call <a href="tel:+180****3449">(801) 739-3449</a> — a person reads it. If anything here changes, this page and its date change with it.</p>
        <p class="fine">Effective {BUILT}.</p>
      </div>
      <div class="sidecard">
        <h3>The short version</h3>
        <p>Name + message (phone/email optional) → sent to the shop → kept until answered → gone. No trackers, no cookies, no lists, nothing sold.</p>
        <a class="btn-ghost" href="/contact">Send a note</a>
      </div>
    </div>
  </div>
</section>
'''.replace("{BUILT}", BUILT)
pages["privacy.html"] = head(
    "Privacy Policy — Phở Mãi Mãi, West Valley City UT",
    "Plain-words privacy for the Phở Mãi Mãi website — what the contact form collects, and the fact that no trackers or cookies are set. Phở Mãi Mãi, West Valley City, Utah.",
    "/privacy",
    "Privacy Policy — Phở Mãi Mãi",
    "Name + message go to the shop and nowhere else. No trackers, no cookies, nothing sold.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Privacy Policy — Phở Mãi Mãi","url":f"{ORIGIN}/privacy"}, ensure_ascii=False), bld("Privacy","privacy")])

# ---- 404 ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>That page isn't here.</h1>
    <p>Head back to the home page, look at the menu, or call the shop — (801) 739-3449.</p>
    <p style="margin-top:30px">
      <a class="btn" href="/">Home</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/menu">Menu</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/contact">Contact</a>
    </p>
  </div>
</section>
'''
pages["404.html"] = head(
    "Page not found — Phở Mãi Mãi, West Valley City UT",
    "That page isn't here — head back to the Phở Mãi Mãi home page or the menu. Northern-style pho in West Valley City, Utah.",
    "/404",
    "Page not found — Phở Mãi Mãi",
    "That page isn't here — head back to the home page or the menu, or call the shop.",
    [])

# ---- thanks ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>Message sent — thank you.</h1>
    <p>Your note is on its way to the shop. We'll get back to you as soon as we can — or call (801) 739-3449 and skip the wait.</p>
    <p style="margin-top:30px">
      <a class="btn" href="/">Back to the home page</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/menu">See the menu</a>
    </p>
  </div>
</section>
'''
pages["thanks.html"] = head(
    "Message sent — Phở Mãi Mãi, West Valley City UT",
    "Your message is on its way to Phở Mãi Mãi in West Valley City. Northern-style pho at 1898 W 3500 S, Ste 10 — call (801) 739-3449.",
    "/thanks",
    "Message sent — Phở Mãi Mãi",
    "Thanks for writing — the shop will get back to you as soon as it can.",
    [])

for fname, html in pages.items():
    out = os.path.join(PUB, fname)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", fname, os.path.getsize(out), "B")

# ---- sitemap + robots ----
loc_paths = ["/", "/menu", "/pho-northern-style-west-valley-city", "/takeout-delivery-west-valley-city", "/contact", "/privacy", "/thanks"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in loc_paths:
    sm += f'  <url><loc>{ORIGIN}{p}</loc><lastmod>{BUILT}</lastmod></url>\n'
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w").write(sm)
open(os.path.join(PUB, "robots.txt"), "w").write(
    f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
