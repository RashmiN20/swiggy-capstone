import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

# Author: Rashmi Nagaraja (bitsom_ba_2511847)
# Part C: score the cuisines for catalog investment.
# Ranks 12 cuisines by a weighted z-score, checks the top three under other
# weights and writes outputs/part_c_scores.csv and part_c_results.txt.

import pandas as pd
from helpers import fmt
from part_a import load_and_clean
from part_b import cuisine_table

# (w_mean_orders, w_mean_rating, w_restaurants)
BASE = (0.50, 0.30, -0.20)
ALTERNATIVES = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def z_score(column):
    """Show how many standard deviations each value is from the column mean."""
    return (column - column.mean()) / column.std()


def score_table(cuisines, weights):
    """Score every cuisine with the given weights and sort from highest to lowest."""
    w_orders, w_rating, w_restaurants = weights
    table = pd.DataFrame({
        "z_mean_orders": z_score(cuisines["mean_orders"]),
        "z_mean_rating": z_score(cuisines["mean_rating"]),
        "z_restaurants": z_score(cuisines["restaurants"]),
    })
    table["score"] = (w_orders * table["z_mean_orders"]
                      + w_rating * table["z_mean_rating"]
                      + w_restaurants * table["z_restaurants"])
    return table.sort_values(by="score", ascending=False)


if __name__ == "__main__":
    tier1, _ = load_and_clean()
    cuisines = cuisine_table(tier1)

    base = score_table(cuisines, BASE)
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    picks = list(base.index[:3])
    res = {}
    for i in range(3):
        res[f"pick_{i + 1}"] = picks[i]
    for i in range(3):
        res[f"pick_{i + 1}_score"] = base["score"].iloc[i]

    alternative_tops = []
    for name, weights in ALTERNATIVES.items():
        top3 = list(score_table(cuisines, weights).index[:3])
        alternative_tops.append(top3)
        res[f"top3_{name}"] = "; ".join(top3)

    stable = [p for p in picks if all(p in top3 for top3 in alternative_tops)]
    res["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    res["count_stable_in_all_four"] = len(stable)

    text = "".join(f"{key} = {fmt(value)}\n" for key, value in res.items())
    with open("outputs/part_c_results.txt", "w") as f:
        f.write(text)
    print(text)
