# Verification log

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

## Claims from the guided reply

| # | Claim from guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | Biryani has the highest mean orders (590.3534). | outputs/part_b_results.txt: top_cuisine_by_mean_orders = Biryani, top_cuisine_mean_orders = 590.3534 | supported |
| 2 | Biryani is in the top three under all four weight sets. | outputs/part_c_results.txt: stable_in_all_four = Biryani | supported |
| 3 | South Indian is in the top three under the base and demand weights only. | outputs/part_c_results.txt: pick_2 = South Indian; listed in top3_demand, not in top3_quality or top3_headroom | supported |
| 4 | Mughlai is 0.0263 ahead of fourth-placed Desserts. | outputs/part_c_scores.csv: Mughlai 0.2326, Desserts 0.2063; 0.2326 − 0.2063 = 0.0263 | supported |
| 5 | Mid averages more orders than Premium (433.1409 against 325.3695). | outputs/part_b_results.txt: test1_mean_a = 325.3695, test1_mean_b = 433.1409, test1_reject_h0 = yes | supported |

## Defects found across the two replies

1. **Baseline:** it recommended Korean, Vietnamese and Mexican cuisines. None of them is among the 12 cuisines in outputs/part_b_cuisine_table.csv, so our numbers do not support the recommendation.
2. **Baseline:** it quoted growth figures of 17x (Korean), 6x (Vietnamese) and 3.7x (Mexican). None of these appears in our files or grounding pack.
3. **Guided:** it linked the defect counts to the eight Tier-1 cities. The counts in outputs/part_a_results.txt cover all cities, before scoping, and the grounding pack did not say so.

## Baseline against guided

Without our data, the assistant recommended Korean, Vietnamese and Mexican cuisines on the basis of external trends. With the grounding pack, it recommended Biryani, South Indian and Mughlai using our scores, and marked only Biryani as firm. The pack did not change the basic form of a three-cuisine answer with a confidence rating, and it did not prevent every error, as the Tier-1 wording shows.
