import pandas as pd
import streamlit as st
import numpy as np

def check_quality(df: pd.DataFrame) -> pd.DataFrame:
    """
    Performs a comprehensive data quality audit on the input DataFrame.
    Returns a summary DataFrame of missing values and types.
    """
    # 1. Missing Value Analysis
    missing_count = df.isnull().sum()
    missing_percent = (missing_count / len(df)) * 100
    
    # 2. Data Type Analysis
    dtypes = df.dtypes
    
    # 3. Unique Value Analysis
    uniques = df.nunique()
    
    # Combine into a summary dataframe
    summary_df = pd.DataFrame({
        "Data Type": dtypes.astype(str),
        "Missing Count": missing_count,
        "Missing %": missing_percent.map("{:.2f}%".format),
        "Unique Values": uniques
    })
    
    return summary_df

def display_audit_ui(df: pd.DataFrame):
    """
    Renders the data audit results using Streamlit components.
    """
    st.subheader("🕵️ Data Quality Audit")
    
    # High-level metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", f"{len(df):,}")
    col2.metric("Columns", len(df.columns))
    col3.metric("Duplicates", df.duplicated().sum())
    
    # Inconsistent/Invalid Data Flags
    invalid_age = 0
    if 'age' in df.columns:
        invalid_age = len(df[(df['age'] > 100) | (df['age'] < 15)])
    
    col4.metric("Invalid Age (<15 or >100)", invalid_age, delta_color="inverse")
    
    # Summary Table
    st.write("**Field-Level Analysis**")
    summary = check_quality(df)
    
    # Highlight missing values in the dataframe styling
    def highlight_missing(s):
        return ['background-color: #ffcccc' if v > 0 else '' for v in s] if s.name == "Missing Count" else ['' for _ in s]

    st.dataframe(
        summary.style.apply(highlight_missing, axis=0), 
        width='stretch'
    )
    
    # Specific Rule Validation
    if invalid_age > 0:
        st.warning(f"⚠️ **Action Required**: {invalid_age} records have age values outside the realistic bounds (15-100).")
        if st.checkbox("View Invalid Age Records"):
            st.dataframe(df[(df['age'] > 100) | (df['age'] < 15)].head(100), width='stretch')
