import pandas as pd


TARGET_SUBURBS = {
    "Parramatta",
    "Chatswood",
    "Sydney",
    "Bondi",
    "Burwood",
    "Strathfield",
}


def calculate_timeline_score(timeline: str) -> int:
    scores = {
        "immediate": 100,
        "within_2_weeks": 85,
        "within_1_month": 70,
        "within_3_months": 40,
        "just_browsing": 10,
    }
    return scores.get(timeline, 0)


def calculate_budget_score(lead_type: str, budget: float) -> int:
    if lead_type == "buyer":
        if budget >= 1200000:
            return 100
        if budget >= 900000:
            return 80
        if budget >= 750000:
            return 60
        return 35

    if lead_type == "tenant":
        if budget >= 1000:
            return 100
        if budget >= 750:
            return 80
        if budget >= 600:
            return 60
        return 35

    return 0


def calculate_inspection_score(inspection_requested: int) -> int:
    return 100 if inspection_requested == 1 else 0


def calculate_pre_approval_score(lead_type: str, pre_approved: int) -> int:
    if lead_type == "buyer":
        return 100 if pre_approved == 1 else 20

    return 70


def calculate_location_score(suburb: str) -> int:
    return 100 if suburb in TARGET_SUBURBS else 50


def calculate_lead_score(row: pd.Series) -> float:
    timeline_score = calculate_timeline_score(row["timeline"])
    budget_score = calculate_budget_score(row["lead_type"], row["budget"])
    inspection_score = calculate_inspection_score(row["inspection_requested"])
    pre_approval_score = calculate_pre_approval_score(
        row["lead_type"],
        row["pre_approved"]
    )
    location_score = calculate_location_score(row["suburb"])

    final_score = (
        0.30 * timeline_score
        + 0.25 * budget_score
        + 0.20 * inspection_score
        + 0.15 * pre_approval_score
        + 0.10 * location_score
    )

    return round(final_score, 2)


def assign_priority(lead_score: float) -> str:
    if lead_score >= 80:
        return "High"
    if lead_score >= 50:
        return "Medium"
    return "Low"


def recommend_follow_up_action(row: pd.Series) -> str:
    if row["priority"] == "High":
        if row["inspection_requested"] == 1:
            return "Call immediately and send inspection booking link"
        return "Call immediately and confirm requirements"

    if row["priority"] == "Medium":
        return "Send personalised follow-up email within 24 hours"

    return "Add to nurture campaign and send listing updates"


def apply_lead_scoring(df: pd.DataFrame) -> pd.DataFrame:
    scored_df = df.copy()

    scored_df["lead_score"] = scored_df.apply(calculate_lead_score, axis=1)
    scored_df["priority"] = scored_df["lead_score"].apply(assign_priority)
    scored_df["recommended_action"] = scored_df.apply(
        recommend_follow_up_action,
        axis=1
    )

    return scored_df