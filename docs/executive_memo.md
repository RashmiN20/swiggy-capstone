# Memo: Which three cuisines should we invest in next?

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

**To:** Swiggy category lead

## Problem
We must choose three cuisines for further catalog investment. Total orders alone favour crowded cuisines: North Indian leads with 97609 orders, but across 192 restaurants. We therefore scored demand per restaurant, rating and crowding.

## Challenge
The raw data contained 45 duplicate rows, 109 blank ratings, impossible values and inconsistent spellings, all addressed through documented rules. The ranking also shifts with the weights chosen, so not every pick is equally secure.

## Resolution
We recommend **Biryani, South Indian and Mughlai**, with differing confidence.

| Cuisine | Score | Orders per restaurant | Confidence |
|---|---|---|---|
| Biryani | 0.8050 | 590.3534 | Firm: top three under all four weight sets |
| South Indian | 0.3730 | 442.5410 | Conditional |
| Mughlai | 0.2326 | 332.2267 | Conditional: only 0.0263 ahead of Desserts |

Invest in Biryani now and test the other two through small pilots. Premium pricing should not be treated as a route to volume: Premium restaurants average 325.3695 orders against 433.1409 for Mid. Why this happens: cause unknown.

## Caveat
These findings rest on a single month and show association, not cause. Further months, or evidence that new listings do not add orders, could change the recommendation.

## Next step
The restaurant onboarding manager should present a Biryani onboarding plan and pilot designs for South Indian and Mughlai by **15 January 2027**.
