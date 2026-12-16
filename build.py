#!/usr/bin/env python3
"""Generate the Axiom Zeta Innovations commercial site (preview tree).
Identity: Dec 13 editorial-luxe (serif display, ivory, metallic gold,
crimson/violet nebula) fused with graphite/midnight + cyan/violet accents."""
import os
OUT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "anthony.castro@axiomzetainnovations.com"
BRAND = "Advanced technology. Independent innovation. Human sovereignty."
NAV = [("index.html","Home"),("brmo-nexus.html","BRMO Nexus"),("evie.html","EVIE"),
("technology.html","Technology"),("propulsion.html","Propulsion"),
("enterprise.html","Enterprise"),("research.html","Research"),
("about.html","About"),("contact.html","Contact")]

def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Axiom Zeta Innovations</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.axiomzetainnovations.com/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Axiom Zeta Innovations">
<meta property="og:title" content="{title} — Axiom Zeta Innovations">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://www.axiomzetainnovations.com/{path}">
<meta property="og:image" content="https://www.axiomzetainnovations.com/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Axiom Zeta Innovations — Intelligence. Efficiency. Sovereignty. BRMO Nexus now live.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} — Axiom Zeta Innovations">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://www.axiomzetainnovations.com/og-image.jpg">
<meta name="theme-color" content="#06070f">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90' fill='%23c9a227'%3E%E2%97%88%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Axiom Zeta Innovations LLC","url":"https://www.axiomzetainnovations.com/","email":"{EMAIL}","telephone":"+1-361-516-7418","slogan":"{BRAND}","description":"Texas-based technology company specializing in information compression, computational efficiency, sovereign artificial intelligence, advanced memory architectures and exploratory propulsion research.","address":{{"@type":"PostalAddress","addressRegion":"TX","addressCountry":"US"}}}}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(current):
    links = "\n".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h==current else ""}>{t}</a>' for h,t in NAV)
    return f"""<header class="site-header">
  <a class="brand" href="index.html" aria-label="Axiom Zeta Innovations — home">
    <span class="brand-mark" aria-hidden="true">◈</span>
    <span class="brand-text">Axiom Zeta<small>Innovations</small></span>
  </a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Open navigation">☰</button>
  <nav id="site-nav" class="site-nav" aria-label="Primary">
{links}
<a class="nav-cta" href="brmo-nexus.html">Explore BRMO Nexus</a>
  </nav>
</header>
<main id="main">
"""

FOOTER = f"""</main>
<footer class="site-footer">
  <div class="footer-grid">
    <div>
      <p class="footer-brand">◈ Axiom Zeta Innovations LLC</p>
      <p>{BRAND}</p>
      <p class="muted">A Texas-based technology company specializing in information compression, computational efficiency, sovereign artificial intelligence, advanced memory architectures and exploratory propulsion research.</p>
    </div>
    <nav aria-label="Footer">
      <p class="footer-head">Explore</p>
      {"".join(f'<a href="{h}">{t}</a>' for h,t in NAV)}
    </nav>
    <div>
      <p class="footer-head">Contact &amp; policies</p>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="tel:+13615167418">+1 (361) 516-7418</a>
      <a href="privacy.html">Privacy Policy</a>
      <a href="terms.html">Terms of Service</a>
      <a href="refund.html">Refund Policy</a>
      <p class="muted">Product availability and research maturity are labeled as they are. Proprietary architectures and implementation details are not disclosed on this site.</p>
    </div>
  </div>
  <p class="footer-base">© 2026 Axiom Zeta Innovations LLC, Texas. {BRAND}</p>
</footer>
<script src="script.js" defer></script>
</body>
</html>
"""

def page(fname, title, desc, body, current=None):
    html = head(title, desc, "" if fname=="index.html" else fname) + header(current or fname) + body + FOOTER
    with open(os.path.join(OUT, fname), "w") as f: f.write(html)
    print(fname, len(html))

def waitlist(subject, label, note):
    return f"""<form class="waitlist" data-subject="{subject}" novalidate>
<label>Email address<input type="email" name="email" required autocomplete="email" placeholder="you@example.com"></label>
<label>Name (optional)<input type="text" name="name" autocomplete="name"></label>
<button class="btn primary" type="submit">{label}</button>
<p class="form-note">{note} Submitting opens your email client addressed to {EMAIL} — no account is created and nothing is charged.</p>
</form>"""

