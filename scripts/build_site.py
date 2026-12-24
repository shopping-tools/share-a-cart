#!/usr/bin/env python3
"""Static site generator for CartShare (shopping-tools/share-a-cart).

Generates:
- docs/index.html
- docs/categories/<slug>.html (10 category hubs)
- docs/stores/<slug>.html (dedicated retailer/platform guides)
- docs/sitemap.xml
- docs/robots.txt
- docs/llms.txt and root llms.txt
- docs/llms-full.txt
"""

from __future__ import annotations

import html
import json
import pathlib
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "stores.json"
DOCS = ROOT / "docs"

GSC_META_CONTENT = "HqgfQrEQATXaycciOAu8GzuJP8BSRHtaR1JrgBtnApU"

STORE_SVG_MAP = {
    "adidas": "adidas.svg",
    "ali": "aliexpress.svg",
    "amazon": "amazon.svg",
    "apple": "apple.svg",
    "bestbuy": "bestbuy.svg",
    "bhphotovideo": "bhphoto.svg",
    "ebay": "ebay.svg",
    "ikea": "ikea.svg",
    "nike": "nike.svg",
    "target": "target.svg",
    "walmart": "walmart.svg",
}

CATEGORY_USE_CASES: dict[str, list[str]] = {
    "grocery-and-delivery": [
        "Sending a weekly household grocery cart to a partner or roommate before checkout",
        "Preparing a shared group meal or office pantry restock for someone else to pay",
        "Helping parents or relatives load exact brands and quantities into their own delivery account",
        "Saving recurring grocery orders in local history so you can reload staples later",
    ],
    "general-retail-and-marketplaces": [
        "Sending a multi-item gift or household order to a family member without sharing your login",
        "Sharing a curated product bundle or starter kit with friends, readers, or teammates",
        "Building an office or event supply basket and handing it to procurement for checkout",
        "Moving items between two browser profiles or accounts on the same store",
    ],
    "electronics-and-tech": [
        "Sharing a complete PC build, camera kit, or studio setup with exact SKUs and quantities",
        "Submitting hardware and component carts to an IT buyer or finance manager for purchase",
        "Sending a tested bill of materials for robotics, 3D printing, or electronics projects",
        "Letting a client review and buy recommended gear directly in their own store account",
    ],
    "fashion-and-apparel": [
        "Sending exact sizes, colors, and outfits to a partner or family member before buying",
        "Sharing stylist recommendations or capsule wardrobe picks as a ready-to-load bag",
        "Coordinating team uniforms, event attire, or group apparel orders in one link",
        "Comparing outfit combinations across devices without manually re-adding every item",
    ],
    "home-furniture-and-hardware": [
        "Sharing a room renovation or apartment furnishing list with exact dimensions and quantities",
        "Sending a contractor materials list to a homeowner or project manager for approval",
        "Coordinating kitchen, bath, or workshop hardware orders across a team",
        "Archiving project parts lists in local cart history for repeat jobs",
    ],
    "office-school-and-business": [
        "Preparing classroom, lab, or office supply carts for an administrator to approve and order",
        "Sharing bulk packaging, print, or promotional orders with teammates for review",
        "Reusing recurring monthly supply baskets without rebuilding the order from scratch",
        "Keeping procurement on the company billing account while staff select exact items",
    ],
    "beauty-and-health": [
        "Sharing a skincare routine, makeup kit, or shade selection with exact product variants",
        "Sending a pharmacy or household essentials basket for a family member to order",
        "Curating gift bundles so recipients can adjust shades or quantities in their own bag",
        "Reordering monthly personal care staples from saved cart history",
    ],
    "sports-and-outdoors": [
        "Sharing a camping, hiking, or travel packing list as a ready-to-buy cart",
        "Sending team gear and sizing selections to a coach, parent, or club treasurer",
        "Coordinating group trip equipment so nobody buys duplicate items",
        "Saving seasonal gear setups for future trips or new team members",
    ],
    "hobby-books-pets-and-music": [
        "Sharing a classroom reading list, art supply kit, or craft project cart in one link",
        "Sending a pet food and supplies basket to a partner or pet sitter",
        "Sharing a studio recording bundle, instrument rig, or deck list with exact SKUs",
        "Handing a birthday or party supply cart to another organizer for checkout",
    ],
    "ecommerce-platforms": [
        "Sharing carts on independent direct-to-consumer brands running on this platform",
        "Sending curated client or team orders on niche stores that do not offer native cart links",
        "Reviewing multi-item B2B or wholesale baskets before checkout without sharing credentials",
        "Saving custom storefront carts in local browser history for quick reordering",
    ],
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def cws_utm(base_url: str, source: str, medium: str, content: str | None = None) -> str:
    params = f"utm_source={source}&utm_medium={medium}&utm_campaign=share-a-cart"
    if content:
        params += f"&utm_content={content}"
    sep = "&" if "?" in base_url else "?"
    return f"{base_url}{sep}{params}"


def json_ld(obj: Any) -> str:
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    raw = raw.replace("</", "<\\/")
    return f'<script type="application/ld+json">{raw}</script>'


def render_header(prefix: str, cws_url: str, repo_url: str) -> str:
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-lines"><span>CartShare</span><span class="brand-sub">Directory</span></span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="{prefix}index.html#how-it-works">How it works</a>
      <a href="{prefix}index.html#stores">Supported stores</a>
      <a href="{prefix}index.html#comparison">Compare</a>
      <a href="{prefix}index.html#faq">FAQ</a>
      <a href="{esc(repo_url)}" target="_blank" rel="noopener">GitHub</a>
      <a class="btn btn--primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
    </nav>
  </div>
</header>"""


def render_footer(prefix: str, data: dict[str, Any], cws_url: str) -> str:
    return f"""<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      CartShare v{esc(data['extensionVersion'])} store directory. Updated {esc(data['lastUpdated'])}.
    </div>
    <div class="footer-links">
      <a href="{esc(cws_url)}" target="_blank" rel="noopener">Chrome Web Store</a>
      <a href="{esc(data['repoUrl'])}" target="_blank" rel="noopener">GitHub Repository</a>
      <a href="{prefix}llms.txt">llms.txt</a>
      <a href="{prefix}sitemap.xml">Sitemap</a>
      <a href="{esc(data['privacyPolicyUrl'])}" target="_blank" rel="noopener">Privacy Policy</a>
    </div>
  </div>
</footer>"""


def render_page(
    *,
    title: str,
    description: str,
    canonical: str,
    prefix: str,
    body_html: str,
    schemas: list[dict[str, Any]],
    data: dict[str, Any],
    cws_url: str,
    include_gsc: bool = False,
) -> str:
    og_image = f"{data['siteBaseUrl']}/assets/screenshots/screenshot-1-instant-share.png"
    gsc_tag = (
        f'  <meta name="google-site-verification" content="{GSC_META_CONTENT}" />\n'
        if include_gsc
        else ""
    )
    schema_tags = "\n".join(f"  {json_ld(s)}" for s in schemas)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}" />
{gsc_tag}  <link rel="canonical" href="{esc(canonical)}" />
  <link rel="icon" type="image/png" href="{prefix}assets/sac-32.png" />
  <meta name="theme-color" content="#1e40af" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(description)}" />
  <meta property="og:url" content="{esc(canonical)}" />
  <meta property="og:image" content="{esc(og_image)}" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="800" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(description)}" />
  <meta name="twitter:image" content="{esc(og_image)}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Radio+Canada+Big:wght@400;700&family=Radio+Canada:wght@400;500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{prefix}assets/style.css" />
{schema_tags}
</head>
<body>
{render_header(prefix, cws_url, data['repoUrl'])}
<main>
{body_html}
</main>
{render_footer(prefix, data, cws_url)}
</body>
</html>
"""


def software_app_schema(data: dict[str, Any]) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": data["extensionFullName"],
        "alternateName": ["CartShare", "Share-A-Cart"],
        "applicationCategory": "BrowserApplication",
        "operatingSystem": "Chrome, Edge, Brave, Chromium",
        "softwareVersion": data["extensionVersion"],
        "url": f"{data['siteBaseUrl']}/",
        "downloadUrl": data["chromeWebStoreUrl"],
        "installUrl": data["chromeWebStoreUrl"],
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD",
        },
        "description": (
            f"Free Chrome extension to share shopping carts across {data['totalStores']}+ "
            "supported online stores, grocers, and ecommerce platforms in one click."
        ),
    }


