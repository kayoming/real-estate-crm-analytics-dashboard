# Sydney Rental Market Dashboard

## Overview

This project analyses NSW rental bond lodgement data to explore weekly rent patterns by postcode, dwelling type, and number of bedrooms.

The dashboard is designed as a practical decision-support tool for real estate, property operations, and leasing teams.

## Business Problem

Real estate teams often need to benchmark rental prices across different areas before making pricing or leasing decisions.

However, raw rental data is difficult to interpret directly. It usually needs to be cleaned, grouped, filtered, and summarised before it can support business decisions.

## Solution

This project transforms NSW rental bond lodgement data into an interactive Streamlit dashboard.

The dashboard allows users to:

- View median weekly rent by postcode
- Compare average and median weekly rent
- Identify the most expensive postcodes
- Identify the most affordable postcodes
- Compare rent by dwelling type
- Compare rent by number of bedrooms
- Filter the data by postcode, dwelling type, and bedrooms
- Review lodgement count as a basic rental activity indicator

## Dataset

The project uses NSW Rental Bond Lodgement Data.

The raw Excel file used in this project contains the following columns:

- Lodgement Date
- Postcode
- Dwelling Type
- Bedrooms
- Weekly Rent

## Project Structure

```text
real-estate-ops-intelligence/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   │   └── rentalbond_lodgements_march_2026.xlsx
│   └── processed/
│       └── rental_market_processed.csv
│
├── src/
│   └── data_processing.py
│
├── screenshots/
│
├── analysis_test.py
├── check_data.py
├── prepare_data.py
└── README.md