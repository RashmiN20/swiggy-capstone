# Swiggy Restaurant Catalog Decision Pack

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

Which cuisines and price tiers drive order volume across the Tier-1 cities, and which three cuisines deserve more catalog investment? The data is synthetic.

## Run order (from the repository root)
    pip install -r requirements.txt
    python3 generate_data.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

## Fingerprint
    restaurants_raw.csv rows = 1665
    sum of monthly_orders = 538485
    sum of price_for_two = 800700

## Why each cleaning rule is reasonable

1. **Duplicates:** 45 exact copies were removed, as each would have counted the same orders twice.
2. **Counting defects first:** this records the scale of each problem before any value is altered.
3. **Standardising text:** 24 city spellings and 21 cuisine spellings became 12 of each, so no group is split.
4. **Median replacement:** 14 ratings, 13 prices and 13 order counts were impossible; the median resists extremes and the rows are kept.
5. **Filling blank ratings:** 109 ratings were missing, but those restaurants' order data remain useful.
6. **Tier-1 scope:** 363 rows were excluded because the decision concerns only the eight Tier-1 cities.
7. **Price tiers:** grouping prices into four bands lets the category team compare segments and act on them.

## Computed before being used to replace anything
- Medians of valid values (all cities, de-duplicated): rating 4.1000, price_for_two INR 370.0000, monthly_orders 278.0000
- Mean of non-blank ratings (after median replacement, before filling): 4.0911

## AI help
An AI assistant (Claude) helped write `code/part_a.py`,`code/part_b.py`,`code/part_c.py` and helped with other required parts when requested and helped drafting this README and the document templates.