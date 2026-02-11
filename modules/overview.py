import streamlit as st
import plotly.express as px
from utils.data_loader import get_data_stats
from utils.insight_generator import generate_auto_insights

def run(df):
    st.header("📊 Module 1: Dashboard & Data Statistics")
    
    # Overview Metrics
    stats = get_data_stats(df)
    cols = st.columns(4)
    cols[0].metric("Total Rows", f"{stats['Total Records']:,}")
    cols[1].metric("Total Cols", stats['Total Columns'])
    cols[2].metric("Missing Values", f"{stats['Missing Values']:,}")
    cols[3].metric("Duplicates", stats['Duplicate Records'])
    
    st.markdown("---")
    
    # Dataset Preview
    st.subheader("Data Preview (Sample)")
    st.dataframe(df.head(100), width='stretch')
    
    # Basic Distributions
    st.subheader("Major Feature Distributions")
    col1, col2 = st.columns(2)
    
    with col1:
        if 'sex' in df.columns:
            fig_sex = px.pie(df, names='sex', title="Gender Distribution", hole=0.4)
            st.plotly_chart(fig_sex, width='stretch')
            
    with col2:
        if 'age' in df.columns:
            fig_age = px.histogram(df, x='age', nbins=20, title="Age Distribution", color_discrete_sequence=['#1e40af'])
            st.plotly_chart(fig_age, width='stretch')

    st.markdown("---")
    st.subheader("💡 Automated AI Insights")
    with st.spinner("Generating statistical insights..."):
        insights = generate_auto_insights(df)
        st.info(insights)
