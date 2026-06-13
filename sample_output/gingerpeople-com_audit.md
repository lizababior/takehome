# Qosmic audit: https://gingerpeople.com

**Commerce model:** retailer_routed

## Executive summary

The Ginger People store's biggest commercial leak is the absence of a direct-to-consumer transaction path, as evidenced by the 404 error on the cart page. This forces potential buyers to seek alternative purchasing options, likely leading to lost sales and reduced customer retention. The lack of a functional cart undermines the store's ability to convert high-intent visitors into customers directly on the site.

Secondary leaks include the absence of clear retailer handoff links on product pages, which could guide users to purchase locations, and the lack of bundled product offerings that could increase average order value. Additionally, the store's mobile page speed is critically low, potentially deterring mobile users from engaging with the site.

Despite these issues, the store benefits from strong trust signals such as 'Organic', 'Non-GMO', and 'Vegan' certifications, which can be leveraged in marketing to enhance brand credibility. By addressing the cart functionality and optimizing the buy path, the store could significantly improve conversion rates and customer satisfaction.

## Proposed experiments

### exp-4f10a2e1cb77 - Fix the Broken Cart Page

**Pillar:** Conversion
**Affected surface:** cart
**URL:** https://gingerpeople.com/cart
**Evidence:** `runs/gingerpeople-com/screenshots/cart_cart.png`
**Hypothesis:** Fixing the cart page will enable direct transactions, increasing conversion rates.
**Primary change:** Repair the cart page to allow users to add products and proceed to checkout.
**Primary KPI:** Conversion Rate
**Decision rule:** If conversion rate increases by 10% within a month, consider the fix successful.
**Expected lift:** +10-15%
**Confidence:** 90%

### exp-f2e448bdf06b - Enhance Product Pages with Retailer Links

**Pillar:** Conversion
**Affected surface:** product
**URL:** https://gingerpeople.com/products/turmeric-latte-mix/
**Evidence:** `runs/gingerpeople-com/screenshots/content_faqs.png`
**Hypothesis:** Adding clear retailer links on product pages will guide users to purchase locations, improving conversion rates.
**Primary change:** Include 'Where to Buy' links on each product page.
**Primary KPI:** Click-through Rate to Retailers
**Decision rule:** If click-through rate to retailers increases by 20% in two weeks, expand to all products.
**Expected lift:** +20-25%
**Confidence:** 85%

### exp-8a6a81c937bd - Introduce Product Bundles

**Pillar:** AOV
**Affected surface:** homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** Offering product bundles will increase the average order value by encouraging customers to purchase more items at once.
**Primary change:** Create bundles of complementary products, such as ginger chews and ginger juice.
**Primary KPI:** Average Order Value
**Decision rule:** If AOV increases by 15% over a month, continue offering bundles.
**Expected lift:** +15-20%
**Confidence:** 80%

### exp-4ceb038bc539 - Optimize Mobile Page Speed

**Pillar:** Performance
**Affected surface:** homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** Improving mobile page speed will reduce bounce rates and increase user engagement.
**Primary change:** Optimize images and scripts to improve mobile loading speed.
**Primary KPI:** Bounce Rate
**Decision rule:** If bounce rate decreases by 10% within a month, consider the optimization successful.
**Expected lift:** -10-15%
**Confidence:** 75%

### exp-3fc337a29b74 - Leverage Trust Signals in Marketing

**Pillar:** Acquisition
**Affected surface:** product
**URL:** https://gingerpeople.com/the-ginger-people-products
**Evidence:** `runs/gingerpeople-com/screenshots/product_the-ginger-people-products.png`
**Hypothesis:** Highlighting trust signals in marketing campaigns will attract health-conscious consumers, increasing site traffic.
**Primary change:** Create targeted ads emphasizing 'Organic', 'Non-GMO', 'Gluten Free', and 'Vegan' certifications.
**Primary KPI:** Site Traffic
**Decision rule:** If site traffic increases by 20% in a month, continue the campaign.
**Expected lift:** +20-25%
**Confidence:** 85%

### exp-2b8b45999558 - Create a Subscription Model for Ginger Products

**Pillar:** Retention
**Affected surface:** product
**URL:** https://gingerpeople.com/products/ginger-juice
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-ginger-juice.png`
**Hypothesis:** Offering a subscription model for popular products like Ginger Juice will increase customer retention and lifetime value.
**Primary change:** Introduce a subscription option for Ginger Juice with a discount for recurring orders.
**Primary KPI:** Customer Retention Rate
**Decision rule:** If retention rate increases by 15% over three months, expand to other products.
**Expected lift:** +15-20%
**Confidence:** 80%

### exp-d6053d73af19 - Develop Use-Case Specific Landing Pages

**Pillar:** Acquisition
**Affected surface:** homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** Creating landing pages for specific use-cases (e.g., nausea relief, energy boost) will attract targeted traffic and improve conversion rates.
**Primary change:** Design landing pages focused on specific health benefits of ginger products.
**Primary KPI:** Conversion Rate
**Decision rule:** If conversion rate on these pages is 20% higher than the site average, expand the strategy.
**Expected lift:** +20-25%
**Confidence:** 85%

### exp-9c06aa1f5298 - Implement a Loyalty Program

**Pillar:** Retention
**Affected surface:** homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** A loyalty program will incentivize repeat purchases, increasing customer lifetime value.
**Primary change:** Launch a points-based loyalty program rewarding repeat purchases and referrals.
**Primary KPI:** Repeat Purchase Rate
**Decision rule:** If repeat purchase rate increases by 10% in six months, continue the program.
**Expected lift:** +10-15%
**Confidence:** 80%

### exp-6a3112836dad - Improve Desktop Page Speed

**Pillar:** Performance
**Affected surface:** homepage
**URL:** https://gingerpeople.com
**Evidence:** `runs/gingerpeople-com/screenshots/homepage_home.png`
**Hypothesis:** Enhancing desktop page speed will improve user experience and reduce bounce rates.
**Primary change:** Optimize desktop site elements for faster loading times.
**Primary KPI:** Bounce Rate
**Decision rule:** If bounce rate decreases by 10% within a month, consider the optimization successful.
**Expected lift:** -10-15%
**Confidence:** 75%

### exp-97645274f510 - Highlight Customer Reviews on Product Pages

**Pillar:** Conversion
**Affected surface:** product
**URL:** https://gingerpeople.com/products/ginger-juice
**Evidence:** `runs/gingerpeople-com/screenshots/product_products-ginger-juice.png`
**Hypothesis:** Displaying customer reviews prominently on product pages will increase trust and conversion rates.
**Primary change:** Feature customer reviews at the top of product pages.
**Primary KPI:** Conversion Rate
**Decision rule:** If conversion rate increases by 10% in a month, continue featuring reviews prominently.
**Expected lift:** +10-15%
**Confidence:** 85%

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