TIERS = [
 dict(name="BRMO Nexus", price="$99", unit="USD", tag="Intelligent compression. Complete control.",
   status="Early access", delivery="Digital software download",
   desc="Our foundational digital compression workbench, designed for individuals, developers and professionals seeking greater control over their data.",
   feats=["Graphical user interface","Adaptive codec selection","Reversible dictionary transformation",
          "SHA-256 integrity verification","Comparative compression benchmarking","Integrity testing",
          "Local-first architecture"],
   cta="Join Early Access", subject="BRMO Nexus — Early Access"),
 dict(name="BRMO Nexus Portable", price="$179.99", unit="USD", tag="Your compression technology. Wherever you go.",
   status="Available — register interest", delivery="Physical product (USB)",
   desc="A physical, preconfigured USB-based edition designed to bring BRMO technology to compatible computing environments.",
   feats=["All standard BRMO Nexus capabilities","Physical USB storage device",
          "Preconfigured software environment","Portable execution",
          "Local and offline operation","Installation-free operation on supported systems"],
   cta="Register Interest", subject="BRMO Nexus Portable — Register Interest"),
 dict(name="BRMO Nexus Apex", price="$300", unit="USD", tag="Advanced compression meets computational intelligence.",
   status="In Development", delivery="Digital software download",
   desc="The flagship BRMO Nexus edition, integrating our next-generation compression, neural prediction and memory technologies.",
   feats=["All standard BRMO Nexus capabilities (planned)","Advanced native BRMO compression engine (planned)",
          "BRMO-EVIE hybrid architecture (planned)","pVRAM memory technology integration (planned)",
          "Advanced neural prediction (planned)","Large-file streaming and processing (planned)",
          "Adaptive information optimization (planned)","Standalone application (planned)",
          "Advanced performance analytics (planned)","Commercial software licensing (planned)"],
   cta="Join the Apex Waitlist", subject="BRMO Nexus Apex — Waitlist"),
]

def tier_cards(with_forms=False):
    out = ['<div class="grid tiers">']
    for i, t in enumerate(TIERS):
        feats = "".join(
            f'<li>{f.replace(" (planned)", " <span class=\"planned\">(planned)</span>")}</li>'
            for f in t["feats"])
        note = f"Register your interest in {t['name']}." if t["name"] == "BRMO Nexus Portable" else f"{t['name']} is not yet available for purchase."
        form = waitlist(t["subject"], t["cta"], note) if with_forms else \
               f'<a class="btn primary" href="brmo-nexus.html#waitlist">{t["cta"]}</a>'
        flagship = " tier--apex" if i == len(TIERS) - 1 else ""
        out.append(f"""<article class="card tier{flagship}">
<p class="card-tag tier-status">{t['status']}</p>
<h3 class="tier-name">{t['name']}</h3>
<p class="tier-tag">{t['tag']}</p>
<p class="price">{t['price']} <span>{t['unit']}</span></p>
<p class="tier-desc">{t['desc']}</p>
<ul class="feats">{feats}</ul>
<p class="tier-delivery">Delivery: {t['delivery']}</p>
<div class="tier-cta">{form}</div>
</article>""")
    out.append("</div>")
    return "\n".join(out)

COMPARE = """<div class="table-wrap"><table class="compare">
<caption>BRMO Nexus editions compared. Apex features marked “planned” are in development and are not available today; purchase opens only when an edition is ready for delivery.</caption>
<colgroup><col class="col-cap"><col class="col-tier"><col class="col-tier"><col class="col-tier"></colgroup>
<thead><tr><th scope="col">Capability</th><th scope="col">BRMO Nexus<br>$99</th><th scope="col">BRMO Nexus Portable<br>$179.99</th><th scope="col">BRMO Nexus Apex<br>$300</th></tr></thead>
<tbody>
<tr><th scope="row">Status</th><td>Early access</td><td>Available</td><td>In Development</td></tr>
<tr><th scope="row">Delivery</th><td>Digital download</td><td>Physical USB device</td><td>Digital download</td></tr>
<tr><th scope="row">Compression workbench (GUI, adaptive codecs, benchmarking)</th><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">SHA-256 integrity verification</th><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">Local-first / offline operation</th><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">Portable, installation-free execution</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span></td><td><span class="dash" aria-label="not included">—</span></td></tr>
<tr><th scope="row">Advanced native BRMO engine</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">BRMO-EVIE hybrid + neural prediction</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">pVRAM memory integration</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">Large-file streaming &amp; analytics</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
<tr><th scope="row">Commercial software licensing</th><td><span class="dash" aria-label="not included">—</span></td><td><span class="dash" aria-label="not included">—</span></td><td><span class="mark" aria-label="included">●</span> <span class="planned">planned</span></td></tr>
</tbody></table></div>"""

