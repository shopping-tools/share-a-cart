#!/usr/bin/env python3
"""Static site generator for CartShare (shopping-tools/share-a-cart).

Generates:
- docs/index.html
- docs/categories/<slug>.html (10 category hubs)
- docs/stores/<slug>.html (288 dedicated retailer/platform guides)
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

ROOT = pathlib.Path("/Users/alekseykhokhlov/repo/github/share-a-cart")
DATA_PATH = ROOT / "data" / "stores.json"
DOCS = ROOT / "docs"

GSC_META_CONTENT = "HqgfQrEQATXaycciOAu8GzuJP8BSRHtaR1JrgBtnApU"

# Logos copied from the extension into docs/assets/stores/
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
      <img src="{prefix}assets/sac-32.png" alt="CartShare icon" width="30" height="30" />
      <span>CartShare</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="{prefix}index.html#how-it-works">How it works</a>
      <a href="{prefix}index.html#stores">Supported stores</a>
      <a href="{prefix}index.html#comparison">Compare</a>
      <a href="{prefix}index.html#faq">FAQ</a>
      <a href="{esc(repo_url)}" target="_blank" rel="noopener">GitHub</a>
      <a class="btn btn-primary btn-sm" href="{esc(cws_url)}" target="_blank" rel="noopener">Add to Chrome</a>
    </nav>
  </div>
</header>"""