def build_store_page(store: dict[str, Any], data: dict[str, Any], related: list[dict[str, Any]]) -> str:
    name = store["name"]
    domain = store["domain"]
    cat_name = store["categoryName"]
    cat_slug = store["category"]
    is_platform = store["isPlatform"]
    platform_adapter = store.get("platformAdapter", "")
    cws_url = cws_utm(data["chromeWebStoreUrl"], "github-pages", "store-page", store["slug"])
    canonical = f"{data['siteBaseUrl']}/stores/{store['slug']}.html"

    if is_platform:
        title = f"How to Share a {name} Store Cart in One Click | CartShare"
        description = (
            f"Share any {name} shopping cart in one click with CartShare. Create a 5-character cart code "
            f"and load every item into the recipient's browser without sharing passwords."
        )
        h1 = f"Share a {name} store cart"
        definition = (
            f"CartShare detects storefronts built on {name} ({domain}) and turns your active cart into a "
            f"5-character code and link. Recipients load every item into their own browser in one click."
        )
        store_noun = f"a {name} store"
    else:
        title = f"How to Share a {name} Cart in One Click | CartShare"
        description = (
            f"Send your full {name} ({domain}) shopping cart with one link using the free CartShare "
            f"Chrome extension. Preserves quantities, keeps existing cart items, and requires no password sharing."
        )
        h1 = f"Share a {name} cart"
        definition = (
            f"CartShare reads the items and quantities in your active {name} ({domain}) cart and turns them "
            f"into a 5-character code and short link. Anyone with CartShare loads the basket into their own "
            f"{name} account without sharing passwords."
        )
        store_noun = name

    use_cases = CATEGORY_USE_CASES.get(cat_slug, CATEGORY_USE_CASES["general-retail-and-marketplaces"])
    use_cases_html = "\n".join(f"          <li>{esc(item)}</li>" for item in use_cases)

    note_text = store.get("note", "")
    if not note_text and platform_adapter:
        note_text = (
            f"{name} runs on {platform_adapter}, which CartShare detects automatically in Chrome. "
            f"Add products to your {name} cart, generate a 5-character code, and send it to anyone to load "
            f"the exact items and quantities into their own session."
        )

    note_section = ""
    if note_text:
        note_section = f"""  <section class="sheet sheet--tight field" aria-labelledby="store-note-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="store-note-heading">{esc(name)} cart notes</h2>
        <p>{esc(note_text)}</p>
      </div>
    </div>
  </section>"""

    faqs = [
        {
            "q": f"Does {name} let you share a shopping cart directly?",
            "a": (
                f"Most shoppers on {name} cannot send a live, ready-to-checkout cart link natively without "
                f"copying product URLs one by one. CartShare adds one-click cart export and import directly "
                f"inside Chrome for {name} ({domain})."
            ),
        },
        {
            "q": f"Will receiving a shared {name} cart delete items already in my cart?",
            "a": (
                f"No. CartShare merges carts additively. Any items already sitting in your {name} cart stay "
                f"untouched, and the shared products are added alongside them."
            ),
        },
        {
            "q": f"Do I have to share my {name} password or payment details?",
            "a": (
                f"No. CartShare runs in your local browser session and only transfers product identifiers and "
                f"quantities. Each person stays signed in to their own {name} account and checks out with "
                f"their own payment method."
            ),
        },
        {
            "q": f"Is CartShare free to use on {name}?",
            "a": (
                f"Yes. CartShare is free to install from the Chrome Web Store with no account sign-up required "
                f"to create or receive cart links on {name} and {data['totalStores'] - 1} other supported retailers."
            ),
        },
    ]

    faq_html = "\n".join(
        f"""        <div class="faq-item">
          <h3>{esc(f['q'])}</h3>
          <p>{esc(f['a'])}</p>
        </div>"""
        for f in faqs
    )

    related_html = "\n".join(
        f"""        <a class="directory-link" href="{esc(r['slug'])}.html">
          <span class="dir-name">{esc(r['name'])}</span>
          <span class="dir-domain">{esc(r['domain'])}</span>
        </a>"""
        for r in related
    )

    body_html = f"""  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../index.html">Home</a>
      <span>/</span>
      <a href="../categories/{esc(cat_slug)}.html">{esc(cat_name)}</a>
      <span>/</span>
      <span aria-current="page">{esc(name)}</span>
    </nav>
  </div>

  <section class="hero-sheet">
    <div class="container hero-grid">
      <div class="hero-copy">
        <div class="hero-head-group">
          <h1>{esc(h1)}</h1>
          <p class="lead">{esc(definition)}</p>
          <div class="cta-row">
            <a class="btn btn--primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
            <a class="btn btn--secondary" href="../categories/{esc(cat_slug)}.html">More {esc(cat_name)} stores</a>
          </div>
        </div>
        <div class="hero-facts">
          <div class="fact-cell">
            <span class="fact-label">Store domain</span>
            <span class="fact-value">{esc(domain)}</span>
          </div>
          <div class="fact-cell">
            <span class="fact-label">Cart merge</span>
            <span class="fact-value">Additive</span>
          </div>
          <div class="fact-cell">
            <span class="fact-label">Extension price</span>
            <span class="fact-value">Free ($0)</span>
          </div>
        </div>
      </div>
      <div class="hero-slab">
        <div>
          <div class="slab-figure">5 chars</div>
          <p class="slab-caption">One compact cart code loads every item and quantity into {esc(name)} without sharing logins.</p>
        </div>
        <div class="slab-media">
          <img src="../assets/screenshots/screenshot-1-instant-share.png" alt="CartShare creating a shareable cart link in Chrome" width="1280" height="800" />
        </div>
      </div>
    </div>
  </section>

{note_section}

  <section class="sheet sheet--tight" aria-labelledby="send-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="send-heading">Send a {esc(name)} cart</h2>
        <p>Install CartShare in Chrome, Edge, or Brave, then package your active basket in three steps.</p>
      </div>
      <div class="grid-3">
        <div class="well">
          <span class="well-num">01</span>
          <h3>Fill your {esc(name)} cart</h3>
          <p>Open {esc(domain)} in a regular browser window, add the items you want to share, and pick the exact sizes and quantities.</p>
        </div>
        <div class="well">
          <span class="well-num">02</span>
          <h3>Create a cart code</h3>
          <p>Click the CartShare icon in the toolbar or the on-page Share Cart button and choose Create Cart ID.</p>
        </div>
        <div class="well">
          <span class="well-num">03</span>
          <h3>Send the link</h3>
          <p>Copy the 5-character cart code or short link and paste it into Slack, WhatsApp, SMS, or email.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight sheet--paper-2" aria-labelledby="receive-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="receive-heading">Receive a {esc(name)} cart</h2>
        <p>Loading a shared cart never clears existing items already sitting in your {esc(name)} basket.</p>
      </div>
      <div class="grid-3">
        <div class="well">
          <span class="well-num">01</span>
          <h3>Open CartShare</h3>
          <p>Install the free CartShare extension from the Chrome Web Store, click its toolbar icon, and choose Receive Cart.</p>
        </div>
        <div class="well">
          <span class="well-num">02</span>
          <h3>Enter the cart code</h3>
          <p>Paste the 5-character code from the sender or open their short link directly, then select Get Cart.</p>
        </div>
        <div class="well">
          <span class="well-num">03</span>
          <h3>Review and check out</h3>
          <p>CartShare adds every item to your {esc(name)} cart and opens the cart page so you can check out on your own account.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight" aria-labelledby="use-cases-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="use-cases-heading">When people share {esc(name)} carts</h2>
        <p>CartShare works in regular browser windows and keeps local cart history for repeat orders on {esc(store_noun)}.</p>
      </div>
      <ul class="list-clean">
{use_cases_html}
      </ul>
    </div>
  </section>

  <section class="sheet sheet--tight sheet--paper-2" aria-labelledby="faq-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="faq-heading">{esc(name)} cart sharing FAQ</h2>
        <p>Answers about additive cart merging, account privacy, and pricing on {esc(domain)}.</p>
      </div>
      <div class="faq-list">
{faq_html}
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight" aria-labelledby="related-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="related-heading">More {esc(cat_name)} stores</h2>
        <p>Explore other retailers in {esc(cat_name)} supported by CartShare.</p>
      </div>
      <div class="directory-grid">
{related_html}
      </div>
    </div>
  </section>"""

    schemas = [
        software_app_schema(data),
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{data['siteBaseUrl']}/"},
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": cat_name,
                    "item": f"{data['siteBaseUrl']}/categories/{cat_slug}.html",
                },
                {"@type": "ListItem", "position": 3, "name": name, "item": canonical},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "HowTo",
            "name": f"How to share a {name} shopping cart with CartShare",
            "description": description,
            "totalTime": "PT1M",
            "tool": [{"@type": "HowToTool", "name": "CartShare Chrome Extension"}],
            "step": [
                {
                    "@type": "HowToStep",
                    "name": f"Add items to your {name} cart",
                    "text": f"Open {domain} in Chrome and add the products and quantities you want to share.",
                },
                {
                    "@type": "HowToStep",
                    "name": "Create a Cart ID",
                    "text": "Click the CartShare extension icon or the on-page Share Cart button and select Create Cart ID.",
                },
                {
                    "@type": "HowToStep",
                    "name": "Send the 5-character code or link",
                    "text": f"Share the generated link or code. The recipient opens it in CartShare to load every item into their own {name} cart.",
                },
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                }
                for f in faqs
            ],
        },
    ]

    return render_page(
        title=title,
        description=description,
        canonical=canonical,
        prefix="../",
        body_html=body_html,
        schemas=schemas,
        data=data,
        cws_url=cws_url,
    )


