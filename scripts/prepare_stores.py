#!/usr/bin/env python3
"""Normalize and categorize CartShare's 288 built-in supported stores and platforms."""

import json
import pathlib
import re

RAW_PATH = pathlib.Path(
    "/Users/alekseykhokhlov/.gemini/antigravity/brain/7d02d406-ba34-41df-a148-05d2284e8635/scratch/vendors_raw.json"
)
OUT_PATH = pathlib.Path("/Users/alekseykhokhlov/repo/github/share-a-cart/data/stores.json")

# Clean domain overrides for API subdomains, truncated regex matches, or missing domains
DOMAIN_OVERRIDES = {
    "accobrands": "accobrands.com",
    "advanceautoparts": "shop.advanceautoparts.com",
    "aftershockpc": "aftershockpc.com",
    "ali": "aliexpress.com",
    "allegro": "allegro.pl",
    "americommerce": "americommerce.com",
    "bambulab": "store.bambulab.com",
    "banggood": "banggood.com",
    "bigcommerce": "bigcommerce.com",
    "boohoo": "boohoo.com",
    "brady": "bradyid.com",
    "centra": "centra.com",
    "costco": "costco.com",
    "coupang": "coupang.com",
    "demandware": "salesforce.com/commerce",
    "designerbrands": "dsw.com",
    "dhgate": "dhgate.com",
    "digikey": "digikey.com",
    "eddiebauer": "eddiebauer.com",
    "emag": "emag.ro",
    "emmiol": "emmiol.com",
    "epson": "epson.com",
    "fnac": "fnac.com",
    "footlocker": "footlocker.com",
    "freshop": "freshop.com",
    "g2a": "g2a.com",
    "gap": "gap.com",
    "hepsiburada": "hepsiburada.com",
    "hm": "hm.com",
    "ikea": "ikea.com",
    "jcpenney": "jcpenney.com",
    "jumia": "jumia.com",
    "kaufland": "kaufland.de",
    "lazada": "lazada.com",
    "loblaws": "loblaws.ca",
    "magento": "business.adobe.com/products/magento",
    "manomano": "manomano.com",
    "mercadolibre": "mercadolibre.com",
    "microcenter": "microcenter.com",
    "mouser": "mouser.com",
    "newegg": "newegg.com",
    "nike": "nike.com",
    "ocado": "ocado.com",
    "ozon": "ozon.ru",
    "prestashop": "prestashop.com",
    "prettylittlething": "prettylittlething.com",
    "shopee": "shopee.com",
    "shopline": "shopline.com",
    "spanx": "spanx.com",
    "sportsdirect": "sportsdirect.com",
    "squarespace": "squarespace.com",
    "tesco": "tesco.com",
    "tmall": "tmall.com",
    "trendyol": "trendyol.com",
    "ubiquiti": "store.ui.com",
    "underarmour": "underarmour.com",
    "uniqlo": "uniqlo.com",
    "vistaprint": "vistaprint.com",
    "vtex": "vtex.com",
    "wakefern": "shoprite.com",
    "wayfair": "wayfair.com",
    "weebly": "weebly.com",
    "wix": "wix.com",
    "zalando": "zalando.com",
}

NAME_OVERRIDES = {
    "abebooks": "AbeBooks",
    "bestbuy": "Best Buy",
    "bhphotovideo": "B&H Photo",
    "crateandbarrel": "Crate & Barrel",
    "dicks": "Dick's Sporting Goods",
    "digikey": "DigiKey",
    "dominos": "Domino's",
    "emag": "eMAG",
    "farfetch": "Farfetch",
    "guitarcenter": "Guitar Center",
    "jcrew": "J.Crew",
    "landsend": "Lands' End",
    "macys": "Macy's",
    "manomano": "ManoMano",
    "microcenter": "Micro Center",
    "nykaa": "Nykaa",
    "schoolnursesupply": "School Nurse Supply",
    "sportsdirect": "Sports Direct",
    "squarespace": "Squarespace",
    "tmall": "Tmall",
    "wix": "Wix",
}

