
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="OceanVision Dashboard",
    page_icon="🌊",
    layout="wide"
)

# Dashboard title
st.title("🌊 OceanVision")
st.subheader("Oceanographic Data Analytics Dashboard")

st.write(
    "Explore ocean temperature, salinity and other "
    "oceanographic parameters."
)

# Sample Sea Surface Temperature data
data = {
    "Month": [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ],
    "Temperature": [
        27.1, 27.5, 28.2, 29.1,
        29.8, 28.9, 27.5, 27.0,
        27.4, 28.0, 27.8, 27.3
    ]
}

df = pd.DataFrame(data)

# Display data
st.subheader("Sea Surface Temperature (SST)")
st.dataframe(df, use_container_width=True)

# Interactive chart
fig = px.line(
    df,
    x="Month",
    y="Temperature",
    markers=True,
    title="Monthly Sea Surface Temperature"
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Temperature (°C)"
)

st.plotly_chart(fig, use_container_width=True)

st.success("Welcome to your OceanVision project!")

