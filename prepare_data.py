from src.data_processing import load_and_clean_rental_data

raw_file_path = "data/raw/rentalbond_lodgements_march_2026.xlsx"
output_file_path = "data/processed/rental_market_processed.csv"

df = load_and_clean_rental_data(raw_file_path)

df.to_csv(output_file_path, index=False)

print("Data preparation completed.")
print("Output file:", output_file_path)
print("Data shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())