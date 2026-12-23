import sys
sys.path.insert(0, ".")

# Author: Rashmi Nagaraja (bitsom_ba_2511847)
# Part A: load, fingerprint and clean the restaurant data.
# Applies the seven pinned cleaning rules and writes outputs/fingerprint.txt
# and outputs/part_a_results.txt.

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

RAW_PATH = "data/restaurants_raw.csv"
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(text):
    """Trim and title-case a city name, mapping old or alternate names to one spelling."""
    key = text.strip().lower()
    return CITY_SYNONYMS.get(key, key.title())


def clean_cuisine(text):
    """Make cuisine spellings consistent (spaces, hyphens and capital letters)."""
    return text.strip().lower().replace("-", " ").replace("fastfood", "fast food").title()


def clean_chain(text):
    """Convert the Yes/No spellings to 1 (chain) or 0 (not a chain)."""
    return 1 if text.strip().lower() in ("yes", "y") else 0


def price_tier(price):
    """Place a price for two (INR) into Budget, Mid, Premium or Luxe."""
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def load_and_clean():
    """Apply the seven cleaning rules in order; return the Tier-1 table and Part A results."""
    res = {}
    raw = load_csv(RAW_PATH)
    res["raw_rows"] = len(raw)

    # 1. duplicates
    df = drop_exact_duplicates(raw).copy()
    res["duplicate_rows"] = len(raw) - len(df)
    res["rows_after_dedupe"] = len(df)

    # 2. count defects before changing anything
    res["blank_rating"] = int(df["rating"].isna().sum())
    res["impossible_rating"] = int((df["rating"] > 5).sum())
    res["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    res["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    res["distinct_city_spellings_before"] = count_distinct(df["city"])
    res["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # 3. standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    res["distinct_city_after"] = count_distinct(df["city"])
    res["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # 4. impossible values -> median of valid values (all cities)
    bad_rating = df["rating"] > 5
    bad_price = df["price_for_two"] > 3000
    bad_orders = df["monthly_orders"] < 0
    res["median_valid_rating"] = float(df.loc[df["rating"] <= 5, "rating"].median())
    res["median_valid_price"] = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    res["median_valid_orders"] = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())
    df["price_for_two"] = df["price_for_two"].astype(float)
    df["monthly_orders"] = df["monthly_orders"].astype(float)
    df.loc[bad_rating, "rating"] = res["median_valid_rating"]
    df.loc[bad_price, "price_for_two"] = res["median_valid_price"]
    df.loc[bad_orders, "monthly_orders"] = res["median_valid_orders"]

    # 5. blank ratings -> mean of non-blank ratings
    res["mean_rating_observed"] = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(res["mean_rating_observed"])

    # 6. Tier-1 scope
    tier1 = df[df["city"].isin(TIER1)].copy()
    res["tier1_rows"] = len(tier1)
    res["tier2_rows_excluded"] = len(df) - len(tier1)

    # 7. price tier
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    res["chain_restaurants"] = int(tier1["is_chain"].sum())
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res[f"tier_{name}"] = int((tier1["price_tier"] == name).sum())
    total = float(tier1["monthly_orders"].sum())
    res["total_monthly_orders"] = int(total) if total.is_integer() else total
    res["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    res["mean_rating_clean"] = float(tier1["rating"].mean())
    return tier1, res


if __name__ == "__main__":
    raw = load_csv(RAW_PATH)
    fingerprint = (f"restaurants_raw.csv rows = {len(raw)}\n"
                   f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n"
                   f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(fingerprint)
    print(fingerprint)

    _, results = load_and_clean()
    text = "".join(f"{key} = {fmt(value)}\n" for key, value in results.items())
    with open("outputs/part_a_results.txt", "w") as f:
        f.write(text)
    print(text)

    # Needed for the data dictionary (not a results key)
    deduped = drop_exact_duplicates(raw)
    print("is_chain values not exactly Yes/No:", int((~deduped["is_chain"].isin(["Yes", "No"])).sum()))