import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Real Estate Operations Intelligence",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Sydney Rental Market Dashboard",
        "CRM Lead Scoring Dashboard",
    ]
)


def show_rental_market_dashboard():
    st.title("Sydney Rental Market Dashboard")

    st.write(
        """
        This dashboard analyses NSW rental bond lodgement data to explore
        weekly rent patterns by postcode, dwelling type, and bedroom count.
        """
    )

    file_path = "data/processed/rental_market_processed.csv"
    df = pd.read_csv(file_path)

    st.sidebar.header("Rental Market Filters")

    postcode_options = sorted(df["postcode"].dropna().unique())
    dwelling_type_options = sorted(df["dwelling_type"].dropna().unique())
    bedroom_options = sorted(df["bedrooms"].dropna().unique())

    selected_postcodes = st.sidebar.multiselect(
        "Postcode",
        options=postcode_options,
        default=[]
    )

    selected_dwelling_types = st.sidebar.multiselect(
        "Dwelling Type",
        options=dwelling_type_options,
        default=dwelling_type_options
    )

    selected_bedrooms = st.sidebar.multiselect(
        "Bedrooms",
        options=bedroom_options,
        default=bedroom_options
    )

    filtered_df = df.copy()

    if selected_postcodes:
        filtered_df = filtered_df[
            filtered_df["postcode"].isin(selected_postcodes)
        ]

    filtered_df = filtered_df[
        filtered_df["dwelling_type"].isin(selected_dwelling_types)
    ]

    filtered_df = filtered_df[
        filtered_df["bedrooms"].isin(selected_bedrooms)
    ]

    st.subheader("Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Lodgements", f"{len(filtered_df):,}")

    with col2:
        st.metric(
            "Median Weekly Rent",
            f"${filtered_df['weekly_rent'].median():,.0f}"
        )

    with col3:
        st.metric(
            "Average Weekly Rent",
            f"${filtered_df['weekly_rent'].mean():,.0f}"
        )

    with col4:
        st.metric(
            "Number of Postcodes",
            f"{filtered_df['postcode'].nunique():,}"
        )

    postcode_summary = (
        filtered_df.groupby("postcode")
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

    st.subheader("Top 10 Most Expensive Postcodes")

    top_expensive_postcodes = postcode_summary.sort_values(
        "median_weekly_rent",
        ascending=False
    ).head(10)

    st.bar_chart(
        top_expensive_postcodes.set_index("postcode")["median_weekly_rent"]
    )

    st.dataframe(top_expensive_postcodes, use_container_width=True)

    st.subheader("Top 10 Most Affordable Postcodes")

    top_affordable_postcodes = postcode_summary.sort_values(
        "median_weekly_rent",
        ascending=True
    ).head(10)

    st.bar_chart(
        top_affordable_postcodes.set_index("postcode")["median_weekly_rent"]
    )

    st.dataframe(top_affordable_postcodes, use_container_width=True)

    st.subheader("Median Weekly Rent by Dwelling Type")

    dwelling_type_summary = (
        filtered_df.groupby("dwelling_type")
        .agg(
            median_weekly_rent=("weekly_rent", "median"),
            average_weekly_rent=("weekly_rent", "mean"),
            lodgement_count=("weekly_rent", "count"),
        )
        .reset_index()
        .sort_values("median_weekly_rent", ascending=False)
    )

    st.bar_chart(
        dwelling_type_summary.set_index("dwelling_type")["median_weekly_rent"]
    )

    st.dataframe(dwelling_type_summary, use_container_width=True)

    st.subheader("Median Weekly Rent by Number of Bedrooms")

    bedroom_summary = (
        filtered_df.groupby("bedrooms")
        .agg(
            median_weekly_rent=("weekly_rent", "median"),
            average_weekly_rent=("weekly_rent", "mean"),
            lodgement_count=("weekly_rent", "count"),
        )
        .reset_index()
        .sort_values("bedrooms")
    )

    st.bar_chart(
        bedroom_summary.set_index("bedrooms")["median_weekly_rent"]
    )

    st.dataframe(bedroom_summary, use_container_width=True)

    st.subheader("Filtered Data Preview")

    st.dataframe(filtered_df.head(100), use_container_width=True)


def show_crm_lead_scoring_dashboard():
    st.title("CRM Lead Scoring Dashboard")

    st.write(
        """
        This dashboard prioritises real estate leads using CRM signals such as
        timeline, budget, inspection intent, pre-approval status, and target suburb match.
        """
    )

    file_path = "data/processed/crm_leads_scored.csv"
    df = pd.read_csv(file_path)

    st.sidebar.header("CRM Filters")

    priority_options = sorted(df["priority"].dropna().unique())
    channel_options = sorted(df["channel"].dropna().unique())
    lead_type_options = sorted(df["lead_type"].dropna().unique())
    suburb_options = sorted(df["suburb"].dropna().unique())

    selected_priorities = st.sidebar.multiselect(
        "Priority",
        options=priority_options,
        default=priority_options
    )

    selected_channels = st.sidebar.multiselect(
        "Channel",
        options=channel_options,
        default=channel_options
    )

    selected_lead_types = st.sidebar.multiselect(
        "Lead Type",
        options=lead_type_options,
        default=lead_type_options
    )

    selected_suburbs = st.sidebar.multiselect(
        "Suburb",
        options=suburb_options,
        default=suburb_options
    )

    filtered_df = df.copy()

    filtered_df = filtered_df[
        filtered_df["priority"].isin(selected_priorities)
    ]

    filtered_df = filtered_df[
        filtered_df["channel"].isin(selected_channels)
    ]

    filtered_df = filtered_df[
        filtered_df["lead_type"].isin(selected_lead_types)
    ]

    filtered_df = filtered_df[
        filtered_df["suburb"].isin(selected_suburbs)
    ]

    st.subheader("Lead Scoring Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Leads", f"{len(filtered_df):,}")

    with col2:
        high_priority_count = len(
            filtered_df[filtered_df["priority"] == "High"]
        )
        st.metric("High Priority Leads", f"{high_priority_count:,}")

    with col3:
        average_lead_score = filtered_df["lead_score"].mean()
        st.metric("Average Lead Score", f"{average_lead_score:.1f}")

    with col4:
        inspection_count = int(filtered_df["inspection_requested"].sum())
        st.metric("Inspection Requests", f"{inspection_count:,}")

    st.subheader("Priority Distribution")

    priority_summary = (
        filtered_df["priority"]
        .value_counts()
        .rename_axis("priority")
        .reset_index(name="lead_count")
    )

    st.bar_chart(
        priority_summary.set_index("priority")["lead_count"]
    )

    st.dataframe(priority_summary, use_container_width=True)

    st.subheader("Average Lead Score by Channel")

    channel_summary = (
        filtered_df.groupby("channel")
        .agg(
            average_lead_score=("lead_score", "mean"),
            lead_count=("lead_score", "count"),
        )
        .reset_index()
        .sort_values("average_lead_score", ascending=False)
    )

    st.bar_chart(
        channel_summary.set_index("channel")["average_lead_score"]
    )

    st.dataframe(channel_summary, use_container_width=True)

    st.subheader("Average Lead Score by Suburb")

    suburb_summary = (
        filtered_df.groupby("suburb")
        .agg(
            average_lead_score=("lead_score", "mean"),
            lead_count=("lead_score", "count"),
        )
        .reset_index()
        .sort_values("average_lead_score", ascending=False)
    )

    st.bar_chart(
        suburb_summary.set_index("suburb")["average_lead_score"]
    )

    st.dataframe(suburb_summary, use_container_width=True)

    st.subheader("Top 20 Highest-Priority Leads")

    columns_to_show = [
        "lead_id",
        "created_date",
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
        "message",
    ]

    top_leads = filtered_df.sort_values(
        "lead_score",
        ascending=False
    )[columns_to_show].head(20)

    st.dataframe(top_leads, use_container_width=True)

    st.subheader("Lead Scoring Logic")

    st.write(
        """
        The lead score is calculated using a weighted CRM scoring rule:
        """
    )

    st.code(
        """
Lead Score =
0.30 * timeline_score
+ 0.25 * budget_score
+ 0.20 * inspection_score
+ 0.15 * pre_approval_score
+ 0.10 * location_score
        """,
        language="text"
    )

    st.write(
        """
        This rule prioritises leads who are ready to move quickly, have a realistic budget,
        requested an inspection, have buyer pre-approval when relevant, and match the agency's target suburbs.
        """
    )

    st.subheader("Filtered Lead Data")

    st.dataframe(filtered_df, use_container_width=True)


if page == "Sydney Rental Market Dashboard":
    show_rental_market_dashboard()

if page == "CRM Lead Scoring Dashboard":
    show_crm_lead_scoring_dashboard()