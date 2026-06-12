# Qosmic audit: https://gingerpeople.com

**Commerce model:** retailer_routed

## Executive summary

The single biggest commercial leak is the explicit FAQ admission "We do not sell our products directly to consumers" sitting alongside add-to-cart buttons and a broken /cart (404) — a contradictory buy path that destroys trust at the moment of highest intent. Shoppers who click "Add to Cart" anywhere on the site hit a dead end, and those who read the FAQs learn the store never intended to sell direct; the two signals cancel each other out and send buyers nowhere.

Compounding this, the "Where to Buy" retailer-routing experience is a thin Destini locator page with no copy, no urgency, and no curated online-retailer links — meaning shoppers who do want to buy online must self-navigate to Amazon or Walmart with no guidance. Meanwhile, the homepage and collection pages surface 20+ SKUs with no use-case framing (nausea relief vs. cooking vs. wellness shots), making it hard for a first-time visitor to know which product solves their problem, and new SKUs like GIN GINS® Mandarin Orange and Lemon Ginger Chews carry only 2 reviews each, offering no social proof to convert curious browsers.

The store's strengths are real: a world's #1 selling ginger candy claim, powerful testimonials ("Life Saver," "Life Changing Remedy," "Saved My Life") tied to specific products, a broad portfolio spanning candy, shots, juices, and wellness lozenges, and a clear "10x more ginger than leading brands" differentiator. Resolving the buy-path contradiction and building a need-first merchandising layer on top of this credibility would unlock meaningful revenue from the organic and paid traffic already landing on the site.

## Proposed experiments

### exp-2c0a57e8f4ac - Resolve the broken /cart 404 and clarify the buy path sitewide

**Pillar:** Conversion
**Affected surface:** Cart page
**URL:** https://gingerpeople.com/cart
**Evidence:** `runs/gingerpeople-com/screenshots/cart_cart.png`
**Hypothesis:** Replacing broken add-to-cart buttons with clear 'Buy on Amazon / Find in Store' CTAs — consistent with the retailer-routed model — will eliminate the trust-destroying dead end and increase retailer click-through.
**Primary change:** Remove or redirect all add-to-cart buttons to a retailer selection modal (Amazon, Walmart, iHerb); fix or remove the /cart route.
**Primary KPI:** Retailer click-through rate
**Decision rule:** Ship if retailer CTR increases ≥15% over 3 weeks at 95% confidence.
**Expected lift:** +15-25%
**Confidence:** 90%

### exp-bf03cf6a2284 - Replace the thin 'Where to Buy' locator page with a curated online-retailer hub

**Pillar:** Conversion
**Affected surface:** Where to Buy page
**URL:** https://gingerpeople.com/where-to-buy-the-ginger-people-products
**Evidence:** `runs/gingerpeople-com/screenshots/content_where-to-buy-the-ginger-people-products.png`
**Hypothesis:** A page that leads with prominent 'Buy Now on Amazon / Walmart / iHerb' buttons above the store locator — with product-specific deep links for top SKUs like GIN GINS® Original and Ginger Rescue® Lozenges — will convert more high-intent visitors than a blank locator widget.
**Primary change:** Add a top section with logo-badged retailer buttons and direct product links before the Destini widget.
**Primary KPI:** Retailer click-through rate from Where to Buy page
**Decision rule:** Ship if click-through to any retailer increases ≥20% vs. current widget-only baseline.
**Expected lift:** +20-35%
**Confidence:** 85%

### exp-8e8cd11b7332 - Add a 'Nausea & Wellness' use-case landing page to capture high-intent symptom search traffic

