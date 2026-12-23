
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_loader import load_data
from src.utils import format_currency

# Page configuration
st.set_page_config(
    page_title="Swiggy Copilot",
    page_icon="🍔",
    layout="wide"
)

# Main heading
st.title("🍔 Swiggy Copilot")
st.subheader("AI-Powered Food Delivery Analytics Dashboard")

# Load dataset
df = load_data("orders.csv")

if df is not None:

    st.success("Dataset loaded successfully!")

    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Orders", len(df))

    with col2:
        st.metric("Total Revenue", format_currency(df["order_value"].sum()))

    with col3:
        st.metric("Average Order Value", format_currency(df["order_value"].mean()))

    with col4:
        st.metric("Average Rating", round(df["rating"].mean(), 2))

    # Interactive Filters
    st.subheader("🔍 Filter Orders")

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_restaurant = st.selectbox(
            "Select Restaurant",
            ["All"] + sorted(df["restaurant"].unique().tolist())
        )

    with col2:
        selected_status = st.selectbox(
            "Select Order Status",
            ["All"] + sorted(df["status"].unique().tolist())
        )

    with col3:
        selected_city = st.selectbox(
            "Select City",
            ["All"] + sorted(df["city"].unique().tolist())
        )

    # Apply Filters
    filtered_df = df.copy()

    if selected_restaurant != "All":
        filtered_df = filtered_df[
            filtered_df["restaurant"] == selected_restaurant
        ]

    if selected_status != "All":
        filtered_df = filtered_df[
            filtered_df["status"] == selected_status
        ]

    if selected_city != "All":
        filtered_df = filtered_df[
            filtered_df["city"] == selected_city
        ]

    # Order Details
    st.subheader("📋 Order Details")
    st.dataframe(filtered_df, use_container_width=True)

    # Restaurant Revenue Analysis
    st.subheader("🍽️ Restaurant-wise Revenue")

    revenue = filtered_df.groupby("restaurant")["order_value"].sum().reset_index()

    fig = px.bar(
        revenue,
        x="restaurant",
        y="order_value",
        title="Revenue by Restaurant",
        color="restaurant"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Delivery Analysis
    st.subheader("🛵 Delivery Time Analysis")

    fig2 = px.histogram(
        filtered_df,
        x="delivery_time",
        title="Distribution of Delivery Times"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Business Insights
    st.subheader("💡 Business Insights")

    if not filtered_df.empty:

        best_restaurant = (
            filtered_df.groupby("restaurant")["order_value"]
            .sum()
            .idxmax()
        )

        avg_delivery = filtered_df["delivery_time"].mean()
        avg_rating = filtered_df["rating"].mean()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.info(f"🏆 Top Restaurant: {best_restaurant}")

        with col2:
            st.info(f"🛵 Average Delivery: {avg_delivery:.1f} minutes")

        with col3:
            st.info(f"⭐ Average Rating: {avg_rating:.2f}/5")

        # Copilot Recommendations
        st.subheader("🤖 Copilot Recommendations")

        if avg_delivery > 40:
            st.warning("Delivery times are high. Improve delivery operations.")
        else:
            st.success("Delivery performance is good. Maintain current operations.")

        if avg_rating < 4:
            st.warning("Customer ratings are low. Improve food and service quality.")
        else:
            st.success("Customer satisfaction is good. Maintain service quality.")

        avg_order = filtered_df["order_value"].mean()

        if avg_order < 400:
            st.info("Average order value is low. Consider combo meals and upselling.")
        else:
            st.info("Average order value is healthy. Continue promoting popular meals.")

    else:
        st.warning("No orders available for the selected filters.")

else:
    st.error("Dataset not found. Please check the data folder.")
