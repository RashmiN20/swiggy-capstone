# Part C recommendation

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

## (a) Recommended cuisines

Invest more in the catalog for these three cuisines:

| Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

## (b) How stable are the picks?

| Weight set | Top three |
|---|---|
| demand | Biryani; North Indian; South Indian |
| quality | Desserts; Bakery; Biryani |
| headroom | Biryani; Mughlai; Bakery |

Only **Biryani** is stable across all four weight sets. South Indian is in the top three under the demand weights but not under quality or headroom. Among the alternative sets, Mughlai appears under headroom only.

**Action:** fund Biryani now. Treat South Indian and Mughlai as conditional, starting with a small onboarding pilot and reviewing the results before scaling.

## (c) Gap between third and fourth

The gap between third place (Mughlai, 0.2326) and fourth (Desserts, 0.2063) is 0.2326 − 0.2063 = **0.0263**, so third place is a close call.

## (d) Caveat and limitation

- **Caveat:** high orders in a cuisine do not prove that adding restaurants will add orders; correlation is not causation.
- **Limitation:** the data is a single monthly snapshot of listings, so it shows no trend or seasonal pattern.