BENCH = """<section class="section alt" id="research-evidence"><p class="kicker">Research &amp; benchmark evidence</p>
<h2>Built on Measurable Research</h2>
<p class="wide">BRMO research results are measured on the full enwik9 corpus — 1,000,000,000 bytes of real-world text — with exact reconstruction verified by SHA-256. Two internally benchmarked configurations, stated plainly:</p>
<div class="grid">
<article class="card"><p class="card-tag">Combined research configuration · Dec 15, 2026</p>
<h3>1,000,000,000 → 222,466,402 bytes</h3>
<p><strong>77.75% lossless data reduction</strong> at approximately <strong>1.7797 bits per byte</strong>. Structural-dictionary front end with the Apex90 mixed3+match engine; decompression restored the corpus exactly, SHA-256 verified, and a second run produced a byte-identical archive.</p></article>
<article class="card"><p class="card-tag">Apex90 engine baseline · Dec 13, 2026</p>
<h3>1,000,000,000 → 244,488,257 bytes</h3>
<p><strong>75.55% lossless data reduction</strong> at <strong>1.9559 bits per byte</strong>, SHA-256 verified, reproducing the documented baseline exactly. Full record in the public benchmark repository.</p>
<p><a class="text-link" href="https://github.com/anthonyrenecastro-create/BMRO-Flash-Neural/blob/main/BENCHMARK_FULL_ENWIK9_2026-12-13.md">Verified benchmark documentation →</a></p></article>
</div>
<p class="note">These results represent specific research-engine configurations on a specific benchmark corpus. They are not a guaranteed compression rate for all files or all BRMO Nexus editions, and they are not a claim of a world record, universal superiority, independent certification, or competition victory.</p>
</section>"""

