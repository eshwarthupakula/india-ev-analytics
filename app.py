import pandas as pd
import streamlit as st
import altair as alt

st.set_page_config(page_title="India EV Dashboard", layout="wide")
st.title("India EV Car Market Dashboard")
st.caption("Source: VAHAN registrations | Bronze to Silver to Gold pipeline")

metrics = pd.read_csv("data/gold/brand_yearly_metrics.csv")
summary = pd.read_csv("data/gold/market_yearly_summary.csv")

year = st.sidebar.selectbox("Select year", sorted(metrics["year"].unique(), reverse=True))
data = metrics[metrics["year"] == year].sort_values("rank")
row = summary[summary["year"] == year].iloc[0]
leader = data.iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total registrations", f"{int(row['total_registrations']):,}")
c2.metric("Market growth", f"{row['market_growth_pct']}%")
c3.metric("Active brands", int(row["active_brands"]))
c4.metric("Market leader", leader["brand"], f"{leader['market_share_pct']}% share")

st.subheader(f"Top 10 brands, {year}")
chart = alt.Chart(data.head(10)).mark_bar().encode(
    x=alt.X("brand:N", sort="-y", title=None),
    y=alt.Y("registrations:Q", title="Registrations"),
    tooltip=["brand", "registrations", "market_share_pct"],
)
st.altair_chart(chart, width="stretch")

st.subheader("Market trend")
trend = summary.copy()
trend["year"] = trend["year"].astype(str)
st.line_chart(trend.set_index("year")["total_registrations"])

st.subheader(f"Brand rankings, {year}")
st.dataframe(
    data[["rank", "brand", "registrations", "market_share_pct", "yoy_growth_pct", "cumulative_reg"]],
    width="stretch",
    hide_index=True,
)