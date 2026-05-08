import pandas as pd

from src.lead_scoring import apply_lead_scoring


input_path = "data/synthetic/crm_leads.csv"
output_path = "data/processed/crm_leads_scored.csv"

df = pd.read_csv(input_path)

scored_df = apply_lead_scoring(df)

scored_df.to_csv(output_path, index=False)

print("Lead scoring completed.")
print("Output file:", output_path)
print("Data shape:", scored_df.shape)

print("\nPriority distribution:")
print(scored_df["priority"].value_counts())

print("\nTop 10 highest-priority leads:")
columns_to_show = [
    "lead_id",
    "name",
    "lead_type",
    "channel",
    "suburb",
    "budget",
    "timeline",
    "inspection_requested",
    "pre_approved",
    "lead_score",
    "priority",
    "recommended_action",
]

print(
    scored_df.sort_values("lead_score", ascending=False)
    [columns_to_show]
    .head(10)
)