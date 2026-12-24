#!/usr/bin/env python3
"""Seed data/store_queue.json with 150 high-demand US stores missing from data/stores.json."""

import json
import pathlib
import re

ROOT = pathlib.Path("/Users/alekseykhokhlov/repo/github/share-a-cart")
STORES_PATH = ROOT / "data" / "stores.json"
QUEUE_PATH = ROOT / "data" / "store_queue.json"

# Format: (name, domain, category_slug, platform_adapter, popular)
CANDIDATES = [
    # Batch 1: Top US DTC & Apparel / Home / Beauty
    ("Gymshark", "gymshark.com", "fashion-and-apparel", "Shopify", True),
    ("Allbirds", "allbirds.com", "fashion-and-apparel", "Shopify", True),
    ("SKIMS", "skims.com", "fashion-and-apparel", "Shopify", True),
    ("Alo Yoga", "aloyoga.com", "fashion-and-apparel", "Shopify", True),
    ("Vuori", "vuoriclothing.com", "fashion-and-apparel", "Shopify", True),
    ("Glossier", "glossier.com", "beauty-and-health", "Shopify", True),
    ("Rare Beauty", "rarebeauty.com", "beauty-and-health", "Shopify", True),
    ("Stanley 1913", "stanley1913.com", "home-furniture-and-hardware", "Shopify", True),
    ("YETI", "yeti.com", "sports-and-outdoors", "Salesforce Commerce Cloud", True),
    ("Anker", "anker.com", "electronics-and-tech", "Shopify", True),

    # Batch 2
    ("Bombas", "bombas.com", "fashion-and-apparel", "Shopify", False),
    ("Everlane", "everlane.com", "fashion-and-apparel", "Shopify", False),
    ("Brooklinen", "brooklinen.com", "home-furniture-and-hardware", "Shopify", False),
    ("Ruggable", "ruggable.com", "home-furniture-and-hardware", "Shopify", False),
    ("Patagonia", "patagonia.com", "sports-and-outdoors", "Salesforce Commerce Cloud", True),
    ("New Balance", "newbalance.com", "fashion-and-apparel", "Salesforce Commerce Cloud", True),
    ("Crocs", "crocs.com", "fashion-and-apparel", "Salesforce Commerce Cloud", True),
    ("Fenty Beauty", "fentybeauty.com", "beauty-and-health", "Shopify", True),
    ("Solo Stove", "solostove.com", "home-furniture-and-hardware", "Shopify", False),
    ("HexClad", "hexclad.com", "home-furniture-and-hardware", "Shopify", False),

    # Batch 3
    ("The North Face", "thenorthface.com", "sports-and-outdoors", "Salesforce Commerce Cloud", True),
    ("Levi's", "levi.com", "fashion-and-apparel", "Salesforce Commerce Cloud", True),
    ("Columbia", "columbia.com", "sports-and-outdoors", "Salesforce Commerce Cloud", False),
    ("Puma", "us.puma.com", "fashion-and-apparel", "Salesforce Commerce Cloud", True),
    ("UGG", "ugg.com", "fashion-and-apparel", "Salesforce Commerce Cloud", False),
    ("Timberland", "timberland.com", "fashion-and-apparel", "Salesforce Commerce Cloud", False),
    ("Kith", "kith.com", "fashion-and-apparel", "Shopify", False),
    ("Supreme", "supreme.com", "fashion-and-apparel", "Shopify", False),
    ("Steve Madden", "stevemadden.com", "fashion-and-apparel", "Shopify", False),
    ("Rothy's", "rothys.com", "fashion-and-apparel", "Shopify", False),

    # Batch 4
    ("ColourPop", "colourpop.com", "beauty-and-health", "Shopify", False),
    ("Kylie Cosmetics", "kyliecosmetics.com", "beauty-and-health", "Shopify", False),
    ("Rhode", "rhodeskin.com", "beauty-and-health", "Shopify", False),
    ("Sol de Janeiro", "soldejaneiro.com", "beauty-and-health", "Shopify", False),
    ("Summer Fridays", "summerfridays.com", "beauty-and-health", "Shopify", False),
    ("Ilia Beauty", "iliabeauty.com", "beauty-and-health", "Shopify", False),
    ("Kosas", "kosas.com", "beauty-and-health", "Shopify", False),
    ("Merit Beauty", "meritbeauty.com", "beauty-and-health", "Shopify", False),
    ("Tatcha", "tatcha.com", "beauty-and-health", "Salesforce Commerce Cloud", False),
    ("Drunk Elephant", "drunkelephant.com", "beauty-and-health", "Shopify", False),

    # Batch 5
    ("Our Place", "fromourplace.com", "home-furniture-and-hardware", "Shopify", False),
    ("Caraway", "carawayhome.com", "home-furniture-and-hardware", "Shopify", False),
    ("Parachute Home", "parachutehome.com", "home-furniture-and-hardware", "Shopify", False),
    ("Boll & Branch", "bollandbranch.com", "home-furniture-and-hardware", "Shopify", False),
    ("Casper", "casper.com", "home-furniture-and-hardware", "Shopify", False),
    ("Purple", "purple.com", "home-furniture-and-hardware", "Shopify", False),
    ("Ooni", "ooni.com", "home-furniture-and-hardware", "Shopify", False),
    ("Traeger", "traeger.com", "home-furniture-and-hardware", "Shopify", False),
    ("Breville", "breville.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", False),
    ("Ninja Kitchen", "ninjakitchen.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", False),

    # Batch 6
    ("Shark Clean", "sharkclean.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", False),
    ("Dyson", "dyson.com", "electronics-and-tech", "Salesforce Commerce Cloud", True),
    ("West Elm", "westelm.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", True),
    ("Williams Sonoma", "williams-sonoma.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", True),
    ("CB2", "cb2.com", "home-furniture-and-hardware", "Salesforce Commerce Cloud", False),
    ("Fellow", "fellowproducts.com", "home-furniture-and-hardware", "Shopify", False),
    ("Simplehuman", "simplehuman.com", "home-furniture-and-hardware", "Shopify", False),
    ("Hydro Flask", "hydroflask.com", "sports-and-outdoors", "Magento", False),
    ("Burrow", "burrow.com", "home-furniture-and-hardware", "Shopify", False),
    ("Joybird", "joybird.com", "home-furniture-and-hardware", "Shopify", False),

    # Batch 7
    ("Wyze", "wyze.com", "electronics-and-tech", "Shopify", False),
    ("Peak Design", "peakdesign.com", "electronics-and-tech", "Shopify", False),
    ("Nomad Goods", "nomadgoods.com", "electronics-and-tech", "Shopify", False),
    ("dbrand", "dbrand.com", "electronics-and-tech", "Shopify", False),
    ("CASETiFY", "casetify.com", "electronics-and-tech", "Shopify", False),
    ("Quad Lock", "quadlockcase.com", "electronics-and-tech", "Shopify", False),
    ("Keychron", "keychron.com", "electronics-and-tech", "Shopify", False),
    ("Glorious Gaming", "gloriousgaming.com", "electronics-and-tech", "Shopify", False),
    ("SteelSeries", "steelseries.com", "electronics-and-tech", "Shopify", False),
    ("Corsair", "corsair.com", "electronics-and-tech", "Salesforce Commerce Cloud", False),

    # Batch 8
    ("Garmin", "garmin.com", "electronics-and-tech", "Salesforce Commerce Cloud", True),
    ("GoPro", "gopro.com", "electronics-and-tech", "Salesforce Commerce Cloud", False),
    ("Sonos", "sonos.com", "electronics-and-tech", "Salesforce Commerce Cloud", True),
    ("Bose", "bose.com", "electronics-and-tech", "Salesforce Commerce Cloud", True),
    ("Skullcandy", "skullcandy.com", "electronics-and-tech", "BigCommerce", False),
    ("Oura", "ouraring.com", "electronics-and-tech", "Shopify", False),
    ("Backbone", "playbackbone.com", "electronics-and-tech", "Shopify", False),
    ("Moment", "shopmoment.com", "electronics-and-tech", "Shopify", False),
    ("SwitchBot", "switch-bot.com", "electronics-and-tech", "Shopify", False),
    ("Ridge", "ridge.com", "fashion-and-apparel", "Shopify", False),

    # Batch 9
    ("Blue Bottle Coffee", "bluebottlecoffee.com", "grocery-and-delivery", "Shopify", False),
    ("Death Wish Coffee", "deathwishcoffee.com", "grocery-and-delivery", "Shopify", False),
    ("Chamberlain Coffee", "chamberlaincoffee.com", "grocery-and-delivery", "Shopify", False),
    ("Magic Spoon", "magicspoon.com", "grocery-and-delivery", "Shopify", False),
    ("Chomps", "chomps.com", "grocery-and-delivery", "Shopify", False),
    ("Hu Kitchen", "hukitchen.com", "grocery-and-delivery", "Shopify", False),
    ("Fly By Jing", "flybyjing.com", "grocery-and-delivery", "Shopify", False),
    ("Momofuku Goods", "shop.momofuku.com", "grocery-and-delivery", "Shopify", False),
    ("Olipop", "drinkolipop.com", "grocery-and-delivery", "Shopify", False),
    ("Poppi", "drinkpoppi.com", "grocery-and-delivery", "Shopify", False),

    # Batch 10
    ("Liquid I.V.", "liquid-iv.com", "beauty-and-health", "Shopify", False),
    ("AG1", "drinkag1.com", "beauty-and-health", "Shopify", False),
    ("Native", "nativecos.com", "beauty-and-health", "Shopify", False),
    ("Dr. Squatch", "drsquatch.com", "beauty-and-health", "Shopify", False),
    ("Jones Road Beauty", "jonesroadbeauty.com", "beauty-and-health", "Shopify", False),
    ("Harry & David", "harryanddavid.com", "grocery-and-delivery", "Salesforce Commerce Cloud", False),
    ("Ghirardelli", "ghirardelli.com", "grocery-and-delivery", "Magento", False),
    ("Built Bar", "built.com", "grocery-and-delivery", "Shopify", False),
    ("Trade Coffee", "drinktrade.com", "grocery-and-delivery", "Shopify", False),
    ("Thrive Market", "thrivemarket.com", "grocery-and-delivery", "Shopify", False),

    # Batch 11
    ("True Classic", "trueclassictees.com", "fashion-and-apparel", "Shopify", False),
    ("UNTUCKit", "untuckit.com", "fashion-and-apparel", "Shopify", False),
    ("Tecovas", "tecovas.com", "fashion-and-apparel", "Shopify", False),
    ("Faherty", "fahertybrand.com", "fashion-and-apparel", "Shopify", False),
    ("Marine Layer", "marinelayer.com", "fashion-and-apparel", "Shopify", False),
    ("Chubbies", "chubbies.com", "fashion-and-apparel", "Shopify", False),
    ("Rhone", "rhone.com", "fashion-and-apparel", "Shopify", False),
    ("Outdoor Voices", "outdoorvoices.com", "fashion-and-apparel", "Shopify", False),
    ("Good American", "goodamerican.com", "fashion-and-apparel", "Shopify", False),
    ("Princess Polly", "us.princesspolly.com", "fashion-and-apparel", "Shopify", False),

    # Batch 12
    ("Mejuri", "mejuri.com", "fashion-and-apparel", "Shopify", False),
    ("Kendra Scott", "kendrascott.com", "fashion-and-apparel", "Salesforce Commerce Cloud", False),
    ("Away", "awaytravel.com", "fashion-and-apparel", "Shopify", False),
    ("Monos", "monos.com", "fashion-and-apparel", "Shopify", False),
    ("BEIS Travel", "beistravel.com", "fashion-and-apparel", "Shopify", False),
    ("Calpak", "calpaktravel.com", "fashion-and-apparel", "Shopify", False),
    ("Bellroy", "bellroy.com", "office-school-and-business", "Shopify", False),
    ("Grovemade", "grovemade.com", "office-school-and-business", "Shopify", False),
    ("Ugmonk", "ugmonk.com", "office-school-and-business", "Shopify", False),
    ("Orbitkey", "orbitkey.com", "office-school-and-business", "Shopify", False),

    # Batch 13
    ("Rogue Fitness", "roguefitness.com", "sports-and-outdoors", "Magento", False),
    ("Cotopaxi", "cotopaxi.com", "sports-and-outdoors", "Shopify", False),
    ("Rumpl", "rumpl.com", "sports-and-outdoors", "Shopify", False),
    ("BioLite", "bioliteenergy.com", "sports-and-outdoors", "Shopify", False),
    ("Tracksmith", "tracksmith.com", "sports-and-outdoors", "Shopify", False),
    ("Specialized", "specialized.com", "sports-and-outdoors", "Salesforce Commerce Cloud", False),
    ("Trek Bikes", "trekbikes.com", "sports-and-outdoors", "Salesforce Commerce Cloud", False),
    ("Backcountry", "backcountry.com", "sports-and-outdoors", "Salesforce Commerce Cloud", True),
    ("TRX Training", "trxtraining.com", "sports-and-outdoors", "Shopify", False),
    ("Peloton Apparel", "apparel.onepeloton.com", "sports-and-outdoors", "Shopify", False),

    # Batch 14
    ("Barnes & Noble", "barnesandnoble.com", "hobby-books-pets-and-music", "Salesforce Commerce Cloud", True),
    ("Fender", "fender.com", "hobby-books-pets-and-music", "Salesforce Commerce Cloud", False),
    ("Funko", "funko.com", "hobby-books-pets-and-music", "Salesforce Commerce Cloud", False),
    ("Jellycat", "us.jellycat.com", "hobby-books-pets-and-music", "BigCommerce", False),
    ("KiwiCo", "kiwico.com", "hobby-books-pets-and-music", "Shopify", False),
    ("Lovevery", "lovevery.com", "hobby-books-pets-and-music", "Shopify", False),
    ("Wild One", "wildone.com", "hobby-books-pets-and-music", "Shopify", False),
    ("BarkShop", "barkshop.com", "hobby-books-pets-and-music", "Shopify", False),
    ("Baronfig", "baronfig.com", "office-school-and-business", "Shopify", False),
    ("Moleskine", "moleskine.com", "office-school-and-business", "Salesforce Commerce Cloud", False),
]


def make_slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def main() -> None:
    data = json.loads(STORES_PATH.read_text(encoding="utf-8"))
    existing_ids = {s["id"].lower() for s in data["stores"]}
    existing_domains = {s["domain"].lower() for s in data["stores"]}
    cat_names = {c["slug"]: c["name"] for c in data["categories"]}

    queue = []
    seen_ids = set()
    for name, domain, cat_slug, adapter, popular in CANDIDATES:
        slug = make_slug(name)
        sid = slug.replace("-", "")
        if sid in existing_ids or slug in existing_ids or domain.lower() in existing_domains:
            continue
        if sid in seen_ids:
            continue
        seen_ids.add(sid)
        queue.append(
            {
                "id": sid,
                "slug": slug,
                "name": name,
                "domain": domain,
                "category": cat_slug,
                "categoryName": cat_names[cat_slug],
                "popular": popular,
                "isPlatform": False,
                "platformAdapter": adapter,
                "note": "",
            }
        )

    QUEUE_PATH.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(queue)} queued US stores to {QUEUE_PATH}")


if __name__ == "__main__":
    main()