def build_category_page(cat: dict[str, Any], stores: list[dict[str, Any]], data: dict[str, Any]) -> str:
    canonical = f"{data['siteBaseUrl']}/categories/{cat['slug']}.html"
    cws_url = cws_utm(data["chromeWebStoreUrl"], "github-pages", "category", cat["slug"])
    title = f"Share Shopping Carts on {cat['name']} Stores ({len(stores)} Supported) | CartShare"
    description = (
        f"Share shopping carts across {len(stores)} {cat['name'].lower()} stores in one click with "
        f"CartShare for Chrome. Browse step-by-step cart sharing guides for each retailer."
    )

    store_cards = "\n".join(
        f"""        <a class="directory-link" href="../stores/{esc(s['slug'])}.html">
          <span class="dir-name">{esc(s['name'])}</span>
          <span class="dir-domain">{esc(s['domain'])}</span>
        </a>"""
        for s in stores
    )

    other_cats = "\n".join(
        f"""        <a class="cat-link cat-link--paper" href="{esc(c['slug'])}.html">{esc(c['name'])} ({c['count']})</a>"""
        for c in data["categories"]
        if c["slug"] != cat["slug"]
    )

    body_html = f"""  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../index.html">Home</a>
      <span>/</span>
      <span aria-current="page">{esc(cat['name'])}</span>
    </nav>
  </div>

  <section class="hero-sheet">
    <div class="container hero-grid">
      <div class="hero-copy">
        <div class="hero-head-group">
          <h1>{esc(cat['name'])}</h1>
          <p class="lead">{esc(cat['description'])} Pick any retailer below for step-by-step instructions on creating and loading a shared cart.</p>
          <div class="cta-row">
            <a class="btn btn--primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
            <a class="btn btn--secondary" href="../index.html#stores">View all {data['totalStores']} stores</a>
          </div>
        </div>
      </div>
      <div class="hero-slab">
        <div>
          <div class="slab-figure">{len(stores)}</div>
          <p class="slab-caption">Supported {esc(cat['name'].lower())} retailers with one-click cart sharing in CartShare.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight" aria-labelledby="cat-stores-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="cat-stores-heading">All {esc(cat['name'])} guides</h2>
        <p>Every retailer below supports additive cart sharing with zero password sharing.</p>
      </div>
      <div class="directory-grid">
{store_cards}
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight sheet--paper-2" aria-labelledby="other-cats-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="other-cats-heading">Other store categories</h2>
        <p>Browse the remaining {data['totalStores'] - len(stores)} stores supported by CartShare.</p>
      </div>
      <div class="category-links">
{other_cats}
      </div>
    </div>
  </section>"""

    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": f"{cat['name']} stores supported by CartShare",
            "description": description,
            "url": canonical,
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{data['siteBaseUrl']}/"},
                {"@type": "ListItem", "position": 2, "name": cat["name"], "item": canonical},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{cat['name']} retailers supported by CartShare",
            "numberOfItems": len(stores),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": s["name"],
                    "url": f"{data['siteBaseUrl']}/stores/{s['slug']}.html",
                }
                for idx, s in enumerate(stores, 1)
            ],
        },
    ]

    return render_page(
        title=title,
        description=description,
        canonical=canonical,
        prefix="../",
        body_html=body_html,
        schemas=schemas,
        data=data,
        cws_url=cws_url,
    )


