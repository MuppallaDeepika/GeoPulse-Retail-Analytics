import os
import streamlit as st
import pandas as pd
import plotly.express as px
import folium

from folium.plugins import HeatMap
from streamlit_folium import st_folium

# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="GeoPulse | Retail Analytics",
    page_icon="📍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# 2. DARK PROFESSIONAL THEME
# ---------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #0B1120;
        color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background-color: #111B2E;
        border-right: 1px solid #263650;
    }

    [data-testid="stHeader"] {
        background-color: #0B1120;
    }

    h1, h2, h3 {
        color: #F1F5F9 !important;
    }

    p, label, span {
        color: #CBD5E1;
    }

    .hero {
        background: linear-gradient(120deg, #142B4D, #173D68);
        padding: 28px;
        border-radius: 16px;
        border: 1px solid #28558A;
        margin-bottom: 24px;
    }

    .hero h1 {
        color: #FFFFFF !important;
        font-size: 34px;
        margin-bottom: 8px;
    }

    .hero p {
        color: #C6D9F2;
        font-size: 15px;
    }

    div[data-testid="stMetric"] {
        background: #142238;
        border: 1px solid #263D5B;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #9DB4D0;
    }

    div[data-testid="stMetricValue"] {
        color: #60A5FA;
    }

    .section-title {
        color: #60A5FA;
        font-size: 22px;
        font-weight: 700;
        margin-top: 22px;
        margin-bottom: 12px;
    }

    .insight {
        background: #142238;
        border-left: 4px solid #3B82F6;
        padding: 16px;
        border-radius: 8px;
        margin-bottom: 10px;
        color: #E2E8F0;
    }

    .footer {
        text-align: center;
        color: #8293AA;
        padding: 25px;
        font-size: 13px;
    }

    .stTabs [data-baseweb="tab"] {
        color: #CBD5E1;
    }

    .stTabs [aria-selected="true"] {
        color: #60A5FA !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# 3. LOAD DATA
# ---------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("data/geopulse_mobility.csv")

    required_columns = [
        "customer_id",
        "store_name",
        "category",
        "latitude",
        "longitude",
        "visit_timestamp",
        "dwell_minutes"
    ]

    missing = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing dataset columns: {missing}"
        )

    data["visit_timestamp"] = pd.to_datetime(
        data["visit_timestamp"]
    )

    data["visit_date"] = (
        data["visit_timestamp"].dt.date
    )

    data["hour"] = (
        data["visit_timestamp"].dt.hour
    )

    data["day_name"] = (
        data["visit_timestamp"].dt.day_name()
    )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Could not load dataset: {error}")
    st.info(
        "Check that data/geopulse_mobility.csv exists "
        "and run python generate_data.py if needed."
    )
    st.stop()

# ---------------------------------
# 4. SIDEBAR FILTERS
# ---------------------------------

st.sidebar.markdown("# 📍 GeoPulse")
st.sidebar.caption("RETAIL MOBILITY ANALYTICS")

st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Filters")

store_options = ["All Stores"] + sorted(
    df["store_name"].unique().tolist()
)

selected_store = st.sidebar.selectbox(
    "Select Retail Store",
    store_options
)

category_options = ["All Categories"] + sorted(
    df["category"].unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    category_options
)

min_date = df["visit_date"].min()
max_date = df["visit_date"].max()

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)

st.sidebar.markdown("---")
st.sidebar.info(
    "This dashboard uses simulated and "
    "anonymized retail mobility records."
)

# ---------------------------------
# 5. FILTER DATA
# ---------------------------------

if start_date > end_date:
    st.error("Start Date cannot be after End Date.")
    st.stop()

filtered = df[
    (df["visit_date"] >= start_date) &
    (df["visit_date"] <= end_date)
]

if selected_store != "All Stores":
    filtered = filtered[
        filtered["store_name"] == selected_store
    ]

if selected_category != "All Categories":
    filtered = filtered[
        filtered["category"] == selected_category
    ]

if filtered.empty:
    st.warning(
        "No records found. Please change your filters."
    )
    st.stop()

# ---------------------------------
# 6. HEADER
# ---------------------------------

st.markdown("""
<div class="hero">
    <h1>📍 GeoPulse Analytics</h1>
    <p>
        Hyper-Local Retail Mobility Analytics Platform
        <br>
        Understand footfall, explore customer movement
        and discover retail activity patterns.
    </p>
</div>
""", unsafe_allow_html=True)

st.caption(
    f"Analysis period: {start_date} to {end_date}"
)

