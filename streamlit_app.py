import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Config
st.set_page_config(page_title="Shipment Tracker", layout="wide")
st.title("🚢 Orders by Country Pie Chart")

# 2. Load Data (Using Excel)
@st.cache_data
def load_data():
    # This matches your exact filename
    return pd.read_excel('Shipments.xlsx')

try:
    df = load_data()

    # 3. Process Data
    # Count unique order IDs so we don't double-count items
    country_data = df.groupby('ship_country')['order_id'].nunique().reset_index()
    country_data.columns = ['Country', 'Order Count']
    country_data = country_data.sort_values(by='Order Count', ascending=False)

    # 4. Create Visualization
    fig = px.pie(
        country_data, 
        values='Order Count', 
        names='Country', 
        hole=0.4,
        title="Total Unique Orders by Destination Country"
    )
    
    st.plotly_chart(fig, use_container_width=True)

except Exception as e:
    st.error(f"Could not load Shipments.xlsx. Error: {e}")