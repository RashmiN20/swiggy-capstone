# Grounding pack

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

## Grounding data
The data is synthetic: one monthly snapshot of restaurant listings. Money is in INR.

| # | Fact | Source file |
|---|---|---|
| 1 | The analysis covers 1257 listings in eight Tier-1 cities, with 480255 monthly orders (mean 382.0644 per restaurant). | outputs/part_a_results.txt |
| 2 | Cleaning removed 45 duplicate rows and found 109 blank ratings, 14 impossible ratings, 13 impossible prices and 13 negative order counts. | outputs/part_a_results.txt |
| 3 | North Indian is first by total orders (97609); Biryani is first by mean orders (590.3534). | outputs/part_b_results.txt |
| 4 | Mid is the leading price tier by mean orders (433.1409); the best cell is Biryani, Mid (627.2469). | outputs/part_b_results.txt |
| 5 | Premium restaurants average fewer orders than Mid (325.3695 against 433.1409; one-tailed p below 0.0001). | outputs/part_b_results.txt |
| 6 | There is no evidence that Pizza averages fewer orders than Mughlai (p = 0.4979); this does not prove they are equal. | outputs/part_b_results.txt |
| 7 | Score = 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, across 12 cuisines. | code/part_c.py |
| 8 | Biryani: score 0.8050, mean orders 590.3534, mean rating 4.1004, 116 restaurants. | outputs/part_c_scores.csv, outputs/part_b_cuisine_table.csv |
| 9 | South Indian: score 0.3730, mean orders 442.5410, mean rating 4.1838, 122 restaurants. | outputs/part_c_scores.csv, outputs/part_b_cuisine_table.csv |
| 10 | Mughlai: score 0.2326, mean orders 332.2267, mean rating 4.2032, 75 restaurants. | outputs/part_c_scores.csv, outputs/part_b_cuisine_table.csv |
| 11 | Desserts is fourth with a score of 0.2063, 0.0263 behind Mughlai. | outputs/part_c_scores.csv |
| 12 | Top three by weight set: demand = Biryani, North Indian, South Indian; quality = Desserts, Bakery, Biryani; headroom = Biryani, Mughlai, Bakery. Only Biryani is in all four, including the base set. | outputs/part_c_results.txt |

## Decision guidelines
1. Rank cuisines by the investment score, not by total orders, which favour cuisines with many restaurants.
2. Call a pick firm only if it is in the top three under all four weight sets; otherwise call it conditional and suggest a small pilot.
3. Treat a difference as real only when the stated test gives p below 0.05. Failing to reject is not proof of equality.
4. Never recommend on one number alone; consider mean orders, mean rating, restaurant count and stability together.
5. Treat a small score gap, such as third against fourth, as a close call.
