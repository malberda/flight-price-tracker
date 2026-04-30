import os
import streamlit as st
from supabase import create_client
import pandas as pd
from datetime import date

# Load secrets (local dev uses .env, Streamlit Cloud uses st.secrets)
SUPABASE_URL = os.getenv("SUPABASE_URL") or st.secrets["SUPABASE_URL"]
SUPABASE_KEY = os.getenv("SUPABASE_KEY") or st.secrets["SUPABASE_KEY"]

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(
    page_title="Travel Cost Dashboard",
    layout="wide",
)

st.title("✈️ Travel Cost Dashboard")
st.caption("Daily flight + hostel + FX analytics")

# st.cache_data.clear()
@st.cache_data(ttl=3600)
def load_data():
    response = supabase.table("fact_travel_costs_materialized").select("*").execute()
    df = pd.DataFrame(response.data)
    if df.empty:
        return df
    df["date_collected"] = pd.to_datetime(df["date_collected"])
    df["departure_date"] = pd.to_datetime(df["departure_date"])
    df["return_date"] = pd.to_datetime(df["return_date"])
    return df

df = load_data()

if df.empty:
    st.warning("No data available yet. Run ingestion first.")
    st.stop()

# Sidebar filters
st.sidebar.header("Filters")
selected_route = st.sidebar.selectbox(
    "Route",
    sorted(df["route_id"].unique())
)

selected_offset = st.sidebar.selectbox(
    "Search Offset (days)",
    sorted(df["offset_days"].unique())
)

filtered = df[
    (df["route_id"] == selected_route) &
    (df["offset_days"] == selected_offset)
]

# Metrics row
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Trip Cost (USD)",
    f"${filtered['total_trip_cost_usd'].iloc[-1]:,.0f}"
)

col2.metric(
    "Flight Price (USD)",
    f"${filtered['flight_price_usd'].iloc[-1]:,.0f}"
)

col3.metric(
    "Hostel Price (USD)",
    f"${filtered['hostel_price_usd'].iloc[-1]:,.0f}"
)

# Trend chart
st.subheader("📈 Total Trip Cost Over Time")

chart_df = filtered.sort_values("date_collected")[["date_collected", "total_trip_cost_usd"]]
st.line_chart(chart_df, x="date_collected", y="total_trip_cost_usd")

# Breakdown table
st.subheader("🔍 Detailed Breakdown")
st.dataframe(
    filtered[
        [
            "date_collected",
            "flight_price_usd",
            "hostel_price_usd",
            "fx_rate_vnd_to_usd",
            "total_trip_cost_usd",
            "cost_per_day_usd",
            "num_stops",
            "airlines",
        ]
    ].sort_values("date_collected", ascending=False),
    use_container_width=True
)
