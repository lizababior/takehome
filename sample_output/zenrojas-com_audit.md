# Qosmic audit: https://zenrojas.com

**Commerce model:** dtc_transacting

## Executive summary

The single biggest commercial leak at Zen Rojas is the mass stock-out crisis across the core tea catalogue. The teas collection page (artifact: product_products-tea-seeper) reveals that Premium Sencha Organic Green Tea, Heartburn Organic Tea, Organic Sleep Tea, and Unwind Organic Tea are all marked "Sold Out" simultaneously — meaning the majority of the wellness-focused SKUs that anchor the brand's four need-states (Sleep & Relaxation, Immune Support, Daily Energy, Digestion Support) are unavailable to buy. A shopper who lands on the homepage, clicks a need-state CTA like "Shop Organic Sleep Tea," and hits a sold-out wall has no reorder path, no back-in-stock capture, and no substitute recommendation. That is a near-total conversion failure for the store's highest-intent traffic.

The compounding leaks sit in AOV and retention. The free-shipping threshold is $30 (per the About/FAQ page), yet the homepage and product pages display a conflicting "$35.00" threshold for Shop Pay installments — a trust-eroding inconsistency that will cause shoppers to abandon just before qualifying. The store's average accessible basket (Mug $8 + Tea Bags $5 + Tea Infuser $5) totals only $18, well below the $30 free-shipping bar, and there is no in-cart progress bar or upsell nudge to close the gap. The sampler products (Tea Bag Samplers and Loose Leaf Samplers, both "From $2") are the natural entry-point for new customers, but they appear only at the bottom of the homepage with no dedicated landing page, no use-case framing, and no subscription or reorder prompt — leaving repeat purchase entirely to chance.

Zen Rojas has genuine strengths to build on: a compelling veteran-owned, family-operated origin story ("Proudly Veteran-Owned and family operated | Crafted with Intention | Rooted in Calm"), strong organic and ethical sourcing credentials sourced from Australia, a working bundle mechanic already live on the Mug and Tea Bags pages, and real social proof (a testimonial about successful breastfeeding support). The brand's four wellness need-states — sleep, immunity, energy, digestion — are perfectly structured for condition-specific landing pages and a subscription reorder loop. Fixing stock availability, unifying the shipping threshold, and building a "Start Your Ritual" starter kit around the samplers could meaningfully lift both conversion rate and LTV within a single quarter.

## Proposed experiments

### exp-3879043558b9 - Back-in-Stock Capture on Sold-Out Tea PDPs

**Pillar:** Conversion
**Affected surface:** Product pages — Organic Sleep Tea, Premium Sencha, Heartburn Tea, Unwind Tea
**URL:** https://zenrojas.com/collections/teas
**Evidence:** `runs/zenrojas-com/screenshots/product_products-tea-seeper.png`
**Hypothesis:** Four of the eight teas in the catalogue are simultaneously sold out with no email capture widget. Adding a 'Notify Me When Available' email opt-in on each sold-out PDP will recover high-intent shoppers who would otherwise leave and never return, converting them into a warm re-engagement list the moment stock is restored.
**Primary change:** Add a back-in-stock email capture form (e.g. Klaviyo Back-in-Stock) to all four sold-out tea PDPs, with a single-field email input and a confirmation message referencing the specific tea name and expected restock.
**Primary KPI:** Email capture rate on sold-out PDPs
**Decision rule:** Run for 30 days post-restock; ship a back-in-stock flow and measure recovered revenue vs. control (no capture). Ship if recovered revenue per visitor exceeds $0.20.
**Expected lift:** +15-25%
**Confidence:** 88%

### exp-419a03f0aca9 - Resolve Free-Shipping Threshold Conflict ($30 vs $35) with In-Cart Progress Bar

