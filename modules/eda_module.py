import streamlit as st
import pandas as pd
import plotly.express as px
from utils.cleaning_logic import get_outlier_bounds, cap_outliers

def run(df_raw: pd.DataFrame):
    st.header("📈 Module 3: Enhanced Population Insights (EDA)")
    
    # Use cleaned data from session state as primary source
    if "df_cleaned" not in st.session_state:
        st.session_state.df_cleaned = df_raw.copy()
    
    df = st.session_state.df_cleaned
    
    # Check for large dataset and sample for performance
    SAMPLE_THRESHOLD = 50000
    is_sampled = len(df) > SAMPLE_THRESHOLD
    df_plot = df.sample(SAMPLE_THRESHOLD) if is_sampled else df

    tab1, tab2 = st.tabs(["🕵️ Outlier Exploration", "📊 Distribution Analysis"])

    with tab1:
        st.subheader("1. Outlier Detection & Capping")
        
        num_cols = df.select_dtypes(include=['number']).columns.tolist()
        selected_col = st.selectbox("Select Numeric Column for Outlier Analysis", num_cols)
        
        if selected_col:
            Q1, Q3, IQR, low, high = get_outlier_bounds(df, selected_col)
            
            # Stats Display
            c1, c2, c3 = st.columns(3)
            c1.metric("Q1 (25th)", f"{Q1:.2f}")
            c2.metric("Q3 (75th)", f"{Q3:.2f}")
            c3.metric("IQR", f"{IQR:.2f}")
            
            st.info(f"**Bounds**: Lower: `{low:.2f}` | Upper: `{high:.2f}`")
            
            # Boxplot Visualization
            fig_box = px.box(df_plot, y=selected_col, title=f"Boxplot of {selected_col} (Sampled: {is_sampled})",
                             points="outliers", color_discrete_sequence=['#1e40af'])
            st.plotly_chart(fig_box, width='stretch')
            
            # Capping Action
            if st.button(f"🧢 Cap Outliers for {selected_col}"):
                st.session_state.df_cleaned = cap_outliers(st.session_state.df_cleaned, selected_col)
                st.success(f"Successfully capped outliers for {selected_col}!")
                st.rerun()

    with tab2:
        st.subheader("2. Distribution Analysis")
        
        col_type = st.radio("Select Analysis Type:", ["Numeric (Histograms)", "Categorical (Pie Charts)"])
        
        if col_type == "Numeric (Histograms)":
            hist_col = st.selectbox("Select Feature for Histogram", num_cols)
            bins = st.slider("Number of Bins", 5, 100, 30)
            fig_hist = px.histogram(df_plot, x=hist_col, nbins=bins, title=f"Distribution of {hist_col}",
                                    color_discrete_sequence=['#1e3a8a'], marginal="rug")
            st.plotly_chart(fig_hist, width='stretch')
            
        else:
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            if not cat_cols:
                st.warning("No categorical columns found.")
            else:
                pie_col = st.selectbox("Select Feature for Pie Chart", cat_cols)
                
                # Performance Requirement: Limit top 10
                counts = df[pie_col].value_counts().head(10)
                fig_pie = px.pie(values=counts.values, names=counts.index, 
                                 title=f"Top 10 Categories in {pie_col}", hole=0.4)
                st.plotly_chart(fig_pie, width='stretch')

    if is_sampled:
        st.caption(f"ℹ️ Charts are rendered using a random sample of {SAMPLE_THRESHOLD} records for performance optimization.")
