import streamlit as st
import pandas as pd
from utils.data_audit import display_audit_ui
from utils.cleaning_logic import clean_dataset_v2, detect_outliers_iqr

def run(df):
    st.header("🧹 Module 2: Data Quality & Cleaning")
    
    st.write("This module identifies 'Dirty Data' and performs preprocessing steps.")
    
    # 1. Advanced Data Audit
    display_audit_ui(df)
        
    # 2. Cleaning Operation
    st.subheader("2. Run Cleaning Pipeline")
    if st.button("Apply Cleaning Logic"):
        with st.spinner("Cleaning 200,000 records..."):
            df_cleaned = clean_dataset(df.copy())
            st.session_state['df_cleaned'] = df_cleaned
            st.success("Cleaning complete!")
            
    # Check if cleaned data exists in session state
    if 'df_cleaned' in st.session_state:
        df_cleaned = st.session_state['df_cleaned']
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Before Cleaning Statistics**")
            st.write(f"Rows: {len(df)}")
            st.write(f"Total Nulls: {df.isnull().sum().sum()}")
            
        with col2:
            st.write("**After Cleaning Statistics**")
            st.write(f"Rows: {len(df_cleaned)}")
            st.write(f"Total Nulls: {df_cleaned.isnull().sum().sum()}")
            
        # Outlier Detection
        st.subheader("3. Outlier Detection (IQR Method)")
        col_to_check = st.selectbox("Select Column for Outlier Analysis", df_cleaned.select_dtypes(include=['number']).columns)
        outliers = detect_outliers_iqr(df_cleaned, col_to_check)
        
        if not outliers.empty:
            st.warning(f"Detected {len(outliers)} outliers in '{col_to_check}'.")
            st.dataframe(outliers.head(50), width='stretch')
        else:
            st.success(f"No outliers detected in '{col_to_check}'.")
    else:
        st.info("Click 'Apply Cleaning Logic' to see the transformation.")