**Pillar:** Acquisition
**Affected surface:** New landing page
**URL:** https://gingerpeople.com/products/ginger-rescue-soft-ginger-lozenges/
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-turmeric-latte-mix.png`
**Hypothesis:** A dedicated '/nausea-relief' page grouping Ginger Rescue® Lozenges (Extra Strength 800mg and Regular Strength 425mg), Ginger Rescue® Tablets, and GIN GINS® with the 'For nausea, motion sickness & indigestion' benefit headline will capture symptom-driven search traffic and route it directly to the highest-converting retailer links.
**Primary change:** Build a use-case landing page with symptom-first copy, product comparison table, and retailer buy buttons.
**Primary KPI:** Organic sessions to page + retailer CTR
**Decision rule:** Ship if page drives ≥500 organic sessions/month within 60 days and retailer CTR exceeds 10%.
**Expected lift:** +10-18%
**Confidence:** 75%

### exp-0f5261561646 - Surface the FAQ 'We do not sell directly' answer prominently to stop buy-path confusion

**Pillar:** Conversion
**Affected surface:** FAQs page
**URL:** https://gingerpeople.com/faqs
**Evidence:** `runs/gingerpeople-com/screenshots/content_faqs.png`
**Hypothesis:** Adding a persistent sitewide banner or homepage callout that mirrors this FAQ answer — 'Shop our products on Amazon, Walmart & more' — will reduce pogo-sticking from confused shoppers and increase direct retailer referrals.
**Primary change:** Add a sticky header bar or homepage hero CTA directing visitors to online retailers, consistent with the FAQ statement.
**Primary KPI:** Bounce rate on homepage + retailer CTR
**Decision rule:** Ship if bounce rate drops ≥5 percentage points and retailer CTR lifts ≥10% over 2 weeks.
**Expected lift:** +10-15%
**Confidence:** 82%

### exp-7bd67a7c4c0a - Introduce a 'Ginger Wellness Starter Kit' bundle to lift AOV on Amazon/retailer referrals

**Pillar:** AOV
**Affected surface:** Homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-turmeric-latte-mix.png`
**Hypothesis:** The homepage already promotes a 'ginger & turmeric gift set' linking to Amazon. Expanding this into a prominently merchandised 'Starter Kit' section — pairing GIN GINS® Original Ginger Chews + Ginger Rescue® Lozenges + Organic Ginger Juice — with a single Amazon bundle link will increase average order value on referred purchases.
**Primary change:** Create a dedicated homepage bundle section with a curated 3-product kit and a direct Amazon bundle or multi-ASIN link.
**Primary KPI:** Average units per referred Amazon order
**Decision rule:** Ship if bundle page CTR exceeds single-product CTR by ≥15% over 4 weeks.
**Expected lift:** +12-20%
**Confidence:** 70%

### exp-95f1e60a1b71 - Seed social proof on zero-review and low-review new SKUs to accelerate conversion

