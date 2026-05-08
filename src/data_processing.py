import pandas as pd


def load_and_clean_rental_data(file_path: str) -> pd.DataFrame:
    """
    Load NSW rental bond lodgement data and clean it for dashboard analysis.
    """

    df = pd.read_excel(
        file_path,
        sheet_name="Mar26 Rental Bond Lodgments",
        header=2
    )

    df.columns = df.columns.astype(str).str.strip()

    df = df.rename(
        columns={
            "Lodgement Date": "lodgement_date",
            "Postcode": "postcode",
            "Dwelling Type": "dwelling_type",
            "Bedrooms": "bedrooms",
            "Weekly Rent": "weekly_rent",
        }
    )

    df = df[
        [
            "lodgement_date",
            "postcode",
            "dwelling_type",
            "bedrooms",
            "weekly_rent",
        ]
    ]

    df["lodgement_date"] = pd.to_datetime(
        df["lodgement_date"],
        errors="coerce"
    )

    df["postcode"] = pd.to_numeric(
        df["postcode"],
        errors="coerce"
    )

    df["bedrooms"] = pd.to_numeric(
        df["bedrooms"],
        errors="coerce"
    )

    df["weekly_rent"] = pd.to_numeric(
        df["weekly_rent"],
        errors="coerce"
    )

    df = df.dropna(
        subset=[
            "lodgement_date",
            "postcode",
            "weekly_rent",
        ]
    )

    df["postcode"] = df["postcode"].astype(int)

    df = df[df["weekly_rent"] > 0]

    return df