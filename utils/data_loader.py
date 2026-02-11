import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data(file_path: str, nrows: int = 200000) -> pd.DataFrame:
    """
    Loads the dataset from a CSV file with caching.
    Limits the number of rows to the specified amount for performance.
    """
    if not os.path.exists(file_path):
        st.error(f"File not found: {file_path}")
        return pd.DataFrame()
    
    try:
        # Load data, limiting to nrows
        df = pd.read_csv(file_path, nrows=nrows)
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

def get_data_stats(df: pd.DataFrame) -> dict:
    """
    Returns basic statistics about the dataset.
    """
    stats = {
        "Total Records": len(df),
        "Total Columns": len(df.columns),
        "Missing Values": df.isnull().sum().sum(),
        "Duplicate Records": df.duplicated().sum(),
        "Memory Usage (MB)": df.memory_usage(deep=True).sum() / (1024**2)
    }
    return stats
