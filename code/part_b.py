import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

# Author: Rashmi Nagaraja (bitsom_ba_2511847)
# Part B: find where orders come from and test two claims.
# Builds the cuisine, price-tier and cell tables, runs two Welch t-tests and
# writes the three part_b CSV files and outputs/part_b_results.txt.

import pandas as pd
from helpers import fmt, welch_test
from part_a import load_and_clean

ALPHA = 0.05


def cuisine_table(df):
    """Summarise restaurants, orders and rating per cuisine, sorted by total orders (used by Part C)."""
    table = pd.DataFrame({
        "restaurants": df.groupby("cuisine")["monthly_orders"].count(),
        "total_orders": df.groupby("cuisine")["monthly_orders"].sum().astype(int),
        "mean_orders": df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df.groupby("cuisine")["rating"].mean(),
    })
    return table.sort_values(by="total_orders", ascending=False)


def tier_table(df):
    """Summarise restaurants and orders per price tier, sorted by mean orders."""
    table = pd.DataFrame({
        "restaurants": df.groupby("price_tier")["monthly_orders"].count(),
        "total_orders": df.groupby("price_tier")["monthly_orders"].sum().astype(int),
        "mean_orders": df.groupby("price_tier")["monthly_orders"].mean(),
    })
    return table.sort_values(by="mean_orders", ascending=False)


def cell_table(df):
    """Average orders per cuisine-and-price cell, keeping cells with at least 10 restaurants."""
    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    table = pd.DataFrame({
        "restaurants": df.groupby("cell")["monthly_orders"].count(),
        "mean_orders": df.groupby("cell")["monthly_orders"].mean(),
    })
    table = table[table["restaurants"] >= 10]
    return table.sort_values(by="mean_orders", ascending=False)


def orders_where(df, column, value):
    """Return the monthly orders of rows where a column equals a value (input for the t-tests)."""
    return df[df[column] == value]["monthly_orders"]


if __name__ == "__main__":
    tier1, _ = load_and_clean()
    cuisines = cuisine_table(tier1)
    tiers = tier_table(tier1)
    cells = cell_table(tier1)

    cuisines.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tiers.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cells.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisines.sort_values(by="mean_orders", ascending=False)
    res = {
        "top_cuisine_by_total_orders": cuisines.index[0],
        "top_cuisine_total_orders": int(cuisines["total_orders"].iloc[0]),
        "top_cuisine_by_mean_orders": by_mean.index[0],
        "top_cuisine_mean_orders": by_mean["mean_orders"].iloc[0],
        "top_price_tier_by_mean_orders": tiers.index[0],
    }
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res[f"mean_orders_{name}"] = tiers.loc[name, "mean_orders"]
    res["cells_with_10_or_more"] = len(cells)
    res["best_cell"] = cells.index[0]
    res["best_cell_mean_orders"] = cells["mean_orders"].iloc[0]

    tests = [
        ("test1", orders_where(tier1, "price_tier", "Premium"), orders_where(tier1, "price_tier", "Mid")),
        ("test2", orders_where(tier1, "cuisine", "Pizza"), orders_where(tier1, "cuisine", "Mughlai")),
    ]
    for label, a, b in tests:
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        res[f"{label}_mean_a"] = mean_a
        res[f"{label}_mean_b"] = mean_b
        res[f"{label}_t"] = t
        res[f"{label}_df"] = dof
        res[f"{label}_p_one_tail"] = p
        res[f"{label}_reject_h0"] = "yes" if p < ALPHA else "no"

    text = "".join(f"{key} = {fmt(value)}\n" for key, value in res.items())
    with open("outputs/part_b_results.txt", "w") as f:
        f.write(text)
    print(text)
