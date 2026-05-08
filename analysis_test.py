import pandas as pd

file_path = "data/processed/rental_market_processed.csv"

df = pd.read_csv(file_path)

postcode_summary = (
    df.groupby("postcode")
    .agg(
        median_weekly_rent=("weekly_rent", "median"),
        average_weekly_rent=("weekly_rent", "mean"),
        lodgement_count=("weekly_rent", "count"),
    )
    .reset_index()
)

postcode_summary = postcode_summary[
    postcode_summary["lodgement_count"] >= 10
]

top_expensive_postcodes = postcode_summary.sort_values(
    "median_weekly_rent",
    ascending=False
).head(10)

top_affordable_postcodes = postcode_summary.sort_values(
    "median_weekly_rent",
    ascending=True
).head(10)

print("Top 10 most expensive postcodes:")
print(top_expensive_postcodes)

print("\nTop 10 most affordable postcodes:")
print(top_affordable_postcodes)