# Qosmic audit: https://gingerpeople.com

**Commerce model:** retailer_routed

## Executive summary

The single biggest commercial leak on gingerpeople.com is the fundamental mismatch between the site's apparent DTC signals and its actual retailer-routed model. The FAQ explicitly states "We do not sell our products directly to consumers," yet the homepage, collection pages, and product pages all display "Add to Cart" buttons and the site hosts a /cart URL — which returns a 404 error ("Oops. Captain, we're lost."). Any shopper who clicks "Add to Cart" hits a dead end, destroying trust at the highest-intent moment and likely costing the brand a meaningful share of the traffic it has already paid to acquire.

The secondary leaks compound this core problem. The homepage hero carousel promotes a "Gift of Wellness" ginger & turmeric gift set with a "Shop Now" CTA that routes to Amazon rather than a branded experience, fragmenting the customer relationship and surrendering email capture. New products like GIN GINS® Mandarin Orange and Lemon Ginger Chews carry only 2 reviews each, while the flagship GIN GINS® Original has 86 — yet no "bestseller" or social-proof merchandising differentiates them on collection pages, which show no prices, no ratings, and no urgency signals. The "Where to Buy" page is powered entirely by a Destini product locator widget with no fallback content, meaning shoppers on slow connections or with JavaScript issues see a blank page and bounce.

The store's strengths are real: a broad, well-differentiated product catalogue spanning candy, juices, shots, and wellness lozenges; powerful testimonials ("Life Saver," "Life Changing Remedy," "Saved My Life") already on the site; and a credible "WORLD'S #1 SELLING GINGER CANDY" claim. The biggest upside is clarifying and optimising the buy path — either committing fully to retailer routing with a frictionless "Find in Store / Buy Online" experience, or standing up a true DTC cart — while layering in use-case landing pages (nausea/pregnancy, motion sickness, immunity) that convert the high-intent health traffic this brand naturally attracts.

## Proposed experiments

### exp-26598aa07f7f - Fix or remove the broken /cart page to eliminate the dead-end buy path

**Pillar:** Conversion
**Affected surface:** Cart page
**URL:** https://gingerpeople.com/cart
**Evidence:** `runs/gingerpeople-com/screenshots/cart_cart.png`
**Hypothesis:** Every shopper who clicks an 'Add to Cart' button currently lands on a 404 error page. Replacing this with either a functional cart (if DTC is intended) or an immediate redirect to the retailer-routing page will recover all lost purchase intent at the highest-conversion moment in the funnel.
**Primary change:** Either restore a working cart and checkout flow, or redirect /cart to the 'Where to Buy' retailer locator page so no shopper hits a dead end.
**Primary KPI:** Cart-to-purchase conversion rate
**Decision rule:** If retailer referral click-through rate from the redirected page exceeds 15% within 30 days, keep the redirect; if a DTC cart is stood up, measure checkout completion rate vs. baseline.
**Expected lift:** +20-40%
**Confidence:** 95%

### exp-527b667041ad - Replace misleading 'Add to Cart' CTAs with 'Find in Store / Buy Online' retailer-routing buttons

**Pillar:** Conversion
**Affected surface:** All product pages and collection pages
**URL:** https://gingerpeople.com/products/gin-gins-original-ginger-chews/
**Evidence:** `runs/gingerpeople-com/screenshots/content_faqs.png`
**Hypothesis:** The FAQ confirms the brand does not sell DTC, yet every product page shows an 'Add to Cart' button that leads to a 404. Replacing these with clearly labelled 'Find in Store' and 'Buy on Amazon' buttons aligned to the actual commerce model will reduce bounce and increase retailer referral clicks.
**Primary change:** Swap all 'Add to Cart' CTAs for a two-button buying box: 'Find in Store' (linking to the Destini locator) and 'Buy Online' (linking to Amazon or other etailers), consistent with the FAQ's stated model.
**Primary KPI:** Retailer referral click-through rate
**Decision rule:** Run for 4 weeks; declare winner if retailer referral CTR increases by ≥20% vs. current 'Add to Cart' click rate.
**Expected lift:** +25-45%
**Confidence:** 90%

