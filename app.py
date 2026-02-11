import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from modules import overview, cleaning_module, eda_module, prediction

# Page Configuration
st.set_page_config(
    page_title="Vocational Assessment 2024",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Rich Aesthetics)
st.markdown("""
<style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    h1 {
        color: #1e3a8a;
    }
    h2 {
        color: #1e40af;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.sidebar.title("🩺 Vocational Assessment 2024")
    st.sidebar.markdown("---")
    
    menu = [
        "Dashboard & Statistics",
        "Data Quality & Cleaning",
        "Population Insights (EDA)",
        "Correlation & Prediction"
    ]
    
    choice = st.sidebar.radio("Navigate", menu)
    
    # Load Data (Cached)
    DATA_PATH = "4_smoking_driking_dataset.csv"
    with st.spinner("Loading 200,000 records..."):
        df_raw = load_data(DATA_PATH)
        
    if df_raw.empty:
        st.warning("No data found or error loading data.")
        return

    # Persist cleaned data in session state across the app
    if "df_cleaned" not in st.session_state:
        st.session_state.df_cleaned = df_raw.copy()
    
    # Use cleaned data for analysis modules unless raw is needed
    df_current = st.session_state.df_cleaned

    # Routing
    if choice == "Dashboard & Statistics":
        overview.run(df_current)
    elif choice == "Data Quality & Cleaning":
        cleaning_module.run(df_raw) # cleaning_module handles its own session state internal lookups
    elif choice == "Population Insights (EDA)":
        eda_module.run(df_raw) # eda_module handles internal state for cleaned data
    elif choice == "Correlation & Prediction":
        prediction.run(df_current)

if __name__ == "__main__":
    main()