POPULAR_IDS = [
    "amazon", "walmart", "target", "instacart", "ali", "bestbuy", "ebay",
    "apple", "ikea", "nike", "adidas", "bhphotovideo", "costco", "homedepot",
    "sephora", "shein", "etsy", "wayfair", "temu", "kroger", "asos", "zara",
    "hm", "shopify", "lowes", "chewy", "newegg", "rei", "ulta", "walgreens",
    "cvs", "samsclub", "doordash", "wholefoodsmarket", "tesco", "microcenter",
]

CATEGORIES = {
    "grocery-and-delivery": {
        "name": "Grocery & Delivery",
        "description": "Supermarkets, wholesale clubs, meal delivery, and online grocery carts.",
        "ids": {
            "asda", "bjs", "costco", "dominos", "doordash", "factor", "foodlion",
            "freshdirect", "freshop", "giant", "grubhub", "heb", "instacart",
            "kroger", "loblaws", "meijer", "mercato", "monoprix", "noonminutes",
            "ocado", "rosie", "safeway", "sainsburys", "samsclub", "shipt",
            "stopandshop", "tesco", "totalwine", "waitrose", "wakefern",
            "webstaurant", "weee", "wegmans", "wholefoodsmarket", "winedotcom",
        },
    },
    "general-retail-and-marketplaces": {
        "name": "General Retail & Marketplaces",
        "description": "Multi-category department stores and global online marketplaces.",
        "ids": {
            "ali", "allegro", "amazon", "banggood", "belk", "bol", "catch",
            "cdiscount", "coupang", "dhgate", "dollartree", "ebay", "emag",
            "etsy", "falabella", "fivebelow", "hepsiburada", "jcpenney", "jumia",
            "kaufland", "kohls", "lazada", "macys", "marksandspencer",
            "mercadolibre", "mercari", "n11", "noon", "otto", "overstock",
            "ozon", "shopee", "snapdeal", "target", "temu", "tiki", "tmall",
            "trendyol", "usmall", "walmart", "wish", "woot",
        },
    },
    "electronics-and-tech": {
        "name": "Electronics & Tech",
        "description": "Computers, cameras, components, audio gear, 3D printers, and smart home stores.",
        "ids": {
            "adafruit", "adorama", "aftershockpc", "apple", "automationdirect",
            "backmarket", "bambulab", "bestbuy", "bhphotovideo", "camcor",
            "canon", "cdw", "crutchfield", "dell", "digikey", "dji", "epson",
            "fnac", "g2a", "ifixit", "lg", "logitech", "microcenter",
            "microsoft", "monoprice", "mouser", "newark", "newegg", "pax",
            "polaroid", "prusa", "razer", "ring", "robuin", "steam", "ubiquiti",
        },
    },
    "fashion-and-apparel": {
        "name": "Fashion & Apparel",
        "description": "Clothing, footwear, luxury fashion, workwear, and accessories.",
        "ids": {
            "abercrombie", "adidas", "ae", "anntaylor", "aritzia", "asos",
            "boohoo", "carhartt", "carters", "charlestyrwhitt", "childrensplace",
            "cider", "converse", "cottonon", "depop", "designerbrands",
            "dickies", "eddiebauer", "emmiol", "express", "farfetch",
            "fashionnova", "figs", "footlocker", "freepeople", "frye", "gap",
            "halara", "hm", "hollister", "hottopic", "jcrew", "journeys",
            "landsend", "lifestylestores", "lululemon", "lulus", "myntra",
            "next", "nike", "nordstrom", "prettylittlething", "quince",
            "ralphlauren", "revolve", "shein", "showpo", "spanx", "ssense",
            "strauss", "talbots", "underarmour", "uniqlo", "vans",
            "victoriassecret", "vineyardvines", "yesstyle", "yoox", "zalando",
            "zappos", "zara", "zozo",
        },
    },
    "home-furniture-and-hardware": {
        "name": "Home, Furniture & Hardware",
        "description": "Furniture, home improvement, tools, kitchenware, and industrial supplies.",
        "ids": {
            "acehardware", "advanceautoparts", "autozone", "bedbathandbeyond",
            "brady", "build", "containerstore", "crateandbarrel", "doitbest",
            "fastenal", "globalindustrial", "grainger", "harborfreight",
            "hardwareworld", "homedepot", "homeimprovementsupply", "houzz",
            "ikea", "kitchenaid", "kohler", "leroymerlin", "lowes", "manomano",
            "mcmaster", "menards", "mscdirect", "potterybarn", "radwell",
            "raymourflanigan", "screwfix", "summitracing", "supplyhouse",
            "tempurpedic", "tileshop", "tractorsupply", "wayfair", "weber",
            "zoro",
        },
    },
    "office-school-and-business": {
        "name": "Office, School & Business",
        "description": "Office supplies, classroom materials, lab gear, custom print, and B2B procurement.",
        "ids": {
            "4imprint", "accobrands", "carolina", "cascadeschoolsupplies",
            "customink", "discountschoolsupply", "flinnsci", "kaplanco",
            "lakeshorelearning", "odp", "officedepot", "officesupply", "quill",
            "reallygoodstuff", "scholastic", "schoolnursesupply",
            "schoolspecialty", "sigmaaldrich", "ssww", "staples", "tpt",
            "uline", "vistaprint", "wbmason",
        },
    },
    "beauty-and-health": {
        "name": "Beauty & Health",
        "description": "Skincare, cosmetics, personal care, and pharmacy retailers.",
        "ids": {
            "bathbodyworks", "boots", "burtsbees", "cvs", "nykaa", "riteaid",
            "sephora", "ulta", "walgreens",
        },
    },
    "sports-and-outdoors": {
        "name": "Sports & Outdoors",
        "description": "Athletic equipment, outdoor gear, team sports, and golf stores.",
        "ids": {
            "academy", "bsnsports", "dicks", "mizuno", "pgatoursuperstore",
            "rei", "sportsdirect",
        },
    },
    "hobby-books-pets-and-music": {
        "name": "Hobby, Books, Pets & Music",
        "description": "Books, crafts, musical instruments, trading cards, toys, and pet supplies.",
        "ids": {
            "abebooks", "chewy", "christianbook", "dickblick", "disney",
            "ebooks", "guitarcenter", "hobbylobby", "lego", "michaels",
            "orientaltrading", "partycity", "petco", "petsmart", "reverb",
            "stubhub", "sweetwater", "tcgplayer", "textbooks", "thomann",
            "thriftbooks", "westmusic",
        },
    },
    "ecommerce-platforms": {
        "name": "Ecommerce Platforms",
        "description": "Storefront engines supported automatically across thousands of independent shops.",
        "ids": {
            "americommerce", "bigcommerce", "centra", "demandware", "magento",
            "prestashop", "shopapp", "shopify", "shopline", "squarespace",
            "vtex", "weebly", "wix",
        },
    },
}

