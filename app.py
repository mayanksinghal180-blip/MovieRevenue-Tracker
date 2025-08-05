import pandas as pd
import plotly.express as px
import streamlit as st

# Load the dataset
df = pd.read_csv('movie_revenue_data.csv')

# Data Cleaning
df['Weekly_Revenue'] = df['Weekly_Revenue'].astype(float)
df['Release_Date'] = pd.to_datetime(df['Release_Date'])

# Sidebar filters
st.sidebar.header("Filter Movies")
selected_genre = st.sidebar.selectbox("Select Genre", sorted(df['Genre'].unique()))
selected_region = st.sidebar.selectbox("Select Region", sorted(df['Region'].unique()))
selected_language = st.sidebar.selectbox("Select Language", sorted(df['Language'].unique()))

# Filtered Data
filtered_df = df[
    (df['Genre'] == selected_genre) &
    (df['Region'] == selected_region) &
    (df['Language'] == selected_language)
]

st.title("🎬 Movie Revenue Tracker")

# Total revenue per movie
total_revenue = filtered_df.groupby('Movie_Name')['Weekly_Revenue'].sum().reset_index()
st.subheader("💰 Total Revenue by Movie")
st.plotly_chart(px.bar(total_revenue, x='Movie_Name', y='Weekly_Revenue', title="Total Revenue"))

# Weekly trends
weekly_trend = filtered_df.groupby(['Movie_Name', 'Release_Week'])['Weekly_Revenue'].sum().reset_index()
st.subheader("📈 Weekly Revenue Trend")
fig = px.line(weekly_trend, x='Release_Week', y='Weekly_Revenue', color='Movie_Name', markers=True)
st.plotly_chart(fig)

# Region-wise split
region_split = df.groupby(['Movie_Name', 'Region'])['Weekly_Revenue'].sum().reset_index()
st.subheader("🌍 Region-wise Revenue Comparison")
st.plotly_chart(px.bar(region_split, x='Movie_Name', y='Weekly_Revenue', color='Region', barmode='group'))