# Qosmic audit: https://zenrojas.com

**Commerce model:** dtc_transacting

## Executive summary

Zen Rojas faces a significant commercial leak due to the lack of clear product differentiation and bundling opportunities, which could enhance average order value (AOV). The store offers a variety of tea products and accessories, but the absence of curated bundles or kits that combine these items into cohesive offerings limits potential upsell opportunities. This is compounded by the fact that some products, like the Tea Seeper, are sold out, which could frustrate customers looking to purchase complete sets or gifts.

Secondary leaks include the absence of a subscription model for recurring purchases, which could improve customer retention by encouraging repeat orders. Additionally, the store's technical performance is hindered by a failed SSL certificate and suboptimal mobile page speed, which could deter potential customers from completing purchases.

Despite these challenges, Zen Rojas benefits from strong trust signals such as being veteran-owned and offering 100% organic products. By addressing the commercial and technical issues, the store can leverage its unique brand story and product quality to drive higher conversion rates and customer loyalty.

## Proposed experiments

### exp-d51182bceada - Introduce Product Bundles to Increase AOV

**Pillar:** AOV
**Affected surface:** homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** Creating product bundles that combine complementary items like the Zen Rojas Mug and Tea Infuser will encourage customers to purchase more items per transaction, increasing the average order value.
**Primary change:** Add curated product bundles to the homepage and product pages.
**Primary KPI:** Average Order Value
**Decision rule:** If AOV increases by at least 10% over 4 weeks, implement bundles permanently.
**Expected lift:** +10-15%
**Confidence:** 85%

### exp-982daba0816a - Highlight Subscription Benefits on Product Pages

**Pillar:** Retention
**Affected surface:** product
**URL:** https://zenrojas.com/products/tea-bags
**Evidence:** `runs/zenrojas-com/screenshots/content_pages-faqs.png`
**Hypothesis:** Highlighting the benefits of a subscription model for teas on product pages will increase customer retention by providing a convenient way for customers to receive their favorite teas regularly.
**Primary change:** Introduce a subscription option on product pages for recurring tea deliveries.
**Primary KPI:** Customer Retention Rate
**Decision rule:** If subscription sign-ups reach 5% of total sales within 3 months, expand the model to more products.
**Expected lift:** +5-10%
**Confidence:** 80%

### exp-a6d2449fae99 - Enhance Mobile Page Speed for Better Conversion

**Pillar:** Performance
**Affected surface:** homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** Improving mobile page speed will reduce bounce rates and increase conversion rates by providing a smoother user experience.
**Primary change:** Optimize images and scripts to improve mobile page speed.
**Primary KPI:** Conversion Rate
**Decision rule:** If mobile conversion rate increases by 5% within 2 months, continue optimizing other pages.
**Expected lift:** +5-8%
**Confidence:** 75%

### exp-d0f2e843c277 - Fix SSL Certificate to Build Trust

**Pillar:** Performance
**Affected surface:** homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** Fixing the SSL certificate will increase customer trust and reduce cart abandonment rates.
**Primary change:** Resolve SSL certificate issues to ensure secure transactions.
**Primary KPI:** Cart Abandonment Rate
**Decision rule:** If cart abandonment decreases by 10% within 1 month, maintain SSL monitoring.
**Expected lift:** -10-15%
**Confidence:** 90%

### exp-ee8de4af1c2e - Create a Dedicated Landing Page for Best Sellers

**Pillar:** Acquisition
**Affected surface:** collection
**URL:** https://zenrojas.com/collections/best-sellers
**Evidence:** `runs/zenrojas-com/screenshots/collection_collections-best-sellers.png`
**Hypothesis:** A dedicated landing page for best sellers will attract new customers by showcasing popular products and driving targeted traffic.
**Primary change:** Design a best sellers landing page with targeted SEO keywords.
**Primary KPI:** New Customer Acquisition
**Decision rule:** If traffic to the best sellers page increases by 20% in 3 months, expand SEO efforts to other collections.
**Expected lift:** +15-20%
**Confidence:** 85%

### exp-dfeca9cf3957 - Highlight Free Shipping Threshold on Product Pages

**Pillar:** Conversion
**Affected surface:** product
**URL:** https://zenrojas.com/products/tea-bags
**Evidence:** `runs/zenrojas-com/screenshots/product_products-tea-bags.png`
**Hypothesis:** Highlighting the free shipping threshold on product pages will encourage customers to add more items to their cart to qualify for free shipping, thus increasing conversion rates.
**Primary change:** Add a banner on product pages indicating the free shipping threshold.
**Primary KPI:** Conversion Rate
**Decision rule:** If conversion rate increases by 5% within 2 months, keep the banner permanently.
**Expected lift:** +5-7%
**Confidence:** 80%

### exp-e9e1f05a033b - Promote Veteran-Owned and Family Operated Story

**Pillar:** Acquisition
**Affected surface:** content
**URL:** https://zenrojas.com/pages/faqs
**Evidence:** `runs/zenrojas-com/screenshots/content_pages-faqs.png`
**Hypothesis:** Promoting the veteran-owned and family-operated story will resonate with customers and increase brand loyalty, attracting new customers who value these attributes.
**Primary change:** Feature the brand story prominently on the homepage and marketing materials.
**Primary KPI:** Brand Engagement
**Decision rule:** If brand engagement metrics increase by 10% in 3 months, continue highlighting the story in campaigns.
**Expected lift:** +10-12%
**Confidence:** 85%

### exp-a9871abcc76a - Address Sold Out Products to Improve Inventory Management

**Pillar:** Conversion
**Affected surface:** product
**URL:** https://zenrojas.com/products/tea-seeper
**Evidence:** `runs/zenrojas-com/screenshots/product_products-tea-seeper.png`
**Hypothesis:** Addressing sold-out products by improving inventory management will reduce customer frustration and improve conversion rates.
**Primary change:** Implement a back-in-stock notification system for sold-out products.
**Primary KPI:** Conversion Rate
**Decision rule:** If conversion rate for previously sold-out products increases by 5% within 2 months, expand the system to all products.
**Expected lift:** +5-8%
**Confidence:** 75%

### exp-e56bb6f3fd8d - Add JSON-LD for Better SEO

**Pillar:** Performance
**Affected surface:** homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** Adding JSON-LD structured data will improve search engine visibility and drive more organic traffic to the site.
**Primary change:** Implement JSON-LD structured data on the homepage.
**Primary KPI:** Organic Traffic
**Decision rule:** If organic traffic increases by 10% within 3 months, apply JSON-LD to other key pages.
**Expected lift:** +10-15%
**Confidence:** 80%

### exp-e64dc445bed8 - Introduce a Loyalty Program to Encourage Repeat Purchases

**Pillar:** Retention
**Affected surface:** homepage
**URL:** https://zenrojas.com
**Evidence:** `runs/zenrojas-com/screenshots/homepage_home.png`
**Hypothesis:** A loyalty program will incentivize repeat purchases by rewarding customers for their continued patronage.
**Primary change:** Launch a points-based loyalty program for repeat customers.
**Primary KPI:** Repeat Purchase Rate
**Decision rule:** If repeat purchase rate increases by 10% within 6 months, expand the program with more rewards.
**Expected lift:** +10-15%
**Confidence:** 85%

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