import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sydney Rental Market Dashboard",
    layout="wide"
)

st.title("Sydney Rental Market Dashboard")

st.write(
    """
    This dashboard analyses NSW rental bond lodgement data to explore
    weekly rent patterns by postcode, dwelling type, and bedroom count.
    """
)

file_path = "data/processed/rental_market_processed.csv"
df = pd.read_csv(file_path)

st.sidebar.header("Filters")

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
    st.metric("Number of Postcodes", f"{filtered_df['postcode'].nunique():,}")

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