# ---------------------------------
# 7. KPI CALCULATIONS
# ---------------------------------

total_visits = len(filtered)

unique_customers = (
    filtered["customer_id"].nunique()
)

average_dwell = (
    filtered["dwell_minutes"].mean()
)

top_store = (
    filtered["store_name"].value_counts().idxmax()
)

peak_hour = int(
    filtered["hour"].value_counts().idxmax()
)

# ---------------------------------
# 8. KPI CARDS
# ---------------------------------

st.markdown(
    '<div class="section-title">📊 Business Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Visits",
    f"{total_visits:,}"
)

c2.metric(
    "Unique Customers",
    f"{unique_customers:,}"
)

c3.metric(
    "Average Dwell Time",
    f"{average_dwell:.1f} min"
)

c4.metric(
    "Top Store",
    top_store
)

# ---------------------------------
# 9. ANALYTICS TABS
# ---------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Store Analytics",
    "🕒 Traffic Trends",
    "🗺️ Mobility Map",
    "📋 Data Explorer",
    "🤖 AI Footfall Prediction"
])
# ---------------------------------
# TAB 1: STORE ANALYTICS
# ---------------------------------

with tab1:

    st.subheader("Retail Store Performance")

    # Calculate visits for each store
    store_data = (
        filtered.groupby("store_name")
        .size()
        .reset_index(name="visits")
        .sort_values("visits", ascending=False)
    )

    # Store visits comparison chart
    fig1 = px.bar(
        store_data,
        x="store_name",
        y="visits",
        color="visits",
        text="visits",
        title="Customer Visits by Store",
        template="plotly_dark",
        color_continuous_scale="blues"
    )

    st.plotly_chart(fig1, width="stretch")

    # STORE PERFORMANCE RANKING
    st.markdown("### 🏆 Store Performance Ranking")

    ranking_data = store_data.copy()

    ranking_data.insert(
        0,
        "Rank",
        range(1, len(ranking_data) + 1)
    )

    total_store_visits = ranking_data["visits"].sum()

    ranking_data["Visit Share (%)"] = (
        ranking_data["visits"] / total_store_visits * 100
    ).round(1)

    best_store = ranking_data.iloc[0]

    st.metric(
        "Top Performing Store",
        best_store["store_name"],
        f'{best_store["visits"]} visits'
    )

    st.dataframe(
        ranking_data,
        width="stretch",
        hide_index=True
    )

    # Download Store Performance Report
    ranking_csv = ranking_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Store Performance Report",
        data=ranking_csv,
        file_name="geopulse_store_performance.csv",
        mime="text/csv"
    )

    # STORE PERFORMANCE SUMMARY
    st.markdown("### 📈 Store Performance Summary")

    highest_visits = ranking_data["visits"].max()
    lowest_visits = ranking_data["visits"].min()
    visit_difference = highest_visits - lowest_visits

    summary1, summary2, summary3 = st.columns(3)

    summary1.metric(
        "Stores Analyzed",
        len(ranking_data)
    )

    summary2.metric(
        "Highest Visits",
        highest_visits
    )

    summary3.metric(
        "Lowest Visits",
        lowest_visits
    )

    st.info(
        f"The difference between the highest and lowest "
        f"store visits is {visit_difference}."
    )

    # CATEGORY ANALYSIS
    st.markdown("### Retail Category Analysis")

    category_data = (
        filtered.groupby("category")
        .size()
        .reset_index(name="visits")
    )

    fig2 = px.pie(
        category_data,
        names="category",
        values="visits",
        hole=0.55,
        title="Visits by Retail Category",
        template="plotly_dark"
    )

    st.plotly_chart(fig2, width="stretch")


# ---------------------------------
# TAB 2: TRAFFIC TRENDS
# ---------------------------------

# ---------------------------------
 
# ---------------------------------
#
# ---------------------------------
# TAB 2: TRAFFIC TRENDS
# ---------------------------------