# ---------------- pages ----------------
index_body = f"""<section class="hero">
<canvas id="flow" aria-hidden="true"></canvas>
<div class="hero-inner">
<p class="kicker">Axiom Zeta Innovations LLC · Texas</p>
<h1>Intelligence. Efficiency. Sovereignty.</h1>
<p class="lede">Engineering the next generation of data compression, memory optimization and sovereign artificial intelligence.</p>
<p class="wide" style="margin:0 auto">Axiom Zeta Innovations develops computational technologies designed to reduce resource consumption, preserve information integrity and expand access to advanced computing.</p>
<p class="cta-row"><a class="btn primary" href="brmo-nexus.html">Explore BRMO Nexus</a><a class="btn" href="technology.html">Discover Our Technology</a><a class="btn" href="evie.html">Explore EVIE — Coming Soon</a></p>
<p class="tagline">{BRAND}</p>
</div>
</section>
<section class="section" id="brmo"><p class="kicker">Immediate commercial priority</p>
<h2>The BRMO Nexus product family</h2>
<p class="wide">Intelligent, local-first compression — from a foundational digital workbench to a flagship edition integrating neural prediction and advanced memory technology. Availability is labeled honestly: join early access or a waitlist today; purchase opens only when an edition is ready for delivery.</p>
{tier_cards()}
{COMPARE}
<p><a class="text-link" href="brmo-nexus.html">Full product details and waitlists →</a></p>
</section>
{BENCH}
<section class="section" id="evie"><p class="kicker">Artificial intelligence division</p>
<h2>Meet E.V.I.E.</h2>
<p class="wide"><strong>Evolutionary Versatile Intelligence Engine.</strong> The future of intelligence should belong to its users. EVIE is Axiom Zeta Innovations' evolving family of artificial intelligence architectures focused on computational efficiency, adaptive intelligence, persistent memory and sovereign local-first operation.</p>
<p><span class="status">Coming Soon — In Active Research and Development</span></p>
<div class="grid">
<article class="card"><p class="card-tag">Upcoming</p><h3>EVIE-CE</h3><p>Contextual prediction, neural compression and lightweight intelligence.</p></article>
<article class="card"><p class="card-tag">Upcoming</p><h3>EVIE AZ-LLM</h3><p>Next-generation language model architecture under development.</p></article>
<article class="card"><p class="card-tag">Upcoming</p><h3>EVIE Atlantean</h3><p>Exploratory hybrid intelligence architectures integrating adaptive computation, memory and recursive mechanisms.</p></article>
<article class="card"><p class="card-tag">Upcoming</p><h3>EVIE Sovereign Intelligence</h3><p>Local-first artificial intelligence designed around user autonomy, privacy and computational independence.</p></article>
</div>
<p><a class="btn" href="evie.html">Explore EVIE — Coming Soon</a></p>
</section>
<section class="section alt"><p class="kicker">Advanced memory &amp; information science</p>
<h2>pVRAM and BRMO: doing more with less</h2>
<p class="wide">Efficient information representation, adaptive compression, memory optimization, persistent computational state and state reconstruction — the foundation for future enterprise integrations, licensing, edge computing and advanced AI infrastructure. Implemented capabilities and experimental objectives are distinguished throughout.</p>
<p><a class="btn" href="technology.html">Discover Our Technology</a></p>
</section>
<section class="section"><p class="kicker">Propulsion &amp; advanced engineering</p>
<h2>Beyond Conventional Engineering</h2>
<p class="wide">Aeon Dawn Ascendant and Axiom Zeta's exploratory work in advanced propulsion, energy systems, computational physics and materials science — a long-term research division, labeled by actual research maturity.</p>
<p class="cta-row"><a class="btn" href="propulsion.html">Propulsion research</a><a class="btn" href="https://axiomzeta-innovations.com/">Scientific Research Portal</a></p>
</section>
<section class="section alt"><p class="kicker">Enterprise &amp; licensing</p>
<h2>Build with Axiom Zeta technology</h2>
<p class="wide">BRMO technology licensing, enterprise data optimization, embedded compression architectures, pVRAM research integration, resource-constrained and edge AI infrastructure, sovereign artificial intelligence, and strategic technology partnerships.</p>
<p><a class="btn primary" href="enterprise.html">Discuss a Partnership</a></p>
</section>
<section class="section"><p class="kicker">From research to market</p>
<h2>Advanced technology. Independent innovation. Human sovereignty.</h2>
<p class="wide">Axiom Zeta Innovations is building technologies that aim to make advanced computing more efficient, accessible and independent. Our commercial products support continued scientific research, responsible innovation and the development of next-generation computational systems. We are transitioning from developing technologies to bringing them to market — BRMO Nexus first.</p>
</section>
"""
page("index.html","Intelligence. Efficiency. Sovereignty.",
 "Axiom Zeta Innovations LLC — Texas technology company for information compression, computational efficiency, sovereign AI and advanced memory. BRMO Nexus product family; EVIE coming soon.",
 index_body)

brmo_body = f"""<section class="section"><p class="kicker">Product family</p>
<h1 class="page-title">BRMO Nexus</h1>
<p class="wide">Intelligent compression with complete control: local-first architecture, adaptive codec selection, reversible dictionary transformation, and SHA-256 integrity verification on every archive. Three editions, honestly labeled — early access and waitlists are open now; purchase buttons connect only when an edition is ready for delivery.</p>
{tier_cards(with_forms=True)}
{COMPARE}
</section>
{BENCH}
<section class="section" id="waitlist"><p class="kicker">Early access &amp; waitlists</p>
<h2>Be first when BRMO Nexus ships</h2>
<p class="wide">Use the form on any edition above, or write to us directly. Joining a waitlist reserves nothing and charges nothing — it tells us which edition to build for you first.</p>
<p class="cta-row"><a class="btn primary" href="mailto:{EMAIL}?subject=BRMO%20Nexus%20—%20Early%20Access">Email {EMAIL}</a><a class="btn" href="enterprise.html">Enterprise &amp; licensing</a></p>
<p class="note">Delivery, licensing, download management and support infrastructure are in preparation for launch. See our <a href="privacy.html">Privacy Policy</a>, <a href="terms.html">Terms of Service</a> and <a href="refund.html">Refund Policy</a> for pre-launch terms.</p>
</section>
"""
page("brmo-nexus.html","BRMO Nexus — Intelligent Compression",
 "BRMO Nexus product family: $99 digital workbench, $179.99 Portable USB edition, $300 Apex flagship in development. Early access and waitlists open.",
 brmo_body)

