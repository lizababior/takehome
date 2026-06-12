# Qosmic audit: https://zenrojas.com

**Commerce model:** dtc_transacting

## Executive summary

The single biggest commercial leak at Zen Rojas is inventory: four of the eight teas in the /collections/teas catalogue — Premium Sencha, Heartburn Organic Tea, Organic Sleep Tea, and Unwind Organic Tea — are sold out with no back-in-stock capture, meaning high-intent shoppers who land on the store's core wellness SKUs leave empty-handed and are never recovered. This is compounded by a homepage that leads with the $8 Mug rather than the tea catalogue, burying the brand's actual value proposition behind an accessory.

Secondary leaks compound the problem. The free-shipping threshold ($30, per the FAQ) is never surfaced in the cart or on product pages, leaving an easy AOV lever untouched. The store's most powerful trust asset — "Proudly Veteran-Owned and family operated, ethically sourced from Australia" — is buried on the About page and absent from the buy path. With only 4 reviews on the mug and no visible review counts on tea PDPs, social proof is too thin to convert skeptical first-time buyers.

The brand's strengths are real: a clear wellness positioning across four distinct need-states (Sleep, Immunity, Energy, Digestion), an existing "Frequently Bought Together" bundle widget, sampler SKUs starting at $2, and a veteran-owned story that differentiates in a crowded tea market. Fixing the sold-out recovery flow, reordering the homepage around need-state tea discovery, and surfacing the shipping threshold in-cart could meaningfully lift both conversion rate and AOV within a single sprint.

## Proposed experiments

### exp-215229fff093 - Add back-in-stock email capture to all sold-out tea PDPs

**Pillar:** Conversion
**Affected surface:** Tea Collection Page
**URL:** https://zenrojas.com/collections/teas
**Evidence:** `runs/zenrojas-com/screenshots/product_products-tea-seeper.png`
**Hypothesis:** Shoppers landing on sold-out wellness tea PDPs (Sleep, Sencha, Heartburn, Unwind) have high purchase intent but no recovery path. Adding a 'Notify Me' email capture will convert lost visits into a warm re-engagement list and recover sales when stock returns.
**Primary change:** Deploy a back-in-stock notify-me form on all four sold-out tea PDPs replacing the inactive 'Sold Out' button.
**Primary KPI:** Email capture rate on sold-out PDPs
**Decision rule:** Ship if captured emails convert to purchases at ≥10% when restocked, measured over first restock cycle.
**Expected lift:** +15-25%
**Confidence:** 85%

### exp-c9af6d5196a3 - Reorder homepage hero to lead with need-state tea discovery, not the mug

**Pillar:** Conversion
**Affected surface:** Homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** The homepage currently opens on the $8 Mug PDP, bypassing the brand's core tea catalogue and the four need-state entry points (Sleep, Immunity, Energy, Digestion). Leading with need-state tea discovery will better match visitor intent and increase add-to-cart on higher-margin tea SKUs.
**Primary change:** Replace the homepage hero with a need-state selector (Sleep / Immunity / Energy / Digestion) linking to the relevant tea PDPs, and move the mug to an accessories section below the fold.
**Primary KPI:** Homepage-to-tea-PDP click-through rate
**Decision rule:** Ship if tea PDP CTR from homepage increases ≥20% and overall session-to-cart rate improves vs. control.
**Expected lift:** +10-18%
**Confidence:** 78%

### exp-43f5a0e39eb5 - Surface free-shipping threshold progress bar in cart

**Pillar:** AOV
**Affected surface:** Cart
**URL:** https://zenrojas.com/cart
**Evidence:** `runs/zenrojas-com/screenshots/cart_cart.png`
**Hypothesis:** The $30 free-shipping threshold exists (per FAQ) but is never shown in the cart. A progress bar showing 'Add $X more for free shipping' will nudge shoppers to add a second tea or accessory to qualify, lifting AOV.
**Primary change:** Add a free-shipping progress bar to the cart drawer/page showing distance to the $30 threshold, with a 'You might also like' row featuring the Tea Infuser ($5) or Tea Bags ($5).
**Primary KPI:** Average order value
**Decision rule:** Ship if AOV increases ≥$2.50 and cart-to-checkout rate holds within 2pp of control.
**Expected lift:** +8-14%
**Confidence:** 80%

### exp-1daac1e2dd9f - Promote the Starter Kit bundle (Mug + Infuser + Sampler) as a named gift set

