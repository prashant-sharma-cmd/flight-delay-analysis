import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from streamlit_folium import st_folium
import plotly.express as px

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="US Flight Delays Dashboard",
    page_icon="✈️",
    layout="wide"
)

# ── Title & intro ─────────────────────────────────────────────────────────────
st.title("✈️ US Flight Delays Interactive Dashboard")
st.markdown("Explore arrival delay patterns, causes, carriers, airports and more.")

@st.cache_data
def load_data():
    df = pd.read_parquet("cleaned_flights.parquet")
    # Optional: filter only non-cancelled if you prefer
    if 'cancelled_code' in df.columns:
        df = df[df['cancelled_code'] != 1].copy()
    return df

df = load_data()

# ── Sidebar filters ───────────────────────────────────────────────────────────
st.sidebar.header("Filters")

# Carrier filter
all_carriers = sorted(df['carrier'].unique())
selected_carriers = st.sidebar.multiselect(
    "Select Carrier(s)",
    options=all_carriers,
    default=all_carriers[:5] 
)

# Month filter
months = sorted(df['month'].unique())
selected_months = st.sidebar.multiselect(
    "Select Month(s)",
    options=months,
    default=months,
    format_func=lambda x: f"{x:02d}"
)

# Origin airport filter (top N busy ones)
top_airports = df['origin'].value_counts().head(50).index.tolist()
selected_origins = st.sidebar.multiselect(
    "Select Origin Airport(s)",
    options=top_airports,
    default=top_airports[:10]
)

# Apply filters
filtered_df = df[
    (df['carrier'].isin(selected_carriers)) &
    (df['month'].isin(selected_months)) &
    (df['origin'].isin(selected_origins))
]

if filtered_df.empty:
    st.error("No data matches the selected filters. Please adjust filters.")
    st.stop()

# ── Key metrics ───────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
total_flights = len(filtered_df)
delay_rate = filtered_df['is_delayed'].mean()
avg_delay_min = filtered_df['arr_delay'].clip(lower=0).mean()

col1.metric("Total Flights", f"{total_flights:,}")
col2.metric("Delay Rate (>15 min)", f"{delay_rate:.1%}")
col3.metric("Avg Arrival Delay", f"{avg_delay_min:.1f} min")
col4.metric("Delayed Flights", f"{filtered_df['is_delayed'].sum():,}")

# ── Charts ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["Carrier Performance", "Delay Causes", "Monthly Trend", "Airport Map"])

with tab1:
    st.subheader("Delay Rate by Carrier")
    carrier_delay = (
        filtered_df.groupby('carrier')['is_delayed']
        .mean()
        .sort_values(ascending=False)
        .mul(100)
        .reset_index()
        .rename(columns={'is_delayed': 'Delay %'})
    )
    fig = px.bar(
        carrier_delay.head(15),
        x='carrier',
        y='Delay %',
        color='Delay %',
        color_continuous_scale='reds'
    )
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Main Causes of Delays (among delayed flights)")
    delayed = filtered_df[filtered_df['is_delayed'] == 1].copy()
    
    if 'delay_cause' not in delayed.columns or delayed.empty:
        st.warning("No delay cause data available or no delayed flights in selection.")
    else:
        # Replace common "no cause" labels with something readable
        delayed['delay_cause'] = delayed['delay_cause'].replace(
            ['none', 'unknown', 'unk', 'None', np.nan, ''], 'No Major Cause / On-time Attribution'
        )
        
        cause_counts = delayed['delay_cause'].value_counts()
        
        if len(cause_counts) <= 1:
            st.info(f"Only one cause category in data: {cause_counts.index[0] if not cause_counts.empty else 'None'}")
            if not cause_counts.empty:
                fig_pie = px.pie(
                    names=cause_counts.index,
                    values=cause_counts.values,
                    hole=0.4,
                    title="Single Cause Detected – Check Data Processing"
                )
                st.plotly_chart(fig_pie, use_container_width=True)
        else:
            fig_pie = px.pie(
                cause_counts.reset_index(),
                values='count',
                names='delay_cause',
                hole=0.4,
                title="Delay Causes Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(fig_pie, use_container_width=True)
with tab3:
    st.subheader("Delay Rate by Month")
    monthly = (
        filtered_df.groupby('month')['is_delayed']
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={'is_delayed': 'Delay %'})
    )
    fig_line = px.line(monthly, x='month', y='Delay %', markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

with tab4:
    st.subheader("Delay Hotspots – Origin Airports")
    
    from airport_coords import AIRPORT_COORDS
    
    airport_stats = (
        filtered_df.groupby('origin', as_index=False)
        .agg(
            delay_rate=('is_delayed', 'mean'),
            flights=('is_delayed', 'count')
        )
        .query('flights >= 200')  # ← lower threshold to show something!
        .sort_values('delay_rate', ascending=False)
    )
    
    if airport_stats.empty:
        st.warning("No airports have enough flights after your filters. Try removing some filters.")
    else:
        m = folium.Map(location=[37.8, -96], zoom_start=4, tiles='CartoDB positron')
        
        added = 0
        for _, row in airport_stats.iterrows():
            airport = str(row['origin']).strip().upper()  # normalize: remove spaces, uppercase
            if airport in AIRPORT_COORDS:
                lat, lon = AIRPORT_COORDS[airport]
                radius = max(6, (row['flights'] ** 0.5) / 15)  # gentler scaling
                color = 'darkred' if row['delay_rate'] > 0.25 else 'red' if row['delay_rate'] > 0.18 else 'orange' if row['delay_rate'] > 0.12 else 'blue'
                
                folium.CircleMarker(
                    location=[lat, lon],
                    radius=radius,
                    popup=f"<b>{airport}</b><br>Delay: {row['delay_rate']:.1%}<br>Flights: {row['flights']:,}",
                    color=color,
                    fill=True,
                    fill_color=color,
                    fill_opacity=0.7
                ).add_to(m)
                added += 1
        
        if added == 0:
            st.warning(
                f"Found {len(airport_stats)} airports with data, but **none matched coordinates**.\n"
                "Check that your 'origin' codes (e.g. 'ATL', 'ORD') exactly match the dict keys.\n"
                f"Sample origins in data: {filtered_df['origin'].unique()[:8].tolist()}"
            )
        
        st_folium(m, height=500, use_container_width=True)
        
# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("Data: Processed US flight delay dataset | Dashboard built with Streamlit")