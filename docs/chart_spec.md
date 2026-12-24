# Chart specification

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

## Chart 1: Which cuisines score highest for investment?
- **Type and rule:** horizontal bar chart sorted by score, because this is a comparison across categories.
- **Axes:** x is investment score (no unit; weighted z-scores); y is cuisine.
- **Baseline:** zero, with negative scores extending left. Bar length then matches the value (lie factor 1).
- **Colour:** one blue for the three picks and grey for the rest, a colour-blind-friendly contrast. Label Biryani "stable" and South Indian and Mughlai "conditional".

Source: `outputs/part_c_scores.csv`

| Cuisine | Score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 2: Is demand per restaurant high where listings are few?
- **Type and rule:** scatter plot, because this shows the relationship between two numeric measures.
- **Axes:** x is number of restaurants (count); y is mean monthly orders per restaurant (orders). Each point is a labelled cuisine.
- **Baseline:** both axes start at zero so that distances are not exaggerated, although a scatter plot does not strictly require it.
- **Colour:** blue for the three picks and grey for the rest; no rainbow.

Source: `outputs/part_b_cuisine_table.csv`

| Cuisine | Restaurants | Mean orders |
|---|---|---|
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Bakery | 70 | 242.1571 |
| North Indian | 192 | 508.3802 |
| Pizza | 97 | 332.1134 |
| Healthy Bowls | 56 | 150.2679 |
| Fast Food | 155 | 465.7677 |
| Street Food | 72 | 282.4583 |
| Chinese | 141 | 380.2979 |
| Continental | 65 | 160.9846 |

## Chart 3: Which price tier receives the most orders per restaurant?
- **Type and rule:** vertical bar chart in price order, because this is a comparison across ordered categories.
- **Axes:** x is price tier (price for two: Budget below INR 300, Mid INR 300 to 599, Premium INR 600 to 999, Luxe INR 1000 or more); y is mean monthly orders per restaurant (orders).
- **Baseline:** zero, because a cut axis would exaggerate the gaps (lie factor above 1).
- **Colour:** one blue hue, with saturation increasing from Budget to Luxe to show the order of the tiers.

Source: `outputs/part_b_tier_table.csv`

| Price tier | Restaurants | Mean orders |
|---|---|---|
| Budget | 427 | 361.4941 |
| Mid | 582 | 433.1409 |
| Premium | 203 | 325.3695 |
| Luxe | 45 | 172.4222 |

## Dashboard
Use a tiled layout so that no chart hides another: Chart 1 across the top, with Charts 2 and 3 side by side below. Chart 1 acts as the filter: selecting a cuisine highlights its point in Chart 2 and restricts Chart 3 to that cuisine's restaurants. The reader gets a cuisine filter with a clear "all cuisines" reset; the tables above show the unfiltered view.