def build_home_page(data: dict[str, Any]) -> str:
    stores = data["stores"]
    cws_url = cws_utm(data["chromeWebStoreUrl"], "github-pages", "home")
    canonical = f"{data['siteBaseUrl']}/"

    title = f"CartShare: Share Shopping Carts in One Click Across {data['totalStores']}+ Stores"
    description = (
        f"Free Chrome extension to share shopping carts on Amazon, Walmart, Target, Instacart, "
        f"AliExpress, IKEA, Shopify, and {data['totalStores']}+ retailers. Create a 5-character cart code "
        f"in one click with zero password sharing."
    )

    featured_ids = [
        "amazon", "walmart", "target", "instacart", "ali", "bestbuy",
        "ebay", "apple", "ikea", "nike", "adidas", "bhphotovideo",
    ]
    store_by_id = {s["id"]: s for s in stores}
    featured_cards = []
    for fid in featured_ids:
        s = store_by_id.get(fid)
        if not s:
            continue
        svg = STORE_SVG_MAP.get(fid)
        img_tag = f'<img src="assets/stores/{esc(svg)}" alt="{esc(s["name"])} logo" loading="lazy" />' if svg else ""
        featured_cards.append(
            f"""        <a class="store-tile" href="stores/{esc(s['slug'])}.html">
          {img_tag}
          <div>
            <div class="store-name">{esc(s['name'])}</div>
            <div class="store-domain">{esc(s['domain'])}</div>
          </div>
        </a>"""
        )

    cat_links = "\n".join(
        f"""        <a class="cat-link" href="categories/{esc(c['slug'])}.html">{esc(c['name'])} ({c['count']})</a>"""
        for c in data["categories"]
    )

    cat_options = "\n".join(
        f"""          <option value="{esc(c['slug'])}">{esc(c['name'])} ({c['count']})</option>"""
        for c in data["categories"]
    )

    directory_links = "\n".join(
        f"""        <a class="directory-link" href="stores/{esc(s['slug'])}.html" data-name="{esc(s['name'].lower())}" data-domain="{esc(s['domain'].lower())}" data-cat="{esc(s['category'])}">
          <span class="dir-name">{esc(s['name'])}</span>
          <span class="dir-domain">{esc(s['domain'])}</span>
        </a>"""
        for s in stores
    )

    home_faqs = [
        {
            "q": "What is CartShare and how does it work?",
            "a": (
                f"CartShare is a free Chrome extension that reads the items and quantities in your active "
                f"shopping cart and turns them into a 5-character code and short link. Recipients open that "
                f"code with CartShare to add the same products into their own cart."
            ),
        },
        {
            "q": "Which online stores and grocers are supported?",
            "a": (
                f"CartShare supports {data['totalStores']} listed stores and platforms including Amazon, "
                f"Walmart, Target, Instacart, AliExpress, Best Buy, eBay, Apple Store, IKEA, Home Depot, "
                f"Costco, Sephora, and automatic support for Shopify, BigCommerce, PrestaShop, Squarespace, "
                f"Wix, and Magento storefronts."
            ),
        },
        {
            "q": "Does loading a shared cart replace my existing items?",
            "a": (
                "No. CartShare appends received items on top of whatever is already in your shopping cart, "
                "so existing items stay untouched."
            ),
        },
        {
            "q": "Does CartShare access passwords or credit cards?",
            "a": (
                "No. CartShare runs locally inside Chrome and only packages product identifiers and "
                "quantities. Each shopper checks out on their own store account."
            ),
        },
        {
            "q": "Can I save shared carts to reorder later?",
            "a": (
                "Yes. Local cart history stores sent and received carts inside the extension so you can "
                "label recurring grocery, office, or project orders and reload them later."
            ),
        },
        {
            "q": "Is CartShare free to install and use?",
            "a": (
                "Yes. CartShare is free on the Chrome Web Store with no sign-up required to create or "
                "receive cart codes."
            ),
        },
    ]

    faq_html = "\n".join(
        f"""        <div class="faq-item">
          <h3>{esc(f['q'])}</h3>
          <p>{esc(f['a'])}</p>
        </div>"""
        for f in home_faqs
    )

    body_html = f"""  <section class="hero-sheet">
    <div class="container hero-grid">
      <div class="hero-copy">
        <div class="hero-head-group">
          <h1>Share any cart in one click</h1>
          <p class="lead">Free Chrome extension that turns your active shopping cart into a 5-character code across {data['totalStores']}+ retailers and grocers.</p>
          <div class="cta-row">
            <a class="btn btn--primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
            <a class="btn btn--secondary" href="#stores">Browse {data['totalStores']} stores</a>
          </div>
        </div>
        <div class="hero-facts">
          <div class="fact-cell">
            <span class="fact-label">Price</span>
            <span class="fact-value">Free ($0)</span>
          </div>
          <div class="fact-cell">
            <span class="fact-label">Account sharing</span>
            <span class="fact-value">None</span>
          </div>
          <div class="fact-cell">
            <span class="fact-label">Cart merge</span>
            <span class="fact-value">Additive</span>
          </div>
        </div>
      </div>
      <div class="hero-slab">
        <div>
          <div class="slab-figure">{data['totalStores']}+</div>
          <p class="slab-caption">Supported online stores, grocers, and Shopify storefronts. Version {esc(data['extensionVersion'])}, updated {esc(data['lastUpdated'])}.</p>
        </div>
        <div class="slab-media">
          <img src="assets/screenshots/screenshot-1-instant-share.png" alt="CartShare one-click cart code generation in Chrome" width="1280" height="800" />
        </div>
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight sheet--paper-2" id="how-it-works" aria-labelledby="screens-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="screens-heading">How CartShare works in Chrome</h2>
        <p>Package a cart from your toolbar, side panel, or on-page button, then let anyone load every item additively without sharing logins.</p>
      </div>
      <div class="screens-grid">
        <figure class="screen-item">
          <img src="assets/screenshots/screenshot-1-instant-share.png" alt="Generating a 5-character cart code in CartShare" width="1280" height="800" loading="lazy" />
          <figcaption>Create a 5-character code and short link directly from your active retailer tab.</figcaption>
        </figure>
        <figure class="screen-item">
          <img src="assets/screenshots/screenshot-2-collaborate-receive.png" alt="Receiving and merging a shared shopping cart in CartShare" width="1280" height="800" loading="lazy" />
          <figcaption>Recipients load every product and quantity without losing items already in their basket.</figcaption>
        </figure>
        <figure class="screen-item">
          <img src="assets/screenshots/screenshot-3-inpage-shortcut.png" alt="Floating Share Cart button and Chrome side panel" width="1280" height="800" loading="lazy" />
          <figcaption>Optional floating Share Cart shortcut and Chrome side panel while browsing supported stores.</figcaption>
        </figure>
        <figure class="screen-item">
          <img src="assets/screenshots/screenshot-4-history-reorder.png" alt="Local history of sent and received shopping carts" width="1280" height="800" loading="lazy" />
          <figcaption>Local cart history lets you label baskets and reload recurring orders in one click.</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight" id="popular" aria-labelledby="popular-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="popular-heading">Popular supported stores</h2>
        <p>Open any retailer guide for store-specific notes such as Amazon Fresh cart selection or Walmart store location preferences.</p>
      </div>
      <div class="featured-stores">
{chr(10).join(featured_cards)}
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight field--mark" id="stores" aria-labelledby="stores-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="stores-heading">Find your store</h2>
        <p>Search all {data['totalStores']} supported stores and ecommerce platforms, or jump straight to a category hub.</p>
      </div>
      <div class="filter-bar">
        <input id="storeSearch" class="search-input" type="search" placeholder="Search {data['totalStores']} stores (Amazon, Walmart, IKEA, Shopify)..." aria-label="Search supported stores" />
        <select id="categoryFilter" class="category-select" aria-label="Filter by category">
          <option value="">All categories ({data['totalStores']})</option>
{cat_options}
        </select>
      </div>
      <div class="category-links" aria-label="Store categories">
{cat_links}
      </div>
      <p id="storeCountNote" class="count-note">Showing all {data['totalStores']} supported stores.</p>
    </div>
  </section>

  <section class="sheet sheet--tight" aria-label="Complete store index">
    <div class="container">
      <div id="storeDirectory" class="directory-grid">
{directory_links}
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight sheet--paper-2" id="comparison" aria-labelledby="compare-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="compare-heading">CartShare vs manual alternatives</h2>
        <p>Compare one-click cart transfer with pasting individual product links, sharing logins, or building wishlists.</p>
      </div>
      <table class="compare-table">
        <thead>
          <tr>
            <th>Method</th>
            <th>One-click load</th>
            <th>Quantities kept</th>
            <th>Store coverage</th>
            <th>No password sharing</th>
            <th>Keeps existing items</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>CartShare Chrome Extension</td>
            <td data-label="One-click load">Yes</td>
            <td data-label="Quantities kept">Yes</td>
            <td data-label="Store coverage">{data['totalStores']}+ stores and platforms</td>
            <td data-label="No password sharing">Yes</td>
            <td data-label="Keeps existing items">Yes (additive)</td>
          </tr>
          <tr>
            <td>Pasting product URLs</td>
            <td data-label="One-click load">No</td>
            <td data-label="Quantities kept">No</td>
            <td data-label="Store coverage">Manual per link</td>
            <td data-label="No password sharing">Yes</td>
            <td data-label="Keeps existing items">Yes</td>
          </tr>
          <tr>
            <td>Sharing account login</td>
            <td data-label="One-click load">Yes</td>
            <td data-label="Quantities kept">Yes</td>
            <td data-label="Store coverage">Per store login</td>
            <td data-label="No password sharing">No</td>
            <td data-label="Keeps existing items">No</td>
          </tr>
          <tr>
            <td>Retailer wishlists</td>
            <td data-label="One-click load">Varies</td>
            <td data-label="Quantities kept">Often no</td>
            <td data-label="Store coverage">Few stores</td>
            <td data-label="No password sharing">Yes</td>
            <td data-label="Keeps existing items">Varies</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="sheet sheet--tight" id="faq" aria-labelledby="faq-heading">
    <div class="container">
      <div class="section-head">
        <h2 id="faq-heading">Frequently asked questions</h2>
        <p>Direct answers on supported stores, additive cart merging, privacy, and local reorder history.</p>
      </div>
      <div class="faq-list">
{faq_html}
      </div>
    </div>
  </section>

  <section class="sheet sheet--tight field" aria-labelledby="install-heading">
    <div class="container close-grid">
      <div class="close-copy">
        <h2 id="install-heading">Install CartShare for Chrome</h2>
        <p>Free Manifest V3 extension with zero account sign-up. Send and receive shopping carts across {data['totalStores']}+ stores in one click.</p>
        <div class="cta-row">
          <a class="btn btn--primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
          <a class="btn btn--secondary" href="{esc(data['repoUrl'])}" target="_blank" rel="noopener">View on GitHub</a>
        </div>
      </div>
      <div>
        <img src="assets/screenshots/screenshot-5-stores-and-trust.png" alt="CartShare supported stores and privacy overview" width="1280" height="800" loading="lazy" />
      </div>
    </div>
  </section>

  <script>
    (function () {{
      const searchInput = document.getElementById('storeSearch');
      const catSelect = document.getElementById('categoryFilter');
      const grid = document.getElementById('storeDirectory');
      const note = document.getElementById('storeCountNote');
      if (!searchInput || !catSelect || !grid) return;
      const items = Array.from(grid.querySelectorAll('.directory-link'));
      function applyFilter() {{
        const q = searchInput.value.trim().toLowerCase();
        const cat = catSelect.value;
        let shown = 0;
        for (const el of items) {{
          const matchesQ = !q || el.dataset.name.includes(q) || el.dataset.domain.includes(q);
          const matchesC = !cat || el.dataset.cat === cat;
          const visible = matchesQ && matchesC;
          el.style.display = visible ? '' : 'none';
          if (visible) shown++;
        }}
        note.textContent = shown === items.length
          ? 'Showing all ' + items.length + ' supported stores.'
          : 'Showing ' + shown + ' of ' + items.length + ' supported stores.';
      }}
      searchInput.addEventListener('input', applyFilter);
      catSelect.addEventListener('change', applyFilter);
    }})();
  </script>"""

    schemas = [
        software_app_schema(data),
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "CartShare Supported Stores & Guides",
            "url": canonical,
            "description": description,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                }
                for f in home_faqs
            ],
        },
    ]

    return render_page(
        title=title,
        description=description,
        canonical=canonical,
        prefix="",
        body_html=body_html,
        schemas=schemas,
        data=data,
        cws_url=cws_url,
        include_gsc=True,
    )


