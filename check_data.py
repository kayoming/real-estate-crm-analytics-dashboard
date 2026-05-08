import pandas as pd

file_path = "data/raw/rentalbond_lodgements_march_2026.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Mar26 Rental Bond Lodgments",
    header=2
)

print("Data shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())