evie_body = f"""<section class="section"><p class="kicker">Artificial intelligence division</p>
<h1 class="page-title">Meet E.V.I.E.</h1>
<p class="wide"><strong>Evolutionary Versatile Intelligence Engine.</strong> The future of intelligence should belong to its users.</p>
<p class="wide">EVIE is Axiom Zeta Innovations' evolving family of artificial intelligence architectures focused on computational efficiency, adaptive intelligence, persistent memory and sovereign local-first operation — intelligence that runs where its owner decides, under its owner's rules.</p>
<p><span class="status">Coming Soon — In Active Research and Development</span></p>
<div class="grid">
<article class="card"><p class="card-tag">Research initiative</p><h3>EVIE-CE</h3><p>Contextual prediction, neural compression and lightweight intelligence — small models that earn their place by doing measurable work.</p></article>
<article class="card"><p class="card-tag">Research initiative</p><h3>EVIE AZ-LLM</h3><p>Next-generation language model architecture under development, built and evaluated milestone by milestone against controls.</p></article>
<article class="card"><p class="card-tag">Research initiative</p><h3>EVIE Atlantean</h3><p>Exploratory hybrid intelligence architectures integrating adaptive computation, memory and recursive mechanisms.</p></article>
<article class="card"><p class="card-tag">Research initiative</p><h3>EVIE Sovereign Intelligence</h3><p>Local-first artificial intelligence designed around user autonomy, privacy and computational independence.</p></article>
</div>
<p class="note">These architectures are in active research and development. They are not all trained, commercially available, or independently validated, and nothing on this page should be read as claiming otherwise.</p>
</section>
<section class="section alt"><p class="kicker">Early interest</p>
<h2>Be notified as EVIE develops</h2>
{waitlist("EVIE — Early Interest", "Register Early Interest", "EVIE is coming soon and not yet available.")}
</section>
"""
page("evie.html","Meet E.V.I.E. — Coming Soon",
 "E.V.I.E. (Evolutionary Versatile Intelligence Engine): sovereign, local-first AI architectures in active research and development. Coming soon.",
 evie_body)

tech_body = f"""<section class="section"><p class="kicker">Technology</p>
<h1 class="page-title">Advanced Memory &amp; Information Science</h1>
<p class="wide">Two connected research lines underpin the BRMO Nexus family and the EVIE program: <strong>BRMO</strong>, for intelligent compression and information optimization, and <strong>pVRAM</strong>, for advanced memory architecture. In accessible terms, the objectives are:</p>
<div class="grid">
<article class="card"><h3>Efficient information representation</h3><p>Store and move the same information in fewer bytes, without losing any of it.</p></article>
<article class="card"><h3>Adaptive compression</h3><p>Codecs and dictionaries that adapt to the structure of your data instead of treating every file alike.</p></article>
<article class="card"><h3>Memory optimization</h3><p>Treat memory as an intelligently managed resource — allocation, eviction and reconstruction decided by measurement.</p></article>
<article class="card"><h3>Persistent computational state</h3><p>State that survives interruption and can be reconstructed exactly, verified rather than assumed.</p></article>
<article class="card"><h3>Resource-aware intelligence</h3><p>AI components sized to the hardware they run on, including constrained and edge environments.</p></article>
<article class="card"><h3>Neural + conventional cooperation</h3><p>Neural prediction where it measurably helps, conventional statistical coding where it doesn't — each earning its place.</p></article>
</div>
</section>
<section class="section alt"><p class="kicker">Implemented vs. experimental</p>
<h2>What exists, and what is research</h2>
<div class="table-wrap"><table>
<caption>Capability maturity, stated plainly.</caption>
<thead><tr><th scope="col">Capability</th><th scope="col">Status</th></tr></thead>
<tbody>
<tr><th scope="row">Lossless compression engine (Apex90 mixed3+match)</th><td>Implemented — full enwik9 benchmark verified, SHA-256 exact reconstruction</td></tr>
<tr><th scope="row">Structural-dictionary combined configuration</th><td>Implemented as research engine — full enwik9 result verified Dec 15, 2026</td></tr>
<tr><th scope="row">BRMO Nexus workbench (GUI, benchmarking, integrity testing)</th><td>Early access — productization in progress</td></tr>
<tr><th scope="row">pVRAM memory management</th><td>Experimental prototype — benchmarked against conventional baselines; promoted only where it demonstrably wins</td></tr>
<tr><th scope="row">Neural prediction / BRMO-EVIE hybrid</th><td>Active research — planned for BRMO Nexus Apex</td></tr>
<tr><th scope="row">Enterprise / embedded / edge integration</th><td>Future opportunity — see Enterprise</td></tr>
</tbody></table></div>
<p class="wide">These technologies are the foundation for future enterprise integrations, licensing opportunities, edge computing and advanced AI infrastructure. Extensive scientific frameworks and experimental documentation live on the <a class="text-link" href="https://axiomzeta-innovations.com/">Scientific Research Portal</a>.</p>
</section>
{BENCH}
"""
page("technology.html","Technology — pVRAM & BRMO",
 "pVRAM advanced memory architecture and BRMO intelligent compression: objectives, implemented capabilities and experimental research, distinguished honestly.",
 tech_body)