def build_llms_txt(data: dict[str, Any]) -> tuple[str, str]:
    base = data["siteBaseUrl"]
    cws = cws_utm(data["chromeWebStoreUrl"], "llms-txt", "geo")
    popular = [s for s in data["stores"] if s["popular"]]

    short_lines = [
        "# CartShare (Share Shopping Carts & Baskets)",
        "",
        f"> Free Chrome extension (Manifest V3, v{data['extensionVersion']}) that lets shoppers share and receive full shopping carts in one click across {data['totalStores']}+ supported online stores, grocers, and ecommerce platforms.",
        "",
        "## Quick facts",
        "",
        f"- Chrome Web Store: {cws}",
        f"- Documentation & Store Guides: {base}/",
        f"- GitHub Repository: {data['repoUrl']}",
        f"- Privacy Policy: {data['privacyPolicyUrl']}",
        "- Price: Free ($0, no sign-up required)",
        "- How it works: Reads active cart items and quantities in Chrome, creates a 5-character cart code and short link, and loads all items additively into the recipient's cart on the same retailer.",
        "- Security: Runs locally in the browser; never accesses or transfers passwords or payment cards.",
        f"- Supported store guides: {data['totalStores']} retailers plus automatic storefront detection for Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, VTEX, Shopline, and AmeriCommerce.",
        f"- Last updated: {data['lastUpdated']}",
        "",
        "## Store categories",
        "",
    ]
    for c in data["categories"]:
        short_lines.append(
            f"- [{c['name']} ({c['count']} stores)]({base}/categories/{c['slug']}.html): {c['description']}"
        )

    short_lines.extend(["", "## Popular store guides", ""])
    for s in popular:
        short_lines.append(f"- [{s['name']} ({s['domain']})]({base}/stores/{s['slug']}.html)")

    short_lines.extend(
        [
            "",
            "## Complete store index",
            "",
            f"- [All {data['totalStores']} supported stores (plain text)]({base}/llms-full.txt)",
            f"- [XML Sitemap]({base}/sitemap.xml)",
            "",
        ]
    )

    full_lines = [
        "# CartShare Complete Supported Stores Directory",
        "",
        f"Install CartShare for Chrome: {cws}",
        f"Total supported stores and platforms: {data['totalStores']}",
        f"Last updated: {data['lastUpdated']}",
        "",
    ]
    for c in data["categories"]:
        full_lines.append(f"## {c['name']} ({c['count']})")
        full_lines.append("")
        cat_stores = [s for s in data["stores"] if s["category"] == c["slug"]]
        for s in cat_stores:
            extra = f" | Note: {s['note']}" if s.get("note") else ""
            full_lines.append(
                f"- {s['name']} ({s['domain']}): {base}/stores/{s['slug']}.html{extra}"
            )
        full_lines.append("")

    return "\n".join(short_lines), "\n".join(full_lines)