**Pillar:** Conversion
**Affected surface:** Product page – GIN GINS® Mandarin Orange / Lemon Ginger Chews
**URL:** https://gingerpeople.com/products/gin-gins-mandarin-orange-ginger-chews/
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-ginger-juice.png`
**Hypothesis:** GIN GINS® Mandarin Orange and Lemon Ginger Chews each have only 2 reviews; Ginger Soother® Elderberry and Extra Strength Gingerades have 0. Running a post-purchase review request email for buyers of these SKUs via Amazon's 'Request a Review' tool will build social proof and lift conversion on these pages.
**Primary change:** Launch targeted review-request campaigns for all SKUs with fewer than 5 reviews; display review count prominently on product pages.
**Primary KPI:** Review count on target SKUs + product page conversion rate
**Decision rule:** Ship if target SKUs reach ≥10 reviews within 60 days and page conversion lifts ≥8%.
**Expected lift:** +8-14%
**Confidence:** 72%

### exp-4d019489214d - Build a 'Daily Ginger Routine' reorder/subscription prompt for Ginger Juice and Ginger Shots

**Pillar:** Retention
**Affected surface:** Product page – Organic Ginger Juice
**URL:** https://gingerpeople.com/products/organic-ginger-juice/
**Evidence:** `runs/gingerpeople-com/screenshots/product_the-ginger-people-products.png`
**Hypothesis:** Organic Ginger Juice has a 2-month use window after opening, creating a natural replenishment cycle. Adding a 'Subscribe & Save on Amazon' or 'Set a Reminder to Reorder' prompt on the product page — tied to the 2-month freshness window — will increase repeat purchase rate for the juice and shots range.
**Primary change:** Add a replenishment CTA ('Reorder in 7 weeks') with a direct Amazon Subscribe & Save link on Organic Ginger Juice and Ginger Shots product pages.
**Primary KPI:** Repeat purchase rate (Amazon Subscribe & Save enrollments)
**Decision rule:** Ship if Subscribe & Save enrollment rate exceeds 5% of referred clicks within 30 days.
**Expected lift:** +10-18%
**Confidence:** 68%

### exp-3700eb80a59f - Reframe collection pages around need states, not product format

**Pillar:** Acquisition
**Affected surface:** Collection – Ginger Candy
**URL:** https://gingerpeople.com/product_category/ginger-candy
**Evidence:** `runs/gingerpeople-com/screenshots/collection_product-category-ginger-candy.png`
**Hypothesis:** Adding need-state filter tags ('Nausea Relief,' 'On-the-Go Energy,' 'Pregnancy Wellness') above the product grid will help symptom-driven visitors find the right SKU faster, reducing bounce and increasing retailer click-through.
**Primary change:** Add benefit/use-case filter tags to the ginger candy collection page header and product cards.
**Primary KPI:** Collection page bounce rate + retailer CTR
**Decision rule:** Ship if bounce rate drops ≥8 percentage points and retailer CTR lifts ≥10% over 3 weeks.
**Expected lift:** +8-15%
**Confidence:** 65%

### exp-46a2aa438e33 - Leverage 'Life Saver' pregnancy testimonial as a dedicated acquisition hook for prenatal audience

**Pillar:** Acquisition
**Affected surface:** Homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-turmeric-latte-mix.png`
**Hypothesis:** A dedicated '/pregnancy-nausea' landing page featuring this testimonial, GIN GINS® Original Ginger Chews, and Ginger Rescue® Lozenges — targeted via paid social to pregnant women — will outperform generic product pages for this high-LTV segment.
**Primary change:** Build a '/pregnancy-nausea' landing page with the TTBS testimonial, product recommendations, and retailer buy links; run Meta/Pinterest ads targeting pregnancy audiences.
**Primary KPI:** Cost per retailer click from paid campaigns
**Decision rule:** Ship if cost per retailer click is ≤$1.50 and CTR ≥2% over a 2-week paid test.
**Expected lift:** +15-25%
**Confidence:** 72%

### exp-4a402db01e2c - Fix mobile page speed (Lighthouse 33/100) to reduce bounce on mobile product pages

**Pillar:** Performance
**Affected surface:** Homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** Compressing and lazy-loading the homepage product grid images (20+ 1024px PNGs) will improve mobile LCP, reduce bounce rate on mobile, and increase the share of mobile visitors who reach a retailer CTA.
**Primary change:** Convert homepage product grid images to WebP, add lazy loading, and defer non-critical scripts.
**Primary KPI:** Mobile Lighthouse score + mobile bounce rate
**Decision rule:** Ship if mobile Lighthouse score reaches ≥55 and mobile bounce rate drops ≥5 percentage points.
**Expected lift:** +6-10%
**Confidence:** 78%

## Competitor analysis

| Competitor | Domain | Positioning | What they make easier | Store edge | Pattern to adapt |
|---|---|---|---|---|---|
| Prince of Peace | popus.com | Affordable Asian-heritage ginger chews in multiple fruit flavors (mango, lychee, lemon, blood orange) | Variety pack bundles let shoppers try all flavors in one purchase | Lower price point (~$3.99/4oz) drives impulse and repeat buys | Flavor variety pack prominently featured as hero product to reduce decision fatigue |
| Chimes Gourmet | chimesgourmet.com | Ayurvedic-inspired ginger chews with functional add-ins (ashwagandha, reishi, fresh java ginger) | Clear 'Candy That Works™' tagline instantly communicates wellness benefit | Functional ingredient callouts (mg dosages) appeal to health-conscious shoppers | Lead with specific mg claims and functional benefit headlines on product tiles |
| Lovely Candy Co. | lovelycandystore.com | Clean-label ginger chews (non-GMO, gluten-free, no HFCS) with real Indonesian ginger | Concise 'free-from' badge list on product page removes ingredient anxiety instantly | Calorie-per-piece callout (15 cal) targets diet-conscious and GLP-1 medication users | Add per-piece calorie and ginger-content stats directly on product card thumbnails |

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