### exp-9a8453927522 - Build a 'Nausea & Morning Sickness' use-case landing page anchored by real customer testimonials

**Pillar:** Acquisition
**Affected surface:** New landing page
**URL:** https://gingerpeople.com/products/gin-gins-original-ginger-chews/
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-turmeric-latte-mix.png`
**Hypothesis:** Pregnancy nausea and motion sickness are the highest-intent search queries for ginger candy. A dedicated landing page featuring the existing 'Life Saver' and 'Life Changing Remedy' testimonials, the GIN GINS® Original and Ginger Rescue® Lozenges, and a clear 'Find in Store' CTA will capture organic and paid search traffic that currently lands on generic product pages with no condition-specific messaging.
**Primary change:** Create /ginger-for-nausea landing page featuring curated product recommendations (GIN GINS® Original, Ginger Rescue® Lozenges Extra Strength 800mg), the pregnancy testimonial, and a prominent retailer-routing CTA.
**Primary KPI:** Organic sessions to landing page; retailer referral clicks
**Decision rule:** If the page generates ≥500 organic sessions/month within 90 days and referral CTR exceeds 12%, expand to additional use-case pages (motion sickness, immunity).
**Expected lift:** +15-25%
**Confidence:** 78%

### exp-92d2cf8a1b14 - Introduce a 'Ginger Wellness Starter Kit' bundle to lift AOV and simplify gifting

**Pillar:** AOV
**Affected surface:** Homepage and new bundle product page
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-turmeric-latte-mix.png`
**Hypothesis:** The homepage already promotes a 'Gift of Wellness' ginger & turmeric gift set, but the CTA routes to Amazon (fragmenting the brand experience). Creating a branded Starter Kit page — combining GIN GINS® Original, Ginger Rescue® Lozenges, and Organic Ginger Juice — with a single 'Buy on Amazon' or 'Find in Store' CTA will capture gifting intent on-site and increase the average basket value per referred customer.
**Primary change:** Build a /ginger-wellness-kit page featuring a curated 3-product bundle with a combined value callout, gift-occasion copy, and a direct Amazon bundle link or retailer locator CTA.
**Primary KPI:** Average order value (via Amazon referral basket size) and bundle page conversion rate
**Decision rule:** If bundle page drives ≥10% higher Amazon referral basket value vs. single-product referrals over 60 days, expand to seasonal gift sets.
**Expected lift:** +12-20%
**Confidence:** 72%

### exp-f0bac18b8975 - Add social proof (star ratings and review counts) to collection page product cards

