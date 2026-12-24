# Share a Shopping Cart in One Click with CartShare

**CartShare** is a free Chrome extension that lets you share and receive full shopping carts across **288+ supported online stores, grocers, and ecommerce platforms** in one click. Instead of pasting a dozen product links or handing over your store password, CartShare turns your active basket into a 5-character code and short link that loads every item and quantity into the recipient's own cart.

- **Install from Chrome Web Store (Free):** [CartShare - Share Shopping Carts & Baskets](https://chromewebstore.google.com/detail/cartshare-%E2%80%93-share-shoppin/ojmecjiodaapfepomkjjfaifonbobgmf?utm_source=github&utm_medium=readme&utm_campaign=share-a-cart)
- **Live Store Directory & Guides:** [https://shopping-tools.github.io/share-a-cart/](https://shopping-tools.github.io/share-a-cart/)
- **AI / LLM Index:** [llms.txt](https://shopping-tools.github.io/share-a-cart/llms.txt) and [llms-full.txt](https://shopping-tools.github.io/share-a-cart/llms-full.txt)

![CartShare instant one-click shopping cart sharing in Chrome](docs/assets/screenshots/screenshot-1-instant-share.png)

## How CartShare works

CartShare runs inside your local Chrome, Edge, or Brave session (Manifest V3, version `3.6.2`) and requires no account sign-up to send or receive carts.

1. **Fill your cart on a supported store.** Add products, sizes, colors, and quantities as usual in a regular browser window.
2. **Create a Cart ID.** Click the CartShare icon in your toolbar, use the right-click context menu, or click the floating **Share Cart** button on the page. CartShare packages your items into a 5-character code and short link in under a second.
3. **Send the code or link.** Paste it into WhatsApp, Slack, SMS, or email.
4. **Receive in one click.** The recipient opens the link or pastes the 5-character code into CartShare and clicks **Get Cart**. Every item loads into their own store cart additively, so items already in their basket stay untouched.

![Receiving a shared shopping cart in CartShare](docs/assets/screenshots/screenshot-2-collaborate-receive.png)

## Key capabilities

- Works across **288 built-in retailers** plus automatic storefront detection for **Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, VTEX, Shopline, and AmeriCommerce**.
- Detects multiple carts on Amazon (Main cart, Amazon Fresh, and Whole Foods Market) so you pick the exact basket to send.
- Includes an optional Walmart setting to keep the recipient's local store or adopt the sender's Pickup and Delivery store location.
- Merges received carts additively without clearing existing items.
- Saves sent and received carts in local browser history with custom notes for repeat grocery, office, or project reorders.
- Never requests or transfers store logins, passwords, or payment cards.

## Popular supported stores

Every supported retailer has a dedicated step-by-step cart sharing guide on the live site:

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

- [Grocery & Delivery (35 stores)](https://shopping-tools.github.io/share-a-cart/categories/grocery-and-delivery.html): Instacart, Kroger, Costco, Sam's Club, Tesco, Whole Foods Market, Wegmans, Safeway, H-E-B, Shipt, DoorDash, and more.
- [General Retail & Marketplaces (42 stores)](https://shopping-tools.github.io/share-a-cart/categories/general-retail-and-marketplaces.html): Amazon, Walmart, Target, AliExpress, eBay, Etsy, Temu, Allegro, Mercado Libre, Ozon, and more.
- [Electronics & Tech (36 stores)](https://shopping-tools.github.io/share-a-cart/categories/electronics-and-tech.html): Best Buy, Apple Store, B&H Photo, Newegg, Micro Center, DigiKey, Mouser, Adafruit, Bambu Lab, Prusa3D, and more.
- [Fashion & Apparel (62 stores)](https://shopping-tools.github.io/share-a-cart/categories/fashion-and-apparel.html): Nike, Adidas, ASOS, Zara, H&M, SHEIN, UNIQLO, Nordstrom, lululemon, Zalando, and more.
- [Home, Furniture & Hardware (38 stores)](https://shopping-tools.github.io/share-a-cart/categories/home-furniture-and-hardware.html): IKEA, Home Depot, Lowe's, Wayfair, Crate & Barrel, Pottery Barn, McMaster-Carr, Grainger, and more.
- [Office, School & Business (24 stores)](https://shopping-tools.github.io/share-a-cart/categories/office-school-and-business.html): Staples, Office Depot, Uline, Quill, Scholastic, VistaPrint, Teachers Pay Teachers, and more.
- [Beauty & Health (9 stores)](https://shopping-tools.github.io/share-a-cart/categories/beauty-and-health.html): Sephora, Ulta Beauty, CVS, Walgreens, Boots, Bath & Body Works, and more.
- [Sports & Outdoors (7 stores)](https://shopping-tools.github.io/share-a-cart/categories/sports-and-outdoors.html): REI, Dick's Sporting Goods, Academy, Sports Direct, PGA Tour Superstore, and more.
- [Hobby, Books, Pets & Music (22 stores)](https://shopping-tools.github.io/share-a-cart/categories/hobby-books-pets-and-music.html): Chewy, Petco, PetSmart, LEGO, Michaels, Sweetwater Sound, Guitar Center, Thomann, TCGPlayer, and more.
- [Ecommerce Platforms (13 platforms)](https://shopping-tools.github.io/share-a-cart/categories/ecommerce-platforms.html): Shopify, BigCommerce, PrestaShop, Squarespace, Wix, Magento, VTEX, and more.

## CartShare compared with manual alternatives

| Method | One-click full cart load | Preserves quantities | Works across 288+ stores | No password sharing | Keeps existing cart items |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **CartShare Extension** | Yes | Yes | Yes | Yes | Yes |
| Pasting individual product links | No | No | Manual | Yes | Yes |
| Sharing store account login | Yes | Yes | Per account | No | No |
| Store wishlists | Varies | Often no | Few stores | Yes | Varies |

## Frequently asked questions

### Does CartShare clear my existing cart when I receive a shared link?
No. CartShare appends received products to whatever is already in your shopping cart on that retailer.

### Does CartShare see my store passwords or credit cards?
No. The extension runs locally in your Chrome browser and only packages product IDs and quantities. Each person stays signed in to their own account and pays with their own checkout details.

### Does it work in Incognito or Private mode?
CartShare requires a standard browser window so it can read and populate your active storefront session.

### How can I rebuild the static store directory locally?
The site in `docs/` is generated from `data/stores.json` using Python 3 with no third-party dependencies:

```bash
python3 scripts/build_site.py
```

## Links

- Chrome Web Store: https://chromewebstore.google.com/detail/cartshare-%E2%80%93-share-shoppin/ojmecjiodaapfepomkjjfaifonbobgmf?utm_source=github&utm_medium=readme&utm_campaign=share-a-cart
- Supported Store Guides: https://shopping-tools.github.io/share-a-cart/
- Privacy Policy: https://corebox.fyi/privacy-policy/share-a-cart
- License: MIT
