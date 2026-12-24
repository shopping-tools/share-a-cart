# Share a Shopping Cart in One Click with CartShare

CartShare is a free Chrome extension for sharing and receiving shopping carts across 298+ online stores, grocers, and ecommerce platforms. Instead of pasting a dozen product links or handing over your store password, CartShare packages your active basket into a 5-character code and short link that loads every item and quantity into the recipient's own cart.

- Chrome Web Store (Free): [CartShare - Share Shopping Carts & Baskets](https://chromewebstore.google.com/detail/cartshare-%E2%80%93-share-shoppin/ojmecjiodaapfepomkjjfaifonbobgmf?utm_source=github&utm_medium=readme&utm_campaign=share-a-cart)
- Live Store Directory & Guides: [https://shopping-tools.github.io/share-a-cart/](https://shopping-tools.github.io/share-a-cart/)
- AI / LLM Index: [llms.txt](https://shopping-tools.github.io/share-a-cart/llms.txt) and [llms-full.txt](https://shopping-tools.github.io/share-a-cart/llms-full.txt)

![CartShare instant one-click shopping cart sharing in Chrome](docs/assets/screenshots/screenshot-1-instant-share.png)

## How CartShare works

CartShare runs inside your Chrome, Edge, or Brave browser (Manifest V3, version `3.6.2`) and requires no sign-up to send or receive carts.

1. Add products, sizes, colors, and quantities to your cart on a supported store using a regular browser window.
2. Click the CartShare toolbar icon, the right-click menu, or the Share Cart button on the page, then select Create Cart ID. CartShare returns a 5-character code and short link in under a second.
3. Send the code or link in chat, text, or email.
4. The recipient opens the link or pastes the 5-character code into CartShare and clicks Get Cart. CartShare adds every item on top of whatever is already in their cart.

![Receiving a shared shopping cart in CartShare](docs/assets/screenshots/screenshot-2-collaborate-receive.png)

## What CartShare supports

- 298 listed retailers and platforms, plus automatic storefront detection for Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, Salesforce Commerce Cloud, VTEX, Shopline, and AmeriCommerce.
- Separate cart selection on Amazon (Main cart, Amazon Fresh, and Whole Foods Market) when more than one cart is active.
- An optional Walmart setting that lets recipients keep their own local store or adopt the sender's Pickup and Delivery location.
- Additive cart merging so existing items in the recipient's basket stay intact.
- Local browser history with custom notes for repeating grocery, office, or project orders.
- No password or payment card sharing; each shopper checks out on their own account.

## Popular supported stores

Each supported retailer has its own cart sharing guide on the live site:

| Store | Domain | Guide |
| :--- | :--- | :--- |
| Amazon | amazon.com | [How to share an Amazon cart](https://shopping-tools.github.io/share-a-cart/stores/amazon.html) |
| Walmart | walmart.com | [How to share a Walmart cart](https://shopping-tools.github.io/share-a-cart/stores/walmart.html) |
| Target | target.com | [How to share a Target cart](https://shopping-tools.github.io/share-a-cart/stores/target.html) |
| Instacart | instacart.com | [How to share an Instacart cart](https://shopping-tools.github.io/share-a-cart/stores/instacart.html) |
| AliExpress | aliexpress.com | [How to share an AliExpress cart](https://shopping-tools.github.io/share-a-cart/stores/ali.html) |
| Best Buy | bestbuy.com | [How to share a Best Buy cart](https://shopping-tools.github.io/share-a-cart/stores/bestbuy.html) |
| eBay | ebay.com | [How to share an eBay cart](https://shopping-tools.github.io/share-a-cart/stores/ebay.html) |
| Apple Store | apple.com | [How to share an Apple Store cart](https://shopping-tools.github.io/share-a-cart/stores/apple.html) |
| IKEA | ikea.com | [How to share an IKEA cart](https://shopping-tools.github.io/share-a-cart/stores/ikea.html) |
| Home Depot | homedepot.com | [How to share a Home Depot cart](https://shopping-tools.github.io/share-a-cart/stores/homedepot.html) |
| Costco | costco.com | [How to share a Costco cart](https://shopping-tools.github.io/share-a-cart/stores/costco.html) |
| B&H Photo | bhphotovideo.com | [How to share a B&H Photo cart](https://shopping-tools.github.io/share-a-cart/stores/bhphotovideo.html) |
| Sephora | sephora.com | [How to share a Sephora cart](https://shopping-tools.github.io/share-a-cart/stores/sephora.html) |
| Nike | nike.com | [How to share a Nike cart](https://shopping-tools.github.io/share-a-cart/stores/nike.html) |
| SHEIN | shein.com | [How to share a SHEIN cart](https://shopping-tools.github.io/share-a-cart/stores/shein.html) |
| Shopify | shopify.com | [How to share a Shopify store cart](https://shopping-tools.github.io/share-a-cart/stores/shopify.html) |

### Browse by category

- [Grocery & Delivery](https://shopping-tools.github.io/share-a-cart/categories/grocery-and-delivery.html): Instacart, Kroger, Costco, Sam's Club, Tesco, Whole Foods Market, Wegmans, Safeway, H-E-B, Shipt, DoorDash, and more.
- [General Retail & Marketplaces](https://shopping-tools.github.io/share-a-cart/categories/general-retail-and-marketplaces.html): Amazon, Walmart, Target, AliExpress, eBay, Etsy, Temu, Allegro, Mercado Libre, Ozon, and more.
- [Electronics & Tech](https://shopping-tools.github.io/share-a-cart/categories/electronics-and-tech.html): Best Buy, Apple Store, B&H Photo, Newegg, Micro Center, Anker, DigiKey, Mouser, Adafruit, Bambu Lab, Prusa3D, and more.
- [Fashion & Apparel](https://shopping-tools.github.io/share-a-cart/categories/fashion-and-apparel.html): Nike, Adidas, ASOS, Zara, H&M, SHEIN, Gymshark, Allbirds, SKIMS, Alo Yoga, Vuori, UNIQLO, and more.
- [Home, Furniture & Hardware](https://shopping-tools.github.io/share-a-cart/categories/home-furniture-and-hardware.html): IKEA, Home Depot, Lowe's, Wayfair, Stanley 1913, Crate & Barrel, Pottery Barn, McMaster-Carr, Grainger, and more.
- [Office, School & Business](https://shopping-tools.github.io/share-a-cart/categories/office-school-and-business.html): Staples, Office Depot, Uline, Quill, Scholastic, VistaPrint, Teachers Pay Teachers, and more.
- [Beauty & Health](https://shopping-tools.github.io/share-a-cart/categories/beauty-and-health.html): Sephora, Ulta Beauty, Glossier, Rare Beauty, CVS, Walgreens, Boots, Bath & Body Works, and more.
- [Sports & Outdoors](https://shopping-tools.github.io/share-a-cart/categories/sports-and-outdoors.html): REI, YETI, Dick's Sporting Goods, Academy, Sports Direct, PGA Tour Superstore, and more.
- [Hobby, Books, Pets & Music](https://shopping-tools.github.io/share-a-cart/categories/hobby-books-pets-and-music.html): Chewy, Petco, PetSmart, LEGO, Michaels, Sweetwater Sound, Guitar Center, Thomann, TCGPlayer, and more.
- [Ecommerce Platforms](https://shopping-tools.github.io/share-a-cart/categories/ecommerce-platforms.html): Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, VTEX, and more.

## CartShare compared with manual alternatives

| Method | One-click full cart load | Preserves quantities | Store coverage | No password sharing | Keeps existing cart items |
| :--- | :---: | :---: | :---: | :---: | :---: |
| CartShare Extension | Yes | Yes | 298+ stores and platforms | Yes | Yes |
| Pasting individual product links | No | No | Manual | Yes | Yes |
| Sharing store account login | Yes | Yes | Per account | No | No |
| Store wishlists | Varies | Often no | Few stores | Yes | Varies |

## Frequently asked questions

### Does CartShare clear my existing cart when I receive a shared link?
No. CartShare keeps whatever is already in your shopping cart and adds the received products on top.

### Does CartShare see my store passwords or credit cards?
No. The extension runs in your Chrome browser and only packages product IDs and quantities. Each person stays signed in to their own account and pays with their own card.

### Does it work in Incognito or Private mode?
CartShare needs a regular browser window so it can read and fill your active store session.

### How can I rebuild the static store directory locally?
The site in `docs/` is generated from `data/stores.json` using Python 3 with no third-party dependencies:

```bash
python3 scripts/build_site.py
```

New stores from `data/store_queue.json` are added automatically at 10 stores per day via GitHub Actions (`.github/workflows/daily-stores.yml`) or on demand with:

```bash
python3 scripts/drip_stores.py --count 10
```

## Links

- Chrome Web Store: https://chromewebstore.google.com/detail/cartshare-%E2%80%93-share-shoppin/ojmecjiodaapfepomkjjfaifonbobgmf?utm_source=github&utm_medium=readme&utm_campaign=share-a-cart
- Supported Store Guides: https://shopping-tools.github.io/share-a-cart/
- Privacy Policy: https://corebox.fyi/privacy-policy/share-a-cart
- License: MIT