STORE_NOTES = {
    "amazon": "CartShare detects separate Amazon carts automatically, including your main Amazon cart, Amazon Fresh, and Whole Foods Market. When multiple carts are present, you choose which one to package before generating the 5-character code.",
    "walmart": "CartShare includes an optional Walmart setting in extension options that lets recipients adopt the sender's Walmart store location for Pickup and Delivery orders, or keep their own local store.",
    "shopify": "CartShare detects Shopify storefronts automatically, including custom domains running Shopify Online Store or Shopify GraphQL carts. Any independent brand built on Shopify works without waiting for a store-specific update.",
    "bigcommerce": "CartShare detects BigCommerce storefronts automatically, allowing cart sharing on thousands of independent retail and B2B stores built on BigCommerce.",
    "prestashop": "CartShare supports PrestaShop storefronts automatically, reading item SKUs and quantities directly from the active browser session.",
    "squarespace": "CartShare supports Squarespace Commerce storefronts automatically across custom domains.",
    "wix": "CartShare supports Wix eCommerce storefronts automatically when items are added to the storefront cart.",
    "magento": "CartShare detects Magento and Adobe Commerce storefronts automatically, supporting multi-item cart transfer across compatible stores.",
    "target": "Works for shipping, Order Pickup, and Drive Up items placed in your Target.com cart. Recipients keep any existing items already in their Target cart.",
    "instacart": "Great for shared household grocery runs or team office restocks. CartShare packages items and quantities from your active Instacart store cart into one link.",
    "ikea": "Useful for room planning, apartment moves, and interior design proposals. Share multi-item IKEA furniture and hardware lists with exact quantities.",
    "homedepot": "Ideal for contractors, renovations, and DIY material lists. Send a full Home Depot materials cart to a client or project manager for one-click approval.",
    "lowes": "Built for contractor material estimates and home project lists. Share exact SKUs and quantities from your Lowe's cart without copying part numbers.",
    "bhphotovideo": "Popular with photo, video, and audio teams sending camera kits and production gear lists for client or producer checkout.",
    "newegg": "Handy for sharing custom PC builds and component lists so friends or clients can load every part into their Newegg cart at once.",
    "microcenter": "Share complete PC component builds and accessories from Micro Center in one link instead of pasting a dozen individual product pages.",
}