def render_footer(prefix: str, data: dict[str, Any], cws_url: str) -> str:
    return f"""<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      CartShare v{esc(data['extensionVersion'])} guide and supported store directory. Updated {esc(data['lastUpdated'])}.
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
  <meta name="theme-color" content="#16a34a" />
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
  <link rel="stylesheet" href="{prefix}assets/style.css" />
{schema_tags}
</head>
<body>
{render_header(prefix, cws_url, data['repoUrl'])}
<main>
  <div class="container">
{body_html}
  </div>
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
    cws_url = cws_utm(data["chromeWebStoreUrl"], "github-pages", "store-page", store["slug"])
    canonical = f"{data['siteBaseUrl']}/stores/{store['slug']}.html"

    if is_platform:
        title = f"How to Share a {name} Store Cart in One Click | CartShare"
        description = (
            f"Share any {name} shopping cart in one click with CartShare. Create a 5-character cart code "
            f"and load every item into the recipient's browser without sharing passwords."
        )
        h1 = f"How to share a {name} shopping cart"
        definition = (
            f"CartShare is a free Chrome extension that automatically detects storefronts built on {name} "
            f"({domain}) and packages your active cart items and quantities into a 5-character code and "
            f"short link. Recipients load the full basket directly into their own browser in one click, "
            f"keeping any items already in their cart."
        )
        store_noun = f"a {name} store"
    else:
        title = f"How to Share a {name} Cart in One Click | CartShare"
        description = (
            f"Send your full {name} ({domain}) shopping cart with one link using the free CartShare "
            f"Chrome extension. Preserves quantities, keeps existing cart items, and requires no password sharing."
        )
        h1 = f"How to share a {name} cart"
        definition = (
            f"You can share your {name} ({domain}) shopping cart in one click with CartShare, a free Chrome "
            f"extension. CartShare reads the products and quantities in your active {name} cart and generates "
            f"a 5-character cart ID and link. Anyone with CartShare can open that code to add all items "
            f"directly into their own {name} cart without sharing account passwords."
        )
        store_noun = name

    use_cases = CATEGORY_USE_CASES.get(cat_slug, CATEGORY_USE_CASES["general-retail-and-marketplaces"])
    use_cases_html = "\n".join(f"      <li>{esc(item)}</li>" for item in use_cases)

    note_block = ""
    if store.get("note"):
        note_block = f"""    <section class="fact-box" aria-labelledby="store-note-heading">
      <h2 id="store-note-heading">{esc(name)} cart behavior</h2>
      <p>{esc(store['note'])}</p>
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
        f"""      <div class="faq-item">
        <h3>{esc(f['q'])}</h3>
        <p>{esc(f['a'])}</p>
      </div>"""
        for f in faqs
    )

    related_html = "\n".join(
        f"""      <a class="directory-link" href="{esc(r['slug'])}.html">
        <strong>{esc(r['name'])}</strong>
        <span>{esc(r['domain'])}</span>
      </a>"""
        for r in related
    )

    body_html = f"""    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../index.html">Home</a>
      <span>/</span>
      <a href="../categories/{esc(cat_slug)}.html">{esc(cat_name)}</a>
      <span>/</span>
      <span aria-current="page">{esc(name)}</span>
    </nav>

    <section class="hero">
      <div class="eyebrow">Supported store: {esc(cat_name)}</div>
      <h1>{esc(h1)}</h1>
      <p class="lead">{esc(definition)}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Install CartShare for Chrome (Free)</a>
        <a class="btn btn-secondary" href="../categories/{esc(cat_slug)}.html">More {esc(cat_name)} stores</a>
      </div>
      <div class="meta-strip">
        <span>Store domain: <strong>{esc(domain)}</strong></span>
        <span>Cart merge: <strong>Additive (keeps existing items)</strong></span>
        <span>Account sharing: <strong>None required</strong></span>
        <span>Updated: <strong>{esc(data['lastUpdated'])}</strong></span>
      </div>
    </section>

{note_block}

    <section class="section" aria-labelledby="send-heading">
      <h2 id="send-heading">How to send a {esc(name)} cart</h2>
      <p class="section-intro">Sharing takes under a minute once CartShare is installed in Chrome, Edge, or Brave.</p>
      <div class="grid-3">
        <div class="card">
          <span class="step-badge">Step 1</span>
          <h3>Fill your {esc(name)} cart</h3>
          <p>Open {esc(domain)} in your regular browser window, add the items you want to share, and set the right quantities and variants.</p>
        </div>
        <div class="card">
          <span class="step-badge">Step 2</span>
          <h3>Create a cart ID</h3>
          <p>Click the CartShare icon in the toolbar (or the floating Share Cart button on the page) and select Create Cart ID.</p>
        </div>
        <div class="card">
          <span class="step-badge">Step 3</span>
          <h3>Send the code or link</h3>
          <p>Copy the 5-character cart code or short link and paste it into Slack, WhatsApp, SMS, or email.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="receive-heading">
      <h2 id="receive-heading">How to receive and load a {esc(name)} cart</h2>
      <div class="grid-3">
        <div class="card">
          <span class="step-badge">Step 1</span>
          <h3>Open CartShare</h3>
          <p>Install the free CartShare Chrome extension, click its toolbar icon, and select Receive Cart.</p>
        </div>
        <div class="card">
          <span class="step-badge">Step 2</span>
          <h3>Paste the 5-character code</h3>
          <p>Enter the cart code from the sender (or open the short link directly) and click Get Cart.</p>
        </div>
        <div class="card">
          <span class="step-badge">Step 3</span>
          <h3>Review and check out</h3>
          <p>CartShare adds every item to your {esc(name)} cart and opens the cart page so you can adjust quantities or check out.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="use-cases-heading">
      <h2 id="use-cases-heading">Common ways people share {esc(name)} carts</h2>
      <div class="card">
        <ul class="list-clean">
{use_cases_html}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="privacy-heading">
      <h2 id="privacy-heading">Privacy and technical notes for {esc(name)}</h2>
      <div class="grid-2">
        <div class="card">
          <h3>Works in your regular browser window</h3>
          <p>CartShare needs a normal browser tab rather than Incognito or Private mode so it can interact with {esc(store_noun)} using your active storefront session.</p>
        </div>
        <div class="card">
          <h3>Local history for fast reorders</h3>
          <p>Sent and received {esc(name)} carts are saved in local extension history so you can label them and reload repeat orders later.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently asked questions about sharing {esc(name)} carts</h2>
      <div class="faq-list">
{faq_html}
      </div>
    </section>

    <section class="section" aria-labelledby="related-heading">
      <h2 id="related-heading">Related {esc(cat_name)} stores supported by CartShare</h2>
      <div class="directory-grid">
{related_html}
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
        f"""      <a class="directory-link" href="../stores/{esc(s['slug'])}.html">
        <strong>{esc(s['name'])}</strong>
        <span>{esc(s['domain'])}</span>
      </a>"""
        for s in stores
    )

    other_cats = "\n".join(
        f"""      <a class="pill" href="{esc(c['slug'])}.html">{esc(c['name'])} <span class="count">{c['count']}</span></a>"""
        for c in data["categories"]
        if c["slug"] != cat["slug"]
    )

    body_html = f"""    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="../index.html">Home</a>
      <span>/</span>
      <span aria-current="page">{esc(cat['name'])}</span>
    </nav>

    <section class="hero">
      <div class="eyebrow">{len(stores)} supported stores</div>
      <h1>{esc(cat['name'])} stores supported by CartShare</h1>
      <p class="lead">{esc(cat['description'])} Pick any retailer below for step-by-step instructions on creating and loading a shared cart with the free CartShare Chrome extension.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Install CartShare for Chrome</a>
        <a class="btn btn-secondary" href="../index.html#stores">View all {data['totalStores']} stores</a>
      </div>
    </section>

    <section class="section" aria-labelledby="cat-stores-heading">
      <h2 id="cat-stores-heading">All {esc(cat['name'])} guides</h2>
      <div class="directory-grid">
{store_cards}
      </div>
    </section>

    <section class="section" aria-labelledby="other-cats-heading">
      <h2 id="other-cats-heading">Browse other store categories</h2>
      <div class="category-pills">
{other_cats}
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

    title = "CartShare: Share Shopping Carts in One Click Across 288+ Stores"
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
            f"""      <a class="store-tile" href="stores/{esc(s['slug'])}.html">
        {img_tag}
        <span class="store-name">{esc(s['name'])}</span>
        <span class="store-domain">{esc(s['domain'])}</span>
      </a>"""
        )

    cat_pills = "\n".join(
        f"""      <a class="pill" href="categories/{esc(c['slug'])}.html">{esc(c['name'])} <span class="count">{c['count']}</span></a>"""
        for c in data["categories"]
    )

    cat_options = "\n".join(
        f"""          <option value="{esc(c['slug'])}">{esc(c['name'])} ({c['count']})</option>"""
        for c in data["categories"]
    )

    directory_links = "\n".join(
        f"""      <a class="directory-link" href="stores/{esc(s['slug'])}.html" data-name="{esc(s['name'].lower())}" data-domain="{esc(s['domain'].lower())}" data-cat="{esc(s['category'])}">
        <strong>{esc(s['name'])}</strong>
        <span>{esc(s['domain'])}</span>
      </a>"""
        for s in stores
    )

    home_faqs = [
        {
            "q": "What is CartShare and how does it share a shopping cart?",
            "a": (
                f"CartShare is a free Chrome extension that reads the items and quantities in your active "
                f"online shopping cart and turns them into a 5-character code and short link. When someone "
                f"else opens that code with CartShare, the extension adds the same products directly into "
                f"their cart on that retailer."
            ),
        },
        {
            "q": "Which online stores and grocers does CartShare support?",
            "a": (
                f"CartShare includes built-in support for {data['totalStores']} major retailers and ecommerce "
                f"platforms, including Amazon, Walmart, Target, Instacart, AliExpress, Best Buy, eBay, Apple "
                f"Store, IKEA, Home Depot, Costco, Sephora, and automatic support for Shopify, BigCommerce, "
                f"PrestaShop, Squarespace, Wix, and Magento storefronts."
            ),
        },
        {
            "q": "Does loading a shared cart replace items already in my cart?",
            "a": (
                "No. CartShare appends received items on top of whatever is already in your shopping cart, "
                "so you never lose products you added earlier."
            ),
        },
        {
            "q": "Does CartShare access passwords or credit cards?",
            "a": (
                "No. CartShare operates locally inside your browser and only packages product IDs and "
                "quantities. Senders and recipients stay on their own store accounts and never share logins "
                "or payment credentials."
            ),
        },
        {
            "q": "Can I save shared carts to reorder later?",
            "a": (
                "Yes. CartShare keeps a local history of sent and received carts inside the extension so you "
                "can add notes and reload recurring grocery, office, or project orders in one click."
            ),
        },
    ]

    faq_html = "\n".join(
        f"""      <div class="faq-item">
        <h3>{esc(f['q'])}</h3>
        <p>{esc(f['a'])}</p>
      </div>"""
        for f in home_faqs
    )

    body_html = f"""    <section class="hero">
      <div class="eyebrow">Free Chrome Extension · {data['totalStores']}+ Supported Stores &amp; Platforms</div>
      <h1>Share any shopping cart in one click</h1>
      <p class="lead">CartShare is a free Chrome extension that turns your active shopping cart into a 5-character code and short link across {data['totalStores']}+ retailers, grocers, and ecommerce platforms. Recipients load every product and quantity directly into their own cart without sharing passwords or overwriting existing items.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{esc(cws_url)}" target="_blank" rel="noopener">Add CartShare to Chrome (Free)</a>
        <a class="btn btn-secondary" href="#stores">Browse all {data['totalStores']} supported stores</a>
        <a class="btn btn-secondary" href="{esc(data['repoUrl'])}" target="_blank" rel="noopener">View on GitHub</a>
      </div>
      <div class="meta-strip">
        <span>Version: <strong>{esc(data['extensionVersion'])}</strong></span>
        <span>Built-in stores &amp; platforms: <strong>{data['totalStores']}</strong></span>
        <span>Sign-up required: <strong>No</strong></span>
        <span>Price: <strong>Free</strong></span>
        <span>Updated: <strong>{esc(data['lastUpdated'])}</strong></span>
      </div>
    </section>

    <section class="section" id="popular" aria-labelledby="popular-heading">
      <h2 id="popular-heading">Popular stores with one-click cart sharing</h2>
      <p class="section-intro">Select a store to view its exact cart sharing steps, supported features, and recipient tips.</p>
      <div class="featured-stores">
{chr(10).join(featured_cards)}
      </div>
    </section>

    <section class="section" id="how-it-works" aria-labelledby="how-heading">
      <h2 id="how-heading">How CartShare works</h2>
      <div class="grid-3">
        <div class="card">
          <span class="step-badge">1. Shop</span>
          <h3>Build your cart normally</h3>
          <p>Add products, sizes, and quantities on any supported retailer, grocer, or Shopify storefront using your regular Chrome window.</p>
        </div>
        <div class="card">
          <span class="step-badge">2. Share</span>
          <h3>Generate a 5-character code</h3>
          <p>Click the CartShare toolbar icon, right-click menu, or floating Share Cart button to package the cart into a short code and link.</p>
        </div>
        <div class="card">
          <span class="step-badge">3. Receive</span>
          <h3>Load every item in one click</h3>
          <p>The recipient pastes the code or opens the link. CartShare fills their cart additively without clearing items they already picked.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="screens-heading">
      <h2 id="screens-heading">Inside the CartShare Chrome extension</h2>
      <div class="screenshots-grid">
        <figure class="screenshot-card">
          <img src="assets/screenshots/screenshot-1-instant-share.png" alt="CartShare one-click cart code generation in Chrome" width="1280" height="800" loading="lazy" />
          <figcaption>Generate a 5-character code and share link directly from your active store tab.</figcaption>
        </figure>
        <figure class="screenshot-card">
          <img src="assets/screenshots/screenshot-2-collaborate-receive.png" alt="Receiving and merging a shared shopping cart in CartShare" width="1280" height="800" loading="lazy" />
          <figcaption>Recipients load every product and quantity into their own cart without losing existing items.</figcaption>
        </figure>
        <figure class="screenshot-card">
          <img src="assets/screenshots/screenshot-3-inpage-shortcut.png" alt="CartShare floating Share Cart button on supported stores" width="1280" height="800" loading="lazy" />
          <figcaption>Optional floating Share Cart shortcut and Chrome side panel for quick access while shopping.</figcaption>
        </figure>
        <figure class="screenshot-card">
          <img src="assets/screenshots/screenshot-4-history-reorder.png" alt="CartShare local history of sent and received shopping carts" width="1280" height="800" loading="lazy" />
          <figcaption>Local cart history lets you label baskets and reload repeat grocery or supply orders.</figcaption>
        </figure>
      </div>
    </section>

    <section class="section" id="comparison" aria-labelledby="compare-heading">
      <h2 id="compare-heading">CartShare compared with other ways to share a cart</h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Method</th>
              <th>One-click full cart load</th>
              <th>Preserves quantities</th>
              <th>Works across 288+ stores</th>
              <th>No password sharing</th>
              <th>Keeps existing cart items</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>CartShare Chrome Extension</strong></td>
              <td>Yes</td>
              <td>Yes</td>
              <td>Yes (plus Shopify and major platforms)</td>
              <td>Yes</td>
              <td>Yes (additive merge)</td>
            </tr>
            <tr>
              <td>Pasting individual product URLs</td>
              <td>No (recipient opens every link)</td>
              <td>No</td>
              <td>Manual</td>
              <td>Yes</td>
              <td>Yes</td>
            </tr>
            <tr>
              <td>Sharing account login</td>
              <td>Yes</td>
              <td>Yes</td>
              <td>Requires sharing each login</td>
              <td>No (exposes cards and addresses)</td>
              <td>No (shared cart)</td>
            </tr>
            <tr>
              <td>Store wishlists or registries</td>
              <td>Varies by store</td>
              <td>Often no</td>
              <td>Limited to a few retailers</td>
              <td>Yes</td>
              <td>Varies</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="section" id="stores" aria-labelledby="stores-heading">
      <h2 id="stores-heading">All {data['totalStores']} supported stores and platforms</h2>
      <p class="section-intro">Filter by store name, domain, or category. Every retailer below has its own dedicated cart sharing guide.</p>
      <div class="category-pills" aria-label="Store categories">
{cat_pills}
      </div>
      <div class="filter-bar">
        <input id="storeSearch" class="search-input" type="search" placeholder="Search 288 stores (e.g. Amazon, Walmart, IKEA, Shopify)..." aria-label="Search supported stores" />
        <select id="categoryFilter" class="category-select" aria-label="Filter by category">
          <option value="">All categories ({data['totalStores']})</option>
{cat_options}
        </select>
      </div>
      <p id="storeCountNote" class="section-intro" style="font-size:13px;margin-bottom:12px;">Showing all {data['totalStores']} supported stores.</p>
      <div id="storeDirectory" class="directory-grid">
{directory_links}
      </div>
    </section>

    <section class="section" id="faq" aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently asked questions</h2>
      <div class="faq-list">
{faq_html}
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
        f"- Built-in store adapters: {data['totalStores']} retailers plus automatic storefront detection for Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, VTEX, Shopline, and AmeriCommerce.",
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
        f"Total built-in stores and platforms: {data['totalStores']}",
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
        (f"{base}/", "1.0", "weekly"),
        (f"{base}/llms.txt", "0.5", "monthly"),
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

    (DOCS / "stores").mkdir(parents=True, exist_ok=True)
    (DOCS / "categories").mkdir(parents=True, exist_ok=True)

    # 1. Homepage
    (DOCS / "index.html").write_text(build_home_page(data), encoding="utf-8")

    # 2. Category pages
    by_cat: dict[str, list[dict[str, Any]]] = {}
    for s in stores:
        by_cat.setdefault(s["category"], []).append(s)

    for cat in data["categories"]:
        cat_stores = by_cat.get(cat["slug"], [])
        (DOCS / "categories" / f"{cat['slug']}.html").write_text(
            build_category_page(cat, cat_stores, data), encoding="utf-8"
        )

    # 3. Store pages (288 pages)
    for store in stores:
        siblings = [s for s in by_cat.get(store["category"], []) if s["id"] != store["id"]]
        # Prioritize popular siblings first, then alphabetical, up to 8 related links
        siblings.sort(key=lambda x: (not x["popular"], x["name"].lower()))
        related = siblings[:8]
        (DOCS / "stores" / f"{store['slug']}.html").write_text(
            build_store_page(store, data, related), encoding="utf-8"
        )

    # 4. llms.txt & llms-full.txt
    llms_short, llms_full = build_llms_txt(data)
    (DOCS / "llms.txt").write_text(llms_short, encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms_short, encoding="utf-8")
    (DOCS / "llms-full.txt").write_text(llms_full, encoding="utf-8")

    # 5. robots.txt
    robots = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {data['siteBaseUrl']}/sitemap.xml\n"
    )
    (DOCS / "robots.txt").write_text(robots, encoding="utf-8")

    # 6. sitemap.xml
    (DOCS / "sitemap.xml").write_text(build_sitemap(data), encoding="utf-8")

    # 7. .nojekyll so GitHub Pages serves everything directly without Jekyll processing
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"Built site: 1 index + {len(data['categories'])} categories + "
        f"{len(stores)} store pages + sitemap.xml + robots.txt + llms.txt + llms-full.txt"
    )


if __name__ == "__main__":
    main()
