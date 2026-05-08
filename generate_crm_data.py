import random
from datetime import datetime, timedelta

import pandas as pd


random.seed(42)


NAMES = [
    "Olivia", "Noah", "Amelia", "Jack", "Mia", "Leo", "Charlotte", "Lucas",
    "Ava", "Henry", "Sophie", "Ethan", "Grace", "Liam", "Isla", "James",
    "Chloe", "Oliver", "Ruby", "William"
]

CHANNELS = [
    "Domain", "REA", "Agency Website", "Facebook", "Instagram", "Referral"
]

LEAD_TYPES = [
    "tenant", "buyer"
]

SUBURBS = [
    "Parramatta", "Chatswood", "Sydney", "Bondi", "Burwood",
    "Strathfield", "Newtown", "Zetland", "Ryde", "Hurstville"
]

PROPERTY_TYPES = [
    "unit", "house", "townhouse"
]

TIMELINES = [
    "immediate", "within_2_weeks", "within_1_month", "within_3_months", "just_browsing"
]

BUYER_MESSAGES = [
    "I am pre-approved and looking to buy as soon as possible.",
    "Can I inspect this property this weekend?",
    "I am interested in this property and want to know the price guide.",
    "I am just browsing and comparing suburbs.",
    "I would like to make an offer if the inspection goes well.",
    "Is this property still available?",
    "I am looking for a family home near public transport.",
    "Can you send me the contract and inspection time?"
]

TENANT_MESSAGES = [
    "Can I inspect this apartment this Saturday?",
    "Is this rental still available?",
    "I would like to apply for this property.",
    "Is this property pet friendly?",
    "I need to move in as soon as possible.",
    "Can you send me the inspection time?",
    "I am looking for a two-bedroom unit near the station.",
    "I am just checking what rentals are available."
]


def random_date(start_date: datetime, days: int) -> str:
    random_days = random.randint(0, days)
    date = start_date + timedelta(days=random_days)
    return date.strftime("%Y-%m-%d")


def generate_message(lead_type: str) -> str:
    if lead_type == "buyer":
        return random.choice(BUYER_MESSAGES)
    return random.choice(TENANT_MESSAGES)


def generate_budget(lead_type: str) -> int:
    if lead_type == "buyer":
        return random.randint(650000, 1800000)
    return random.randint(450, 1400)


def generate_crm_leads(num_rows: int = 300) -> pd.DataFrame:
    start_date = datetime(2026, 3, 1)
    rows = []

    for lead_id in range(1, num_rows + 1):
        lead_type = random.choice(LEAD_TYPES)
        timeline = random.choice(TIMELINES)
        inspection_requested = random.choice([0, 1])
        pre_approved = random.choice([0, 1]) if lead_type == "buyer" else 0

        row = {
            "lead_id": lead_id,
            "created_date": random_date(start_date, 60),
            "name": random.choice(NAMES),
            "channel": random.choice(CHANNELS),
            "lead_type": lead_type,
            "suburb": random.choice(SUBURBS),
            "budget": generate_budget(lead_type),
            "property_type": random.choice(PROPERTY_TYPES),
            "timeline": timeline,
            "inspection_requested": inspection_requested,
            "pre_approved": pre_approved,
            "message": generate_message(lead_type),
        }

        rows.append(row)

    return pd.DataFrame(rows)


if __name__ == "__main__":
    output_path = "data/synthetic/crm_leads.csv"

    df = generate_crm_leads(num_rows=300)
    df.to_csv(output_path, index=False)

    print("CRM lead data generated successfully.")
    print("Output file:", output_path)
    print("Data shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())