def clean_domain(vid: str, raw_domain: str) -> str:
    if vid in DOMAIN_OVERRIDES:
        return DOMAIN_OVERRIDES[vid]
    d = (raw_domain or "").strip().lstrip(".")
    if d.startswith("www."):
        d = d[4:]
    return d


def find_category(vid: str) -> str:
    for slug, info in CATEGORIES.items():
        if vid in info["ids"]:
            return slug
    return "general-retail-and-marketplaces"


def main():
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    stores = []
    seen = set()

    for item in raw:
        vid = item["id"].strip().lower()
        if vid == "shopifygraphql":
            # Merged into shopify to avoid duplicate pages
            continue
        if vid in seen:
            continue
        seen.add(vid)

        name = NAME_OVERRIDES.get(vid, item["name"].strip())
        domain = clean_domain(vid, item.get("domain", ""))
        cat_slug = find_category(vid)
        slug = re.sub(r"[^a-z0-9]+", "-", vid).strip("-")
        is_platform = cat_slug == "ecommerce-platforms"
        is_popular = vid in POPULAR_IDS

        stores.append(
            {
                "id": vid,
                "slug": slug,
                "name": name,
                "domain": domain,
                "category": cat_slug,
                "categoryName": CATEGORIES[cat_slug]["name"],
                "popular": is_popular,
                "isPlatform": is_platform,
                "note": STORE_NOTES.get(vid, ""),
            }
        )

    # Sort alphabetically by display name
    stores.sort(key=lambda s: s["name"].lower())

    payload = {
        "extensionName": "CartShare",
        "extensionFullName": "CartShare - Share Shopping Carts & Baskets",
        "extensionVersion": "3.6.2",
        "chromeWebStoreUrl": "https://chromewebstore.google.com/detail/cartshare-%E2%80%93-share-shoppin/ojmecjiodaapfepomkjjfaifonbobgmf",
        "siteBaseUrl": "https://shopping-tools.github.io/share-a-cart",
        "repoUrl": "https://github.com/shopping-tools/share-a-cart",
        "privacyPolicyUrl": "https://corebox.fyi/privacy-policy/share-a-cart",
        "lastUpdated": "2026-12-24",
        "totalStores": len(stores),
        "categories": [
            {
                "slug": slug,
                "name": info["name"],
                "description": info["description"],
                "count": sum(1 for s in stores if s["category"] == slug),
            }
            for slug, info in CATEGORIES.items()
        ],
        "stores": stores,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Sanity checks
    missing = [s for s in stores if not s["domain"]]
    print(f"Wrote {len(stores)} unique stores across {len(CATEGORIES)} categories to {OUT_PATH}")
    print(f"Popular stores: {sum(1 for s in stores if s['popular'])}, Missing domains: {len(missing)}")
    for c in payload["categories"]:
        print(f"  - {c['name']}: {c['count']}")


if __name__ == "__main__":
    main()