prop_body = """<section class="section"><p class="kicker">Propulsion &amp; advanced engineering</p>
<h1 class="page-title">Beyond Conventional Engineering</h1>
<p class="wide">Propulsion is a major long-term research division of Axiom Zeta Innovations. <strong>Aeon Dawn Ascendant</strong> is our exploratory program in advanced propulsion, energy systems, computational physics and materials science — theoretical architectures, numerical experiments and conceptual spacecraft designs, each labeled according to its actual research maturity.</p>
<p class="note">Nothing in this division is commercially available or physically validated. Conceptual propulsion technologies are presented as research, never as products or proven capabilities. Our immediate commercial focus is BRMO Nexus.</p>
<div class="grid">
<article class="card"><p class="card-tag">Exploratory research</p><h3>Aeon Dawn Ascendant</h3><p>Phase-explorer site for the Aeon Dawn Ascendant propulsion architecture document. Targets are hypotheses, not promises.</p><p><a class="text-link" href="https://aeon-dawn-ascendant-propulsion.vercel.app/">Aeon Dawn Ascendant →</a></p></article>
<article class="card"><p class="card-tag">Research portal</p><h3>Physics &amp; Advanced Engineering</h3><p>The physics and advanced-engineering division of the Axiom Zeta Research portal, with maturity classifications per line of work.</p><p><a class="text-link" href="https://axiomzeta-innovations.com/physics-engineering/">Physics and Advanced Engineering →</a></p></article>
<article class="card"><p class="card-tag">Research portal</p><h3>Scientific Research Portal</h3><p>Foundations, evidence and experimental documentation across nine research divisions.</p><p><a class="text-link" href="https://axiomzeta-innovations.com/">Axiom Zeta Research →</a></p></article>
</div>
</section>
"""
page("propulsion.html","Beyond Conventional Engineering — Propulsion Research",
 "Aeon Dawn Ascendant and Axiom Zeta exploratory propulsion, energy and computational-physics research, labeled by actual maturity.",
 prop_body)