**Pillar:** AOV
**Affected surface:** Homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** The store already surfaces a Mug + Infuser bundle ($13) via 'Frequently Bought Together', but it lacks a named gift-set identity or sampler inclusion. Packaging Mug + Infuser + Tea Bag Sampler as a 'Zen Starter Kit' at a slight discount (~$17 vs. $18 à la carte) will increase bundle attach rate and AOV.
**Primary change:** Create a dedicated 'Zen Starter Kit' bundle product (Mug + Infuser + Tea Bag Sampler) at $17, featured on the homepage and in the cart upsell row.
**Primary KPI:** Bundle attach rate / AOV
**Decision rule:** Ship if bundle accounts for ≥15% of orders and AOV lifts ≥$3 vs. control within 30 days.
**Expected lift:** +12-20%
**Confidence:** 72%

### exp-3fab581bbc8d - Add a tea subscription option to in-stock tea PDPs

**Pillar:** Retention
**Affected surface:** Tea Collection Page
**URL:** https://zenrojas.com/collections/teas
**Evidence:** `runs/zenrojas-com/screenshots/collection_collections-teas.png`
**Hypothesis:** Organic loose-leaf tea is a consumable with a natural replenishment cycle. Offering a subscribe-and-save option (e.g. 10% off, every 30/60 days) on in-stock SKUs like Bodyguard Organic Tea ($13) and Organic Black Tea ($8) will convert one-time buyers into recurring revenue.
**Primary change:** Add subscribe-and-save toggle (10% discount, 30/60-day cadence) to all in-stock tea PDPs, with a brief 'Never run out' message.
**Primary KPI:** Subscription opt-in rate / repeat purchase rate
**Decision rule:** Ship if subscription opt-in rate exceeds 8% of tea PDP add-to-carts within 60 days.
**Expected lift:** +20-35%
**Confidence:** 70%

### exp-b267c9b8bcec - Surface the Veteran-Owned trust story in the buying box on all PDPs

**Pillar:** Conversion
**Affected surface:** Product Page — Zen Rojas Mug
**URL:** https://zenrojas.com/products/zen-rojas-mug
**Evidence:** `runs/zenrojas-com/screenshots/product_products-zen-rojas-mug.png`
**Hypothesis:** The Veteran-Owned, family-operated, Australia-sourced story is a strong differentiator but is only visible on the About page. Adding a one-line trust badge ('Veteran-Owned · Family Operated · Sourced from Australia') directly beneath the Add to Cart button on all PDPs will reduce purchase hesitation for first-time buyers.
**Primary change:** Add a 3-icon trust bar (Veteran-Owned, Family Operated, Ethically Sourced from Australia) to the buying box on all PDPs, below the ATC button.
**Primary KPI:** PDP-to-cart conversion rate
**Decision rule:** Ship if PDP add-to-cart rate improves ≥5% vs. control over 21 days.
**Expected lift:** +5-10%
**Confidence:** 74%

### exp-9ac1ad89528e - Create need-state landing pages for paid/social acquisition (e.g. 'Best Tea for Sleep')

**Pillar:** Acquisition
**Affected surface:** Content Page
**URL:** https://zenrojas.com/pages/aboutus
**Evidence:** `runs/zenrojas-com/screenshots/content_pages-aboutus.png`
**Hypothesis:** Zen Rojas has four clearly defined wellness need-states (Sleep, Immunity, Energy, Digestion) but no dedicated landing pages for paid search or social campaigns. Building a 'Best Organic Tea for Sleep' landing page anchored to the Organic Sleep Tea (when restocked) and sampler will improve paid traffic quality and lower CAC.
**Primary change:** Build one need-state landing page per pillar (Sleep, Immunity, Energy, Digestion) with benefit copy, the relevant tea PDP CTA, and a sampler upsell, optimised for 'organic [condition] tea' search terms.
**Primary KPI:** Paid traffic conversion rate / CAC
**Decision rule:** Ship if landing page conversion rate exceeds the current collection page rate by ≥15% in a 4-week paid test.
**Expected lift:** +15-25%
**Confidence:** 68%

### exp-c5c636779ef2 - Add a post-purchase reorder prompt and ritual-building email sequence