**Pillar:** Conversion
**Affected surface:** Ginger Candy collection page
**URL:** https://gingerpeople.com/product_category/ginger-candy
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-ginger-juice.png`
**Hypothesis:** The GIN GINS® Original has 86 reviews and the Ginger Soother® Lemon & Honey has 16, but collection pages show no star ratings or review counts on product cards — making new SKUs like GIN GINS® Mandarin Orange (2 reviews) visually indistinguishable from proven bestsellers. Surfacing review counts on cards will direct shoppers toward high-confidence products and increase click-through to product pages.
**Primary change:** Display star rating and review count on every product card in the Ginger Candy and Ginger Drinks collection pages.
**Primary KPI:** Product page click-through rate from collection pages
**Decision rule:** If CTR to top-reviewed products increases by ≥15% within 30 days, roll out to all collections.
**Expected lift:** +10-18%
**Confidence:** 80%

### exp-1a9f0fdb864e - Launch a 'Daily Ginger Routine' email/SMS reorder programme anchored to Ginger Juice shelf life

**Pillar:** Retention
**Affected surface:** Product page and post-purchase email
**URL:** https://gingerpeople.com/products/organic-ginger-juice/
**Evidence:** `runs/gingerpeople-com/screenshots/product_the-ginger-people-products.png`
**Hypothesis:** Organic Ginger Juice has a defined 2-month post-open shelf life, creating a natural repurchase trigger. A post-purchase email sequence timed to 6 weeks after a retailer referral click (or Amazon purchase) — reminding customers to reorder before the bottle runs out — will drive repeat purchases and increase customer lifetime value.
**Primary change:** Build a 6-week post-purchase email/SMS flow for Ginger Juice buyers with a 'Time to Reorder' message, a usage tip, and a direct 'Buy Again' link to Amazon or the store locator.
**Primary KPI:** Repeat purchase rate within 90 days
**Decision rule:** If repeat purchase rate among email recipients exceeds that of non-recipients by ≥10 percentage points at 90 days, expand to all consumable SKUs.
**Expected lift:** +8-15%
**Confidence:** 70%

### exp-5e506a25ea90 - Add a 'Mix & Match 3-Pack' flavour sampler for GIN GINS® to increase units per transaction

**Pillar:** AOV
**Affected surface:** GIN GINS® collection and product pages
**URL:** https://gingerpeople.com/product_category/ginger-candy
**Evidence:** `runs/gingerpeople-com/screenshots/collection_product-category-ginger-drinks.png`
**Hypothesis:** The GIN GINS® line spans 10+ flavours including new Mandarin Orange and Lemon SKUs with only 2 reviews each. A 'Mix & Match 3-Pack' sampler — letting shoppers choose any three flavours — lowers the trial barrier for new SKUs, increases units per order, and generates cross-flavour reviews. This is especially relevant for gifting and first-time buyers who are unsure which flavour to commit to.
**Primary change:** Create a /gin-gins-sampler page with a 3-pack selector (any 3 flavours), priced at a slight discount vs. 3 individual bags, with an Amazon bundle or retailer CTA.
**Primary KPI:** Average units per referred order
**Decision rule:** If sampler page referral clicks result in ≥20% higher average basket size vs. single-flavour referrals over 45 days, expand to a 5-pack.
**Expected lift:** +15-22%
**Confidence:** 74%

### exp-7bc7436b62ca - Rebuild the 'Where to Buy' page with a no-JavaScript fallback and direct Amazon/retailer links

**Pillar:** Conversion
**Affected surface:** Where to Buy page
**URL:** https://gingerpeople.com/where-to-buy-the-ginger-people-products
**Evidence:** `runs/gingerpeople-com/screenshots/content_where-to-buy-the-ginger-people-products.png`
**Hypothesis:** The 'Where to Buy' page renders entirely via the Destini JavaScript widget with no fallback content. On slow mobile connections (Lighthouse mobile score: 33/100) or with JS blocked, shoppers see only a loading spinner and abandon. Adding static 'Buy on Amazon' and 'Find at Walmart / Whole Foods / Target' buttons above the widget will capture purchase intent regardless of widget load status.
**Primary change:** Add a static section above the Destini widget with direct links to the top 3–5 online retailers (Amazon, Walmart, Thrive Market) and a 'Use the store locator below for local stores' label.
**Primary KPI:** Retailer click-through rate from the Where to Buy page
**Decision rule:** If static retailer link CTR exceeds 20% of page visitors within 30 days, make static links the primary CTA and demote the widget.
**Expected lift:** +18-30%
**Confidence:** 85%

### exp-6c52b04901ba - Create a 'Ginger for Immunity' seasonal landing page featuring Ginger Rescue® Shots and Turmeric products

**Pillar:** Acquisition
**Affected surface:** New seasonal landing page
**URL:** https://gingerpeople.com/products/ginger-rescue-ginger-shots-turmeric/
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** The Ginger Rescue® Ginger Shots – Turmeric – Immunity and Fiji Turmeric Juice are positioned around immunity, a high-search-volume seasonal topic (cold/flu season, post-COVID wellness). A dedicated /ginger-immunity landing page combining these SKUs with the brand's 'NON-GMO | GLUTEN FREE | VEGAN | 10x more ginger than leading brands' trust signals will capture paid and organic immunity-search traffic that currently lands on generic product pages.
**Primary change:** Build /ginger-immunity landing page featuring Ginger Rescue® Shots Turmeric, Fiji Turmeric Juice, and Organic Turmeric Juice with immunity-focused copy, trust badges, and a retailer-routing CTA.
**Primary KPI:** Organic and paid search sessions; retailer referral CTR
**Decision rule:** If page achieves ≥300 organic sessions/month within 60 days and referral CTR ≥10%, invest in paid search against immunity keywords.
**Expected lift:** +12-20%
**Confidence:** 72%

### exp-69d02fc8137f - Fix mobile page speed (Lighthouse 33/100) by deferring render-blocking resources on the homepage

**Pillar:** Performance
**Affected surface:** Homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** A Lighthouse mobile score of 33/100 means the homepage loads slowly on mobile, increasing bounce rate before shoppers ever see a product or CTA. Deferring non-critical JavaScript (including the Destini widget), lazy-loading below-the-fold product images, and serving next-gen image formats will materially improve Time to Interactive and reduce mobile bounce.
**Primary change:** Defer non-critical JS (Destini locator, social widgets), lazy-load all product images below the fold, and convert hero images to WebP format.
**Primary KPI:** Lighthouse mobile performance score; mobile bounce rate
**Decision rule:** If mobile Lighthouse score reaches ≥60 within 4 weeks of changes, proceed to further image optimisation; monitor mobile bounce rate for ≥5% reduction.
**Expected lift:** +8-14%
**Confidence:** 82%

## Competitor analysis

| Competitor | Domain | Positioning | What they make easier | Store edge | Pattern to adapt |
|---|---|---|---|---|---|
| Prince of Peace | https://princeofpeaceginger.com/ | Offers a variety of ginger products including candies and beverages, emphasizing convenience and flavor variety. | Provides a wide range of ginger products in different formats for easy consumption. | Strong focus on flavor variety and convenient packaging. | Consider expanding product formats and flavors to appeal to a broader audience. |
| Chimes Gourmet | https://chimesgourmet.com/ | Combines ginger with Ayurvedic ingredients for a health-focused candy experience. | Offers ginger chews with added health benefits from Ayurvedic ingredients. | Unique selling proposition with the inclusion of Ayurvedic ingredients. | Explore incorporating additional health benefits into products to differentiate from competitors. |
| Lovely Candy Co. | https://lovelycandystore.com/ | Focuses on natural, non-GMO, and gluten-free ginger chews with a simple ingredient list. | Provides a clean-label option for health-conscious consumers. | Emphasizes natural ingredients and dietary considerations. | Highlight natural and dietary-friendly aspects of products to attract health-conscious consumers. |

## Technical checks

| Check | Status | Detail |
|---|---|---|
| SSL Certificate | Pass | Valid certificate, TLS handshake succeeded. |
| HTTPS Redirect | Pass | Final scheme: https. |
| Sitemap | Pass | /sitemap.xml present. |
| Robots.txt | Pass | /robots.txt present. |
| Critical Pages Loading | Fail | 1 failed: cart 404. |
| Meta Tags | Pass | title=1, description=1. |
| Structured Data | Pass | 1 JSON-LD block(s). |
| Favicon | Pass | Favicon link present. |
| Mobile-Friendly | Pass | viewport meta present. |
| Page Speed Mobile | Fail | Lighthouse performance 33/100. |
| Page Speed Desktop | Warn | Lighthouse performance 60/100. |
| Broken Links | Fail | 1 broken: https://gingerpeople.com/cart (404). |
| Image Optimization | Warn | Not measured by Lighthouse. |
| Cookie/Privacy | Warn | Privacy linked; consent: not detected. |
| Checkout Reachable | Fail | /cart returned 404. Interpretation depends on commerce model. |