ent_body = f"""<section class="section"><p class="kicker">Enterprise &amp; licensing</p>
<h1 class="page-title">Discuss a Partnership</h1>
<p class="wide">Axiom Zeta Innovations is product-focused: BRMO Nexus is the immediate commercial priority, and enterprise engagement builds on that technology base. We welcome inquiries involving:</p>
<div class="grid">
<article class="card"><h3>BRMO technology licensing</h3><p>License intelligent compression technology for integration into your products and infrastructure.</p></article>
<article class="card"><h3>Enterprise data optimization</h3><p>Reduce storage and transfer costs with measured, integrity-verified compression.</p></article>
<article class="card"><h3>Embedded compression architectures</h3><p>Compression designed for constrained devices and embedded environments.</p></article>
<article class="card"><h3>pVRAM research integration</h3><p>Joint exploration of advanced memory architecture for your workloads.</p></article>
<article class="card"><h3>Resource-constrained &amp; edge AI</h3><p>Intelligence sized for edge hardware, offline operation and local-first deployment.</p></article>
<article class="card"><h3>Sovereign artificial intelligence</h3><p>AI under your control — your hardware, your data, your governance.</p></article>
<article class="card"><h3>Strategic technology partnerships</h3><p>Joint development, validation and peer review with a company that develops its own technologies.</p></article>
</div>
</section>
<section class="section alt"><p class="kicker">Inquiry</p>
<h2>Start the conversation</h2>
<form id="contact-form" novalidate>
<label>Name<input type="text" name="name" autocomplete="name" required></label>
<label>Organization<input type="text" name="org" autocomplete="organization"></label>
<label>Inquiry type<select name="type">
<option>BRMO technology licensing</option><option>Enterprise data optimization</option>
<option>Embedded compression</option><option>pVRAM research integration</option>
<option>Edge / sovereign AI</option><option>Strategic partnership</option><option>Other</option>
</select></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn primary" type="submit">Discuss a Partnership</button>
<p class="form-note">Submitting opens your email client addressed to {EMAIL}.</p>
</form>
</section>
"""
page("enterprise.html","Enterprise & Licensing",
 "BRMO licensing, enterprise data optimization, embedded compression, pVRAM integration, edge and sovereign AI partnerships with Axiom Zeta Innovations.",
 ent_body)

research_body = """<section class="section"><p class="kicker">Research</p>
<h1 class="page-title">Scientific Research Portal</h1>
<p class="wide">Extensive scientific frameworks, theoretical research, publications and experimental documentation live on the dedicated Axiom Zeta Research portal — distinct from this corporate site, with maturity classifications distinguishing theory, implementation, prototype, internal benchmark, independent reproduction and physical validation.</p>
<p class="cta-row"><a class="btn primary" href="https://axiomzeta-innovations.com/">Axiom Zeta Research</a><a class="btn" href="https://axiomzeta-innovations.com/physics-engineering/">Physics &amp; Advanced Engineering</a></p>
</section>
""" + BENCH
page("research.html","Research",
 "Axiom Zeta scientific research portal and verified BRMO benchmark evidence.",
 research_body)

about_body = f"""<section class="section"><p class="kicker">About</p>
<h1 class="page-title">From Research to Market</h1>
<p class="wide">Axiom Zeta Innovations LLC is a Texas-based technology company specializing in information compression, computational efficiency, sovereign artificial intelligence, advanced memory architectures and exploratory propulsion research.</p>
<p class="wide">After an intensive period of independent research and development, the company is transitioning toward commercial technology deployment. <strong>BRMO Nexus</strong> is the immediate commercial focus. <strong>EVIE</strong> is the emerging artificial intelligence product family. Advanced propulsion and scientific research represent the longer-term technological vision.</p>
<p class="wide">{BRAND} Axiom Zeta Innovations is building technologies that aim to make advanced computing more efficient, accessible and independent. Our commercial products support continued scientific research, responsible innovation and the development of next-generation computational systems.</p>
<div class="grid">
<article class="card"><p class="card-tag">Commercial priority</p><h3>BRMO Nexus</h3><p>Intelligent, local-first compression for individuals, developers, professionals and enterprise.</p><p><a class="text-link" href="brmo-nexus.html">Explore BRMO Nexus →</a></p></article>
<article class="card"><p class="card-tag">Coming soon</p><h3>EVIE</h3><p>Sovereign, local-first artificial intelligence architectures in active research and development.</p><p><a class="text-link" href="evie.html">Meet E.V.I.E. →</a></p></article>
<article class="card"><p class="card-tag">Long-term vision</p><h3>Research &amp; propulsion</h3><p>Foundational science and exploratory advanced engineering, labeled by maturity.</p><p><a class="text-link" href="research.html">Research →</a> · <a class="text-link" href="propulsion.html">Propulsion →</a></p></article>
</div>
</section>
"""
page("about.html","About Axiom Zeta Innovations",
 "Texas-based technology company transitioning from independent R&D to commercial deployment: BRMO Nexus, EVIE, advanced memory and exploratory propulsion.",
 about_body)

