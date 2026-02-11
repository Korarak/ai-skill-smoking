import pandas as pd
import numpy as np

def generate_auto_insights(df: pd.DataFrame) -> str:
    """
    Generates automated insights based on correlations and category averages.
    Returns a strictly formatted string.
    """
    if df.empty:
        return "No data available for insight generation."

    # Identify numeric and categorical columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    insights = []

    # 1. Category Insight (e.g., Highest avg SBP by Gender)
    if 'SBP' in numeric_cols and 'sex' in cat_cols:
        avg_target = df.groupby('sex')['SBP'].mean()
        highest_cat = avg_target.idxmax()
        highest_val = avg_target.max()
        
        insights.append(f"""
**Insight 1: Demographic Risk Factor**
- **What:** {highest_cat} group shows the highest average Systolic Blood Pressure ({highest_val:.2f} mmHg).
- **Why:** Group-based statistical mean comparison identifies {highest_cat} as the primary demographic with elevated blood pressure.
- **So What:** Target {highest_cat} individuals for aggressive cardiovascular health screening and stress management programs.
        """)

    # 2. Correlation Insight (e.g., Age vs SBP)
    if 'age' in numeric_cols and 'SBP' in numeric_cols:
        corr_val = df['age'].corr(df['SBP'])
        trend = "increases" if corr_val > 0 else "decreases"
        
        if abs(corr_val) > 0.1: # Significant enough
            insights.append(f"""
**Insight 2: Age-Related Health Trend**
- **What:** As Age increases, Systolic Blood Pressure tends to {trend}.
- **Why:** Pearson Correlation Coefficient of {corr_val:.2f} indicates a measurable linear relationship between maturing age and blood pressure elevation.
- **So What:** Implement age-specific threshold monitoring, as preventive hypertensive care becomes critical for the aging population.
            """)

    # 3. Correlation Insight (e.g., Waistline vs Blood Sugar)
    if 'waistline' in numeric_cols and 'BLDS' in numeric_cols:
        corr_val = df['waistline'].corr(df['BLDS'])
        if abs(corr_val) > 0.2:
             insights.append(f"""
**Insight 3: Metabolic Association**
- **What:** Significant positive correlation detected between Waistline measurement and Fasting Blood Sugar levels.
- **Why:** Correlation analysis ({corr_val:.2f}) suggests a direct link between visceral adiposity and glycemic regulation challenges.
- **So What:** Promote waist-to-height ratio monitoring as a secondary screening tool for diabetic risk prevention.
            """)

    return "\n\n".join(insights) if insights else "No significant statistical patterns detected in this data sample."