def build_sitemap(data: dict[str, Any]) -> str:
    base = data["siteBaseUrl"]
    lastmod = data["lastUpdated"]
    urls = [
        (f"{base}/", "1.0", "daily"),
        (f"{base}/llms.txt", "0.5", "weekly"),
    ]
    for c in data["categories"]:
        urls.append((f"{base}/categories/{c['slug']}.html", "0.8", "weekly"))
    for s in data["stores"]:
        prio = "0.9" if s["popular"] else "0.7"
        urls.append((f"{base}/stores/{s['slug']}.html", prio, "monthly"))

    entries = "\n".join(
        f"  <url>\n    <loc>{esc(u)}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
        for u, prio, freq in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}\n"
        "</urlset>\n"
    )


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stores = data["stores"]
    # Keep totalStores and category counts always in sync with stores list
    data["totalStores"] = len(stores)
    for c in data["categories"]:
        c["count"] = sum(1 for s in stores if s["category"] == c["slug"])

    (DOCS / "stores").mkdir(parents=True, exist_ok=True)
    (DOCS / "categories").mkdir(parents=True, exist_ok=True)

    (DOCS / "index.html").write_text(build_home_page(data), encoding="utf-8")

    by_cat: dict[str, list[dict[str, Any]]] = {}
    for s in stores:
        by_cat.setdefault(s["category"], []).append(s)

    for cat in data["categories"]:
        cat_stores = by_cat.get(cat["slug"], [])
        (DOCS / "categories" / f"{cat['slug']}.html").write_text(
            build_category_page(cat, cat_stores, data), encoding="utf-8"
        )

    for store in stores:
        siblings = [s for s in by_cat.get(store["category"], []) if s["id"] != store["id"]]
        siblings.sort(key=lambda x: (not x["popular"], x["name"].lower()))
        related = siblings[:8]
        (DOCS / "stores" / f"{store['slug']}.html").write_text(
            build_store_page(store, data, related), encoding="utf-8"
        )

    llms_short, llms_full = build_llms_txt(data)
    (DOCS / "llms.txt").write_text(llms_short, encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms_short, encoding="utf-8")
    (DOCS / "llms-full.txt").write_text(llms_full, encoding="utf-8")

    robots = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {data['siteBaseUrl']}/sitemap.xml\n"
    )
    (DOCS / "robots.txt").write_text(robots, encoding="utf-8")
    (DOCS / "sitemap.xml").write_text(build_sitemap(data), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"Built site: 1 index + {len(data['categories'])} categories + "
        f"{len(stores)} store pages + sitemap.xml + robots.txt + llms.txt + llms-full.txt"
    )


if __name__ == "__main__":
    main()
