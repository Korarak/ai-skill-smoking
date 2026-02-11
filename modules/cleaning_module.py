import streamlit as st
import pandas as pd
from utils.cleaning_logic import clean_dataset_v2, remove_duplicates, get_cleaning_comparison
from utils.data_audit import display_audit_ui

def run(df: pd.DataFrame):
    st.header("🧽 Module 2: Advanced Cleaning Module")
    
    # Persistent cleaned data in session state
    if "df_cleaned" not in st.session_state:
        st.session_state.df_cleaned = df.copy()

    # Sidebar / Toolbar for Cleaning Options
    st.subheader("1. Cleaning Strategies")
    
    col1, col2 = st.columns(2)
    
    with col1:
        missing_strategy = st.radio(
            "Select Missing Value Strategy:",
            ["Fill Mode", "Fill Mean", "Fill 'Unknown'", "Drop Rows"],
            help="Choose how to handle null values in the dataset."
        )
    
    with col2:
        st.write("---")
        if st.button("🚀 Apply Cleaning Strategy", use_container_width=True):
            with st.spinner("Processing..."):
                st.session_state.df_cleaned = clean_dataset_v2(
                    st.session_state.df_cleaned, 
                    missing_strategy=missing_strategy
                )
                st.success(f"Applied '{missing_strategy}' strategy!")

        if st.button("👯 Remove Duplicates", use_container_width=True):
            before_count = len(st.session_state.df_cleaned)
            st.session_state.df_cleaned = remove_duplicates(st.session_state.df_cleaned)
            after_count = len(st.session_state.df_cleaned)
            st.info(f"Removed {before_count - after_count} duplicate records.")

    st.markdown("---")

    # 2. Comparison (Requirement 4)
    st.subheader("2. Before vs After Comparison")
    comparison_df = get_cleaning_comparison(df, st.session_state.df_cleaned)
    st.table(comparison_df)

    # 3. Data Audit on Cleaned Data
    st.markdown("---")
    st.subheader("3. Current Data Health (Cleaned)")
    display_audit_ui(st.session_state.df_cleaned)

    # Option to Reset
    if st.sidebar.button("♻️ Reset Cleaning"):
        st.session_state.df_cleaned = df.copy()
        st.sidebar.success("Reset successfully!")
        st.rerun()
