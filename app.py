import streamlit as st
import pandas as pd
import folium
from folium.plugins import HeatMap

# Page configuration
st.set_page_config(
    page_title="AI Crime Hotspot Detection",
    page_icon="🚨",
    layout="wide"
)

# Title
st.title("🚨 AI Crime Hotspot Detection")

st.markdown("""
This application analyzes crime data and visualizes **crime hotspots**
using geospatial mapping.
""")

# Load dataset
df = pd.read_csv("data/crimes.csv", nrows=100000)
df = df.dropna(subset=["Latitude", "Longitude"])

# Sidebar
st.sidebar.header("About")
st.sidebar.write("""
This project analyzes crime patterns and displays
high-risk areas using heatmap visualization.
""")

# Layout columns
col1, col2 = st.columns([1,2])

with col1:
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

with col2:
    st.subheader("Crime Hotspot Map")

    m = folium.Map(location=[41.8781, -87.6298], zoom_start=11)
    heat_data = df[['Latitude','Longitude']].values.tolist()
    HeatMap(heat_data).add_to(m)

    st.components.v1.html(m._repr_html_(), height=600)
    st.caption("Developed by Vaishnavi | AI Crime Hotspot Detection Project")