with tab2:

    st.subheader("Customer Activity Analysis")

    # Hourly traffic
    hourly_data = (
        filtered.groupby("hour")
        .size()
        .reset_index(name="visits")
        .sort_values("hour")
    )

    fig3 = px.line(
        hourly_data,
        x="hour",
        y="visits",
        markers=True,
        title="Hourly Customer Traffic",
        template="plotly_dark"
    )

    fig3.update_traces(line=dict(width=3))

    st.plotly_chart(fig3, width="stretch")

    # Daily traffic
    daily_data = (
        filtered.groupby("visit_date")
        .size()
        .reset_index(name="visits")
        .sort_values("visit_date")
    )

    fig4 = px.area(
        daily_data,
        x="visit_date",
        y="visits",
        title="Daily Footfall Trend",
        template="plotly_dark"
    )

    st.plotly_chart(fig4, width="stretch")

    # Weekly traffic
    st.markdown("### 📅 Weekly Customer Traffic")

    weekday_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    weekday_data = (
        filtered["day_name"]
        .value_counts()
        .reindex(weekday_order, fill_value=0)
        .rename_axis("Day")
        .reset_index(name="Visits")
    )

    fig_weekday = px.bar(
        weekday_data,
        x="Day",
        y="Visits",
        text="Visits",
        title="Customer Visits by Day of the Week",
        template="plotly_dark",
        color="Visits",
        color_continuous_scale="blues"
    )

    st.plotly_chart(fig_weekday, width="stretch")

    busiest_day = weekday_data.loc[
        weekday_data["Visits"].idxmax()
    ]

    st.info(
        f"Busiest day: {busiest_day['Day']} "
        f"with {busiest_day['Visits']} visits."
    )

    st.markdown("#### Peak Activity")

    st.metric("Busiest Hour", f"{peak_hour}:00")


# ---------------------------------

# ---------------------------------
# TAB 3: MOBILITY MAP
# ---------------------------------

with tab3:

    st.subheader("Retail Mobility Heatmap")

    st.caption(
        "Visual representation of simulated retail visit coordinates."
    )

    center = [
        filtered["latitude"].mean(),
        filtered["longitude"].mean()
    ]

    retail_map = folium.Map(
        location=center,
        zoom_start=14,
        tiles="OpenStreetMap"
    )

    HeatMap(
        filtered[
            ["latitude", "longitude"]
        ].values.tolist(),
        radius=18,
        blur=15
    ).add_to(retail_map)

    locations = (
        filtered.groupby("store_name")
        .agg(
            latitude=("latitude", "mean"),
            longitude=("longitude", "mean"),
            visits=("store_name", "size")
        )
        .reset_index()
    )

    for _, row in locations.iterrows():

        folium.Marker(
            location=[
                row["latitude"],
                row["longitude"]
            ],
            popup=(
                f"{row['store_name']} - "
                f"{row['visits']} visits"
            ),
            tooltip=row["store_name"],
            icon=folium.Icon(
                color="blue",
                icon="shopping-cart",
                prefix="fa"
            )
        ).add_to(retail_map)

        st.components.v1.html(
        retail_map._repr_html_(),
        height=580,
        scrolling=False
    )

    st.caption(
        "Coordinates are simulated demonstration data, "
        "not actual customer tracking."
    )

# ---------------------------------
# TAB 4: DATA EXPLORER
# ---------------------------------

with tab4:

    st.subheader("Retail Mobility Records")

    st.write(
        f"Showing {len(filtered):,} records."
    )
                  
    st.dataframe(
         filtered,
         width="stretch",
         hide_index=True
    )
    csv_data = filtered.to_csv(
    index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_data,
        file_name="geopulse_filtered_data.csv",
        mime="text/csv"
    )
        
    
        

            
    
    

# ---------------------------------
# TAB 5: AI FOOTFALL PREDICTION
# ---------------------------------