contact_body = f"""<section class="section"><p class="kicker">Contact</p>
<h1 class="page-title">Contact Axiom Zeta Innovations</h1>
<div class="contact-grid">
<div>
<p class="wide">For BRMO Nexus early access, EVIE early interest, enterprise licensing or partnerships:</p>
<p><a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a class="text-link" href="tel:+13615167418">+1 (361) 516-7418</a></p>
<p class="muted">Axiom Zeta Innovations LLC · Texas, United States</p>
</div>
<form id="contact-form" novalidate>
<label>Name<input type="text" name="name" autocomplete="name" required></label>
<label>Organization<input type="text" name="org" autocomplete="organization"></label>
<label>Inquiry type<select name="type">
<option>BRMO Nexus early access</option><option>EVIE early interest</option>
<option>Enterprise &amp; licensing</option><option>Partnership</option>
<option>Press</option><option>Other</option>
</select></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn primary" type="submit">Send inquiry</button>
<p class="form-note">Submitting opens your email client addressed to {EMAIL}.</p>
</form>
</div>
</section>
"""
page("contact.html","Contact",
 "Contact Axiom Zeta Innovations LLC, Texas — BRMO Nexus, EVIE, enterprise licensing and partnerships.",
 contact_body)

def policy(fname, title, paras):
    body = f'<section class="section"><p class="kicker">Policies</p><h1 class="page-title">{title}</h1>\n' + \
        "\n".join(f'<p class="wide">{p}</p>' for p in paras) + "</section>"
    page(fname, title, f"{title} — Axiom Zeta Innovations LLC.", body)

policy("privacy.html","Privacy Policy",[
 "Axiom Zeta Innovations LLC (Texas, United States) operates this website. This policy describes what information the site collects in its current pre-launch form and how it is used.",
 "<strong>Waitlist and inquiry forms.</strong> Forms on this site compose an email in your own email client addressed to us; the site itself does not store form submissions. If you send that email, we receive the name, email address and message you chose to include, and we use them only to respond and to notify you about the product or topic you asked about.",
 "<strong>No sale of personal information.</strong> We do not sell personal information. We do not use advertising trackers on this site.",
 "<strong>Product telemetry.</strong> BRMO Nexus is designed as local-first software. Any future telemetry, account, licensing or download systems will be described in an updated version of this policy before they are enabled, with opt-in where required.",
 f"<strong>Contact.</strong> Questions about this policy: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. Last updated December 15, 2026. This policy will be revised before commercial launch and payment processing begin."])

policy("terms.html","Terms of Service",[
 "These terms govern use of this website, operated by Axiom Zeta Innovations LLC (Texas, United States).",
 "<strong>Pre-launch status.</strong> BRMO Nexus editions and the EVIE product family are in early access or in development as labeled on this site. Joining a waitlist or registering interest does not create a purchase contract, reserve a product, or guarantee availability, features, pricing or delivery dates.",
 "<strong>Research claims.</strong> Benchmark figures on this site describe specific research-engine configurations on specific corpora and are not guarantees of performance on other data or in shipping products.",
 "<strong>Intellectual property.</strong> Site content and the technologies described are the property of Axiom Zeta Innovations LLC except where a public license states otherwise. Commercial licensing terms will accompany products at launch.",
 f"<strong>Contact.</strong> <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. Last updated December 15, 2026. Full commercial terms will be published before sales begin."])

policy("refund.html","Refund Policy",[
 "No Axiom Zeta Innovations product is currently offered for purchase on this website, and no payment is collected through waitlist or interest forms — so there is presently nothing to refund.",
 "Before any product is sold, a complete refund policy covering digital downloads, physical products (including BRMO Nexus Portable), licensing and support will be published here and presented at checkout.",
 f"Questions: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. Last updated December 15, 2026."])

page("404.html","Page Not Found","The requested page could not be found.",
 """<section class="section"><p class="kicker">404</p><h1 class="page-title">Page not found</h1>
<p class="wide">The page you requested does not exist. Start from the homepage or explore BRMO Nexus.</p>
<p class="cta-row"><a class="btn primary" href="index.html">Home</a><a class="btn" href="brmo-nexus.html">Explore BRMO Nexus</a></p></section>""",
 current="index.html")

urls = ["","brmo-nexus.html","evie.html","technology.html","propulsion.html",
        "enterprise.html","research.html","about.html","contact.html",
        "privacy.html","terms.html","refund.html"]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
  "".join(f"<url><loc>https://www.axiomzetainnovations.com/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sitemap)
print("sitemap.xml", len(sitemap))
