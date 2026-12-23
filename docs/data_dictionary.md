# Data dictionary

**Author:** Rashmi Nagaraja (bitsom_ba_2511847)

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number | Integer identifier | Catalog data | 45 duplicate rows repeat listings and would double-count their orders if retained. |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Catalog data | Many names differ only by their trailing number, so they are easily confused; identify listings by ID. |
| restaurants_raw | city | City of the listing | 12 cities after cleaning | Catalog data | 24 raw spellings for 12 cities would split a city into several groups. |
| restaurants_raw | cuisine | Main cuisine | 12 cuisines after cleaning | Category | 21 raw spellings for 12 cuisines would split a cuisine's demand across groups. |
| restaurants_raw | price_for_two | Typical price for two people | INR | Pricing | 13 impossible values above INR 3000 would distort averages and price tiers. |
| restaurants_raw | rating | Average customer rating | 0 to 5 | Restaurant quality | 109 blank values and 14 values above 5 would bias or inflate average ratings. |
| restaurants_raw | rating_count | Number of ratings behind the rating | Count | Restaurant quality | Ratings based on few responses are less reliable, and the mean rating here is not weighted by this count. |
| restaurants_raw | monthly_orders | Orders received in one month | Count, 0 or more | Order analytics | 13 negative values would understate total demand. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Yes / No (1 / 0 after cleaning) | Partnerships | 89 de-duplicated rows are not exactly Yes or No and would be miscounted without standardising. |