with tab5:

    st.subheader("AI-Based Retail Footfall Prediction")

    st.write(
        "Random Forest machine learning model "
        "for experimental 24-hour customer footfall forecasting."
    )

    prediction_file = "data/footfall_predictions.csv"

    try:
        forecast = pd.read_csv(prediction_file)

        forecast["hour_timestamp"] = pd.to_datetime(
            forecast["hour_timestamp"]
        )

        selected_store = st.selectbox(
            "Select Retail Store",
            sorted(forecast["store_name"].unique()),
            key="prediction_store"
        )

        store_forecast = forecast[
            forecast["store_name"] == selected_store
        ].copy()

        # KPI calculations
        total_predicted = int(
            store_forecast["predicted_visits"].sum()
        )

        busiest = store_forecast.loc[
            store_forecast["predicted_visits"].idxmax()
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Predicted Visits",
            total_predicted
        )

        col2.metric(
            "Busiest Hour",
            busiest["hour_timestamp"].strftime("%I:%M %p")
        )

        col3.metric(
            "Highest Hourly Footfall",
            int(busiest["predicted_visits"])
        )

        # Forecast chart
        st.markdown("### Next 24 Hours - Footfall Forecast")

        fig_prediction = px.line(
            store_forecast,
            x="hour_timestamp",
            y="predicted_visits",
            markers=True,
            title=f"Predicted Customer Visits - {selected_store}",
            labels={
                "hour_timestamp": "Time",
                "predicted_visits": "Predicted Visits"
            }
        )

        fig_prediction.update_layout(
            paper_bgcolor="#0B1120",
            plot_bgcolor="#111B2E",
            font_color="#E2E8F0",
            xaxis_title="Hour",
            yaxis_title="Predicted Customer Visits"
        )

        st.plotly_chart(
            fig_prediction,
            width="stretch"
        )

        st.markdown("### Hourly Prediction Records")

        st.dataframe(
            store_forecast,
            width="stretch",
            hide_index=True
        )

        # Model Performance Evaluation
        st.markdown("### Model Performance Evaluation")

        evaluation_file = "data/model_evaluation.csv"

        if os.path.exists(evaluation_file):
            evaluation = pd.read_csv(evaluation_file)

            evaluation["hour_timestamp"] = pd.to_datetime(
                evaluation["hour_timestamp"]
            )

            errors = (
                evaluation["visits"] -
                evaluation["predicted_visits"]
            )

            mae_value = errors.abs().mean()
            rmse_value = (errors.pow(2).mean()) ** 0.5

            metric1, metric2 = st.columns(2)

            metric1.metric(
                "Test MAE",
                f"{mae_value:.2f} visits"
            )

            metric2.metric(
                "Test RMSE",
                f"{rmse_value:.2f} visits"
            )

            store_evaluation = evaluation[
                evaluation["store_name"] == selected_store
            ].sort_values("hour_timestamp")

            st.markdown("### Actual vs Predicted Visits")

            fig_evaluation = px.line(
                store_evaluation,
                x="hour_timestamp",
                y=["visits", "predicted_visits"],
                markers=True,
                title=f"Actual vs Predicted Footfall - {selected_store}",
                labels={
                    "hour_timestamp": "Time",
                    "value": "Customer Visits",
                    "variable": "Visit Type"
                }
            )
            
            
            fig_evaluation.update_layout(
                paper_bgcolor="#0B1120",
                plot_bgcolor="#111B2E",
                font=dict(
                    color="#E2E8F0",
                    size=13
                ),
                title=dict(
                    font=dict(
                        color="#FFFFFF",
                        size=18
                    )
                ),
                xaxis=dict(
                    title="Time",
                    color="#E2E8F0",
                    gridcolor="#334155"
                ),
                yaxis=dict(
                    title="Customer Visits",
                    color="#E2E8F0",
                    gridcolor="#334155"
                ),
                legend=dict(
                    title="Visit Type",
                    font=dict(color="#FFFFFF")
                )
            )



            st.plotly_chart(
                fig_evaluation,
                width="stretch"
            )

            st.download_button(
                "Download Model Evaluation CSV",
                data=evaluation.to_csv(index=False).encode("utf-8"),
                file_name="geopulse_model_evaluation.csv",
                mime="text/csv"
            )

        else:
            st.info(
                "Model evaluation file not found. "
                "Please run: python prediction_model.py"
            )


        st.caption(
            "Model: Random Forest Regression | "
            "Forecast: 24 hours | "
            "Dataset: Simulated retail mobility records. "
            "Predictions are experimental and not validated "
            "against real-world retail traffic."
        )

    except FileNotFoundError:
        st.warning(
            "Prediction file not found. "
            "Please run: python prediction_model.py"
        )

# ---------------------------------
# 10. BUSINESS INSIGHTS
# ---------------------------------

st.markdown("---")

st.markdown(
    '<div class="section-title">💡 Business Insights</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="insight">🏬 <b>Top performing store:</b> '
    f'{top_store} has the highest number of visits '
    f'in the selected data.</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="insight">🕒 <b>Peak activity:</b> '
    f'The busiest recorded hour is approximately '
    f'{peak_hour}:00.</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="insight">⏱️ <b>Customer engagement:</b> '
    f'Average recorded visit duration is '
    f'{average_dwell:.1f} minutes.</div>',
    unsafe_allow_html=True
)

# ---------------------------------
# 11. FOOTER
# ---------------------------------

st.markdown("""
<div class="footer">
    <b>GeoPulse</b> | Hyper-Local Retail Mobility Analytics
    <br>
    Built with Python, Streamlit, Pandas, Plotly and Folium
    <br>
    Educational project using simulated data
</div>
""", unsafe_allow_html=True)
