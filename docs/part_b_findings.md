# Part B findings

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

## (a) Total orders and orders per restaurant

North Indian is first by total orders (**97609**), while Biryani is first by mean orders per restaurant (**590.3534**). They differ because North Indian has 192 restaurants against Biryani's 116, so its total is larger even though each of its restaurants receives fewer orders on average.

## (b) Leading price tier and best cell

| Measure | Leader | Mean orders |
|---|---|---|
| Price tier | Mid | 433.1409 |
| Cuisine-and-price cell (at least 10 restaurants) | Biryani \| Mid | 627.2469 |

## (c) Test 1: Premium against Mid

- **H0:** mean orders of Premium ≥ mean orders of Mid
- **H1:** mean orders of Premium < mean orders of Mid
- **Alpha:** 0.05
- **Means:** Premium 325.3695, Mid 433.1409
- **p-value (one-tailed):** below 0.0001 (printed as 0.0000)
- **Decision:** reject H0

The claim that premium restaurants are where the volume is does not hold. A **Type I error** would mean concluding that Premium restaurants receive fewer orders when they do not, and wrongly shifting investment from Premium to Mid.

## (d) Test 2: Pizza against Mughlai

- **H0:** mean orders of Pizza ≥ mean orders of Mughlai
- **H1:** mean orders of Pizza < mean orders of Mughlai
- **Alpha:** 0.05
- **Means:** Pizza 332.1134, Mughlai 332.2267
- **p-value (one-tailed):** 0.4979
- **Decision:** fail to reject H0

This is not proof that Pizza does at least as well as Mughlai, or that the two are equal; the data simply gives no evidence that Pizza is lower. A **Type II error** would mean that Pizza really does receive fewer orders and we missed it, so it could receive investment it does not merit.

## (e) Lurking variable

Cuisine mix is a possible lurking variable: 36 of the 45 Luxe restaurants are Continental, so the low Luxe orders may reflect cuisine rather than price. These results show correlation, not causation.
