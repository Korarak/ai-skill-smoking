import pandas as pd
import numpy as np

def clean_dataset_v2(df: pd.DataFrame, missing_strategy: str = "Fill Mode") -> pd.DataFrame:
    """
    Enhanced cleaning logic supporting various missing value strategies.
    Args:
        df: The dataframe to clean.
        missing_strategy: One of ['Drop Rows', 'Fill Mean', 'Fill Mode', 'Fill Unknown'].
    """
    df = df.copy()

    # 1. Automatic Type Conversion (Requirement 3)
    # Convert object columns to numeric where possible, handle errors with coerce
    for col in df.columns:
        if df[col].dtype == 'object':
            # Check if it's more likely numeric (contains digits)
            # We try to convert all object columns that aren't clearly categorical
            # Actually, per requirement, just attempt auto-convert where applicable
            converted = pd.to_numeric(df[col], errors='coerce')
            # If the percentage of NaNs didn't increase dramatically, or if it was almost all numbers
            # For this assessment, we'll be proactive
            if converted.notnull().mean() > 0.5: # If more than 50% are numbers
                 df[col] = converted

    # 2. Handling Missing Values (Requirement 1)
    if missing_strategy == "Drop Rows":
        df = df.dropna()
    elif missing_strategy == "Fill Mean":
        for col in df.select_dtypes(include=[np.number]).columns:
            df[col] = df[col].fillna(df[col].mean())
    elif missing_strategy == "Fill Mode":
        for col in df.columns:
            if df[col].isnull().sum() > 0:
                mode_val = df[col].mode()
                if not mode_val.empty:
                    df[col] = df[col].fillna(mode_val[0])
    elif missing_strategy == "Fill 'Unknown'":
        df = df.fillna("Unknown")

    # 3. Specific String Cleaning (Fixing the previous bug)
    if 'sex' in df.columns:
        df['sex'] = df['sex'].astype(str).str.strip().str.capitalize()
    
    if 'DRK_YN' in df.columns:
        df['DRK_YN'] = df['DRK_YN'].astype(str).str.strip().str.upper()
    
    # 4. Final Arrow Compatibility Check (Resolve serialization issue)
    # Ensure no mixed types in object columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].astype(str)

    return df

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicate records from the dataframe.
    """
    return df.drop_duplicates()

def get_outlier_bounds(df: pd.DataFrame, column: str):
    """
    Calculates IQR and outlier bounds for a numeric column.
    """
    if column not in df.columns or not pd.api.types.is_numeric_dtype(df[column]):
        return None, None, None, None, None
        
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return Q1, Q3, IQR, lower_bound, upper_bound

def cap_outliers(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Caps outliers in a numeric column using the IQR method.
    """
    _, _, _, lower_bound, upper_bound = get_outlier_bounds(df, column)
    if lower_bound is None:
        return df
        
    df[column] = df[column].clip(lower=lower_bound, upper=upper_bound)
    return df

def get_cleaning_comparison(df_before: pd.DataFrame, df_after: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a comparison summary between two dataframes.
    """
    comp = pd.DataFrame({
        "Metric": ["Row Count", "Column Count", "Missing Values Count", "% Missing Values"],
        "Before": [
            str(len(df_before)),
            str(len(df_before.columns)),
            str(df_before.isnull().sum().sum()),
            f"{(df_before.isnull().sum().sum() / (df_before.size if df_before.size > 0 else 1)) * 100:.2f}%"
        ],
        "After": [
            str(len(df_after)),
            str(len(df_after.columns)),
            str(df_after.isnull().sum().sum()),
            f"{(df_after.isnull().sum().sum() / (df_after.size if df_after.size > 0 else 1)) * 100:.2f}%"
        ]
    })
    return comp