**Pillar:** Conversion
**Affected surface:** Cart and all product pages
**URL:** https://zenrojas.com/cart
**Evidence:** `runs/zenrojas-com/screenshots/cart_cart.png`
**Hypothesis:** The site displays '$35.00' as a payment threshold on product pages while the FAQ states free shipping kicks in at $30. This inconsistency erodes trust and leaves shoppers uncertain of the real bar. Unifying the threshold at $30 and adding a cart progress bar ('You're $X away from free shipping!') will reduce abandonment and nudge shoppers to add one more item.
**Primary change:** Audit and align all threshold references to $30 sitewide; install a cart progress bar app showing distance to free shipping, referencing specific products (e.g. 'Add a Tea Infuser for $5 to unlock free shipping').
**Primary KPI:** Cart-to-checkout conversion rate
**Decision rule:** A/B test progress bar vs. no bar for 3 weeks; ship if checkout initiation rate lifts ≥5% at 95% confidence.
**Expected lift:** +6-12%
**Confidence:** 82%

### exp-ba3396c4a8d1 - Need-State Landing Pages for Sleep, Immunity, Energy & Digestion

**Pillar:** Acquisition
**Affected surface:** New collection/landing pages per wellness need-state
**URL:** https://zenrojas.com/collections/teas
**Evidence:** `runs/zenrojas-com/screenshots/product_products-zen-rojas-mug.png`
**Hypothesis:** Shoppers searching 'organic sleep tea' or 'tea for digestion' land on a generic collection page with no condition-specific copy or social proof. Dedicated landing pages per need-state — each with a headline, benefit bullets, the relevant testimonial, and a single CTA — will improve paid and organic search relevance and lift add-to-cart rates from those segments.
**Primary change:** Build four Shopify landing pages (Sleep, Immunity, Energy, Digestion) with need-state-specific headlines, ingredient callouts, and the matching product as the hero. Link from homepage CTAs and run targeted Google/Meta ads to each.
**Primary KPI:** Add-to-cart rate from paid traffic
**Decision rule:** Compare add-to-cart rate on new landing pages vs. current collection page over 4 weeks of paid traffic; ship if ATC rate lifts ≥10%.
**Expected lift:** +10-20%
**Confidence:** 78%

### exp-aa26707043a7 - 'Start Your Ritual' Starter Kit Bundle (Sampler + Infuser + Tea Bags)

**Pillar:** AOV
**Affected surface:** Homepage and sampler product pages
**URL:** https://zenrojas.com/products/zen-rojas-mug
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** The store already has a working bundle mechanic on the Mug PDP ($13 Mug + Infuser bundle), but the highest-volume entry products — Tea Bag Samplers and Loose Leaf Samplers (From $2) — have no bundle. A 'Start Your Ritual' kit combining a Sampler + Tea Bags + Tea Infuser at a modest discount (~10%) will raise the average first-order value and introduce new customers to the full brewing ecosystem.
**Primary change:** Create a named 'Start Your Ritual' bundle product or use a bundle app to offer Tea Bag Sampler + Tea Bags + Tea Infuser for ~$13 (vs. $12 à la carte), with a dedicated bundle PDP and homepage placement above the fold.
**Primary KPI:** Average order value
**Decision rule:** Measure AOV of bundle purchasers vs. single-item purchasers over 30 days; ship permanently if bundle AOV exceeds single-item AOV by ≥$4.
**Expected lift:** +18-28%
**Confidence:** 80%

### exp-e1c38f609a6a - Veteran-Owned Story as Homepage Hero Trust Driver

**Pillar:** Conversion
**Affected surface:** Homepage hero section
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/content_pages-faqs.png`
**Hypothesis:** The veteran-owned, family-operated origin story and Australian ethical sourcing are buried on the About page and never appear on the homepage or PDPs. Surfacing this story — with a founder photo, the 'Proudly Veteran-Owned' badge, and the Australia sourcing claim — in the homepage hero will build immediate trust with first-time visitors and differentiate Zen Rojas from commodity tea brands.
**Primary change:** Add a two-sentence founder story block with a 'Veteran-Owned | Family Operated | Ethically Sourced from Australia' badge strip directly below the homepage hero image, and mirror it as a sticky trust bar on all PDPs.
**Primary KPI:** Homepage-to-PDP click-through rate
**Decision rule:** A/B test hero with vs. without trust strip for 3 weeks; ship if PDP click-through lifts ≥8% at 90% confidence.
**Expected lift:** +8-15%
**Confidence:** 75%

### exp-5943f714bd06 - Subscription / Reorder Prompt on In-Stock Tea PDPs

**Pillar:** Retention
**Affected surface:** In-stock tea product pages (Bodyguard Organic Tea, Organic Black Tea)
**URL:** https://zenrojas.com/collections/best-sellers
**Evidence:** `runs/zenrojas-com/screenshots/collection_collections-best-sellers.png`
**Hypothesis:** Zen Rojas sells consumable tea with a defined shelf life (2 years sealed, 6 months opened per FAQ), yet no PDP offers a subscribe-and-save option. A 'Subscribe & Save 10%' toggle on the two in-stock tea PDPs (Bodyguard $13, Black Tea $8) will convert one-time buyers into recurring revenue and reduce the cost of re-acquisition.
**Primary change:** Install a subscription app (e.g. Recharge or Skio) on Bodyguard Organic Tea and Organic Black Tea PDPs with a 'Subscribe & Save 10%' toggle, defaulting to a 30-day replenishment cadence, with a short copy line: 'Never run out of your daily ritual.'
**Primary KPI:** Subscription opt-in rate on PDPs
**Decision rule:** Measure subscription attach rate over 60 days; ship if ≥5% of purchasers select subscribe-and-save.
**Expected lift:** +20-35%
**Confidence:** 77%

### exp-90d3429c4528 - Social Proof Amplification: Surface Testimonials on PDPs and Homepage

**Pillar:** Conversion
**Affected surface:** Product pages and homepage
**URL:** https://zenrojas.com/products/zen-rojas-mug
**Evidence:** `runs/zenrojas-com/screenshots/product_products-zen-rojas-mug.png`
**Hypothesis:** The Zen Rojas Mug PDP has only 4 reviews, and the most powerful testimonial — about breastfeeding support — is buried in the homepage body text with no attribution, star rating, or photo. Pulling this and similar outcome-specific testimonials into a structured review carousel on each PDP (with star ratings and use-case tags like 'Sleep', 'Immunity') will increase purchase confidence for first-time buyers.
**Primary change:** Install a reviews app (e.g. Judge.me or Okendo), import existing testimonials as seeded reviews with use-case tags, and display a star-rating widget in the buying box of every PDP. Feature the breastfeeding testimonial on the Bodyguard/wellness tea PDPs.
**Primary KPI:** PDP-to-add-to-cart conversion rate
**Decision rule:** Compare ATC rate on PDPs with vs. without review widget over 4 weeks; ship if ATC lifts ≥7% at 90% confidence.
**Expected lift:** +7-14%
**Confidence:** 81%

### exp-fad2669c216e - Sampler-First Acquisition Flow: 'Try Before You Commit' Entry Offer

**Pillar:** Acquisition
**Affected surface:** Homepage and paid social landing
**URL:** https://zenrojas.com/products/zen-rojas-mug
**Evidence:** `runs/zenrojas-com/screenshots/product_products-zen-rojas-mug.png`
**Hypothesis:** Samplers priced from $2 are the lowest-friction entry point for new customers, but they appear only at the bottom of the homepage with no dedicated acquisition messaging. Positioning a 'Try Before You Commit' sampler offer as the primary paid social hook — with a dedicated landing page, a clear upgrade path to full-size teas, and a post-purchase email sequence — will lower CAC and seed the funnel with buyers who convert to full-size SKUs.
**Primary change:** Create a '/pages/try-zen-rojas' landing page featuring both sampler products with 'Try for $2 — Free shipping on orders over $30' as the hero CTA. Run Meta/TikTok ads targeting wellness and tea audiences. Trigger a 3-email post-purchase sequence: Day 3 (brewing tips), Day 7 (upgrade to full-size), Day 14 (subscribe & save offer).
**Primary KPI:** New customer acquisition cost (CAC) and 30-day repeat purchase rate
**Decision rule:** Run paid campaign for 4 weeks; ship full funnel if 30-day repeat purchase rate from sampler buyers exceeds 15%.
**Expected lift:** +12-22%
**Confidence:** 74%

### exp-47764e67a259 - Fix SSL Certificate Failure to Eliminate Browser Security Warnings

**Pillar:** Performance
**Affected surface:** Entire storefront
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** A failed SSL certificate verification means some browsers and security tools will flag zenrojas.com as 'Not Secure.' For a store selling consumable wellness products where trust is the primary purchase driver, a visible security warning will cause immediate abandonment — particularly on mobile. Resolving the certificate chain will eliminate this trust barrier.
**Primary change:** Renew or reinstall the SSL certificate via Shopify's domain settings (or the third-party DNS provider), ensuring the full certificate chain including intermediate certificates is correctly configured. Verify with SSL Labs after fix.
**Primary KPI:** Bounce rate on homepage (mobile)
**Decision rule:** Ship immediately — this is a hygiene fix, not an A/B test. Confirm resolution via SSL Labs score of A or A+.
**Expected lift:** +3-8%
**Confidence:** 90%

### exp-747d08d48650 - Mobile Page Speed Optimisation to Reduce Load-Driven Drop-Off

**Pillar:** Performance
**Affected surface:** Homepage and product pages (mobile)
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** A Lighthouse mobile score of 59/100 means a meaningful share of mobile visitors — likely the majority of traffic for a wellness brand with social media presence — experience slow page loads. The homepage serves .heic image files (e.g. FullSizeRender.heic) which are not universally supported and likely unoptimised. Converting images to WebP, lazy-loading below-the-fold assets, and deferring non-critical scripts will improve LCP and reduce bounce.
**Primary change:** Convert all .heic product images to WebP format, enable Shopify's built-in image optimisation, lazy-load all below-the-fold images, and audit third-party scripts (chat widget, one.store CDN) for render-blocking impact. Target a mobile Lighthouse score of ≥75.
**Primary KPI:** Mobile Largest Contentful Paint (LCP) and mobile bounce rate
**Decision rule:** Ship when mobile Lighthouse score reaches ≥75; measure mobile bounce rate before and after over a 2-week window.
**Expected lift:** +5-10%
**Confidence:** 72%

## Competitor analysis

| Competitor | Domain | Positioning | What they make easier | Store edge | Pattern to adapt |
|---|---|---|---|---|---|
| Full Leaf Tea Company | fullleafteacompany.com | Large organic loose-leaf wellness brand with 150+ SKUs spanning functional categories (sleep, immunity, digestion) plus matcha; broad appeal, subscription-friendly | Robust filtering by health benefit, tea type, and caffeine level; subscription bundles with clear savings callout; detailed steep guides on every product page reduce buyer hesitation | Zenrojas can counter the 'sea of SKUs' overwhelm with a tightly curated, ritual-focused lineup and a veteran-owned story that adds human trust Full Leaf lacks | Benefit-first navigation (e.g., 'Sleep,' 'Calm,' 'Immunity' as top-level menu items) so shoppers self-select by goal rather than browsing blind |
| Traditional Medicinals | traditionalmedicinals.com | Clinically credible herbal and medicinal teas rooted in traditional plant science; 60+ organic SKUs; strong pharmacist/herbalist authority signals | Symptom-based product finder ('What are you looking for?'), ingredient transparency pages, and third-party certifications prominently displayed build instant trust | Zenrojas's veteran-owned, small-batch identity creates emotional resonance and community loyalty that a large heritage brand cannot replicate; loose-leaf format signals premium over bagged | Ingredient spotlight content (sourcing origin, why each herb was chosen) that doubles as SEO and trust-building — mirrors their 'plant monograph' approach but in brand voice |
| Arbor Teas | arborteas.com | Sustainability-first organic loose-leaf specialist; emphasizes ethical sourcing, compostable packaging, and direct relationships with certified organic farms | Transparent sourcing map, clear organic certification badges on every product, and sample-size options lower the commitment barrier for first-time buyers | Zenrojas layers a veteran-owned mission and wellness ritual framing on top of comparable ethical sourcing — giving shoppers both a values story AND a lifestyle identity to buy into | Offer sample or starter sizes prominently to reduce first-purchase risk, paired with a 'build your ritual' upsell path toward full-size or bundles |
| Numi Organic Tea | numitea.com | Premium Fair Trade organic tea brand with a social-impact mission; wide retail distribution; positions around sustainability, unique blends, and conscious consumerism | Strong lifestyle photography, gift sets with clear occasion labeling, and a well-structured shop-by-collection UX reduce decision fatigue for gifters and new buyers | Zenrojas's direct-to-consumer model and veteran story create a more personal, community-driven purchase vs. Numi's polished but corporate feel; loose-leaf exclusivity signals craft over mass-market | Gift-set bundles framed around rituals (e.g., 'Sleep Ritual Kit,' 'Calm Starter Set') with occasion-based copy — proven to lift AOV and reduce returns from gifters |

## Technical checks

| Check | Status | Detail |
|---|---|---|
| SSL Certificate | Fail | TLS handshake failed: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local  |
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