**Pillar:** Retention
**Affected surface:** Cart
**URL:** https://zenrojas.com/cart
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** With a 2-year shelf life and a 6-month freshness window once opened (per FAQ), tea buyers have a predictable reorder window. A post-purchase email sequence at day 25 ('Running low? Reorder your blend') with a one-click reorder link will recover lapsed buyers before they switch brands.
**Primary change:** Build a 3-email post-purchase sequence (day 7 ritual tips, day 20 'how's your tea?', day 25 reorder prompt with 10% loyalty discount) triggered from first purchase.
**Primary KPI:** 30/60-day repeat purchase rate
**Decision rule:** Ship if 60-day repeat purchase rate lifts ≥5pp vs. non-email cohort.
**Expected lift:** +15-30%
**Confidence:** 72%

### exp-39b98bb6a6f8 - Fix mobile page speed to reduce bounce on tea PDPs

**Pillar:** Performance
**Affected surface:** Homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** A mobile Lighthouse score of 59/100 creates meaningful friction for the social and paid audiences most likely to discover Zen Rojas on mobile. Improving to ≥75 (via image format optimisation — the store uses .heic files — and deferring non-critical scripts) will reduce bounce and increase PDP engagement.
**Primary change:** Convert all .heic product images to WebP/AVIF, lazy-load below-fold images, and defer third-party chat/review scripts.
**Primary KPI:** Mobile bounce rate / mobile session-to-cart rate
**Decision rule:** Ship if mobile Lighthouse score reaches ≥75 and mobile bounce rate drops ≥5pp.
**Expected lift:** +6-12%
**Confidence:** 76%

### exp-89bb3b054e7f - Add structured data (Product JSON-LD) to tea PDPs to unlock Google rich results

**Pillar:** Acquisition
**Affected surface:** Product Page — Tea Bags
**URL:** https://zenrojas.com/products/tea-bags
**Evidence:** `runs/zenrojas-com/screenshots/product_products-tea-bags.png`
**Hypothesis:** Without Product JSON-LD (name, price, availability, review aggregate), Zen Rojas cannot appear in Google's rich product results for high-intent queries like 'organic sleep tea'. Adding schema to all in-stock tea PDPs will improve organic click-through rate from search.
**Primary change:** Add Product JSON-LD schema (name, price, availability, brand, aggregateRating) to all tea PDPs via Shopify theme or a schema app.
**Primary KPI:** Organic search CTR on tea PDPs
**Decision rule:** Ship if Google Search Console shows rich result impressions within 30 days of indexing and CTR improves ≥10% vs. pre-implementation baseline.
**Expected lift:** +8-15%
**Confidence:** 71%

## Competitor analysis

| Competitor | Domain | Positioning | What they make easier | Store edge | Pattern to adapt |
|---|---|---|---|---|---|
| Numi Organic Tea | numitea.com | Fair Trade, sustainably sourced premium organic blends with social mission | Clear functional categories (sleep, immunity) with bagged and loose options | Veteran-owned story and small-batch ritual focus vs. Numi's mass-market scale | Prominent Fair Trade and certification badges on every product card |
| Full Leaf Tea Company | fullleafteacompany.com | 150+ organic loose leaf wellness teas with subscription and quiz-based discovery | Tea quiz funnels shoppers to right blend; subscription saves on reorders | Curated ritual-driven blends vs. Full Leaf's overwhelming SKU volume | Interactive 'find your tea' quiz to reduce decision fatigue at entry |
| Traditional Medicinals | traditionalmedicinals.com | Clinically credible herbal wellness teas backed by plant science and herbalists | Symptom-first navigation (sleep, digestion, calm) with ingredient transparency | Loose leaf ritual experience and veteran identity vs. Traditional Medicinals' clinical/bagged focus | Benefit-led homepage headlines tied directly to specific health outcomes |
| Arbor Teas | arborteas.com | Sustainability-first organic loose leaf sourced for quality and eco packaging | Bulk loose leaf options with compostable packaging reduce friction for eco buyers | Veteran-owned mission narrative and wellness ritual angle vs. Arbor's pure sustainability pitch | Sourcing origin story prominently linked from each product page |

## Technical checks

| Check | Status | Detail |
|---|---|---|
| SSL Certificate | Fail | TLS handshake failed: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local |
| HTTPS Redirect | Pass | Final scheme: https. |
| Sitemap | Pass | /sitemap.xml present. |
| Robots.txt | Pass | /robots.txt present. |
| Critical Pages Loading | Pass | All 9 crawled surfaces returned 2xx/3xx. |
| Meta Tags | Pass | title=1, description=1. |
| Structured Data | Warn | No JSON-LD on homepage. |
| Favicon | Warn | No favicon link or /favicon.ico. |
| Mobile-Friendly | Pass | viewport meta present. |
| Page Speed Mobile | Warn | Lighthouse performance 59/100. |
| Page Speed Desktop | Warn | Lighthouse performance 86/100. |
| Broken Links | Pass | No broken links among crawled + 15 sampled. |
| Image Optimization | Warn | Not measured by Lighthouse. |
| Cookie/Privacy | Warn | Privacy linked; consent: not detected. |
| Checkout Reachable | Pass | /cart reachable (HTTP 200). |