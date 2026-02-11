import streamlit as st
import plotly.express as px

def run(df):
    st.header("📈 Module 3: Population Insights (EDA)")
    
    # Use cleaned data if available
    df_to_use = st.session_state.get('df_cleaned', df)
    
    st.subheader("Interactive Visualizations")
    
    analysis_type = st.radio(
        "Choose Analysis Type",
        ["Correlation Heatmap", "Target Comparison", "Multi-Variable Analysis"]
    )
    
    if analysis_type == "Correlation Heatmap":
        numeric_df = df_to_use.select_dtypes(include=['number'])
        corr = numeric_df.corr()
        fig = px.imshow(corr, text_auto=True, aspect="auto", title="Feature Correlation Heatmap", color_continuous_scale='RdBu_r')
        st.plotly_chart(fig, width='stretch')
        
    elif analysis_type == "Target Comparison":
        col1, col2 = st.columns(2)
        with col1:
            if 'SMK_stat_type_cd' in df_to_use.columns:
                fig_smk = px.histogram(df_to_use, x='SMK_stat_type_cd', color='sex', barmode='group', title="Smoking Status by Gender")
                st.plotly_chart(fig_smk, width='stretch')
        with col2:
            if 'DRK_YN' in df_to_use.columns:
                fig_drk = px.histogram(df_to_use, x='DRK_YN', color='sex', barmode='group', title="Drinking Status by Gender")
                st.plotly_chart(fig_drk, width='stretch')
                
    elif analysis_type == "Multi-Variable Analysis":
        st.write("Analyze relationships between body signals.")
        var_x = st.selectbox("Select X-Axis", df_to_use.select_dtypes(include=['number']).columns, index=0)
        var_y = st.selectbox("Select Y-Axis", df_to_use.select_dtypes(include=['number']).columns, index=1)
        var_color = st.selectbox("Select Color Variable", ['sex', 'SMK_stat_type_cd', 'DRK_YN'])
        
        sample_size = min(5000, len(df_to_use))
        df_sample = df_to_use.sample(sample_size)
        
        fig = px.scatter(df_sample, x=var_x, y=var_y, color=var_color, opacity=0.5, 
                         title=f"{var_x} vs {var_y} (Sample size: {sample_size})",
                         trendline="ols" if len(df_sample) < 10000 else None)
        st.plotly_chart(fig, width='stretch')
