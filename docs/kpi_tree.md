# KPI tree

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

**North Star:** monthly orders across Tier-1 listings (`total_monthly_orders`) = **480255**
**Owner:** Category lead

**Decomposition:** `tier1_rows × mean_monthly_orders` = 1257 × 382.0644 = 480254.95 (differs from 480255 only by rounding)

## Influencing metrics

| Metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Listed restaurants | `tier1_rows` | 1257 | At a constant average, each added listing increases total orders. | Restaurant onboarding manager |
| Average orders per restaurant | mean of `monthly_orders` | 382.0644 | Stronger demand per listing raises the total without adding restaurants. | Growth marketing manager |
| Mid-tier share | `tier_Mid / tier1_rows` = 582 / 1257 | 0.4630 | Mid-tier restaurants average the most orders, so their share shapes the overall average. | Category pricing manager |
| Biryani orders per restaurant | `mean_orders`, Biryani | 590.3534 | Higher demand in the leading cuisine by orders per restaurant lifts the overall average. | Cuisine category manager |

## Guardrails

| Metric | Formula | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Mean rating | `mean_rating_clean` | 4.0872 | Rapid onboarding could admit lower-quality restaurants. | Restaurant quality manager |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 | 0.1949 | A focus on volume could favour chains at the expense of independents. | Partnerships manager |
| Blank-rating share (all cities) | `blank_rating / rows_after_dedupe` = 109 / 1620 | 0.0673 | A wave of new listings could leave more restaurants without ratings. | Catalog data manager |

## Type of analysis

This tree is **descriptive**: it shows where orders stand today. Part C adds a prescriptive step by scoring cuisines to recommend where to invest.
