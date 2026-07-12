import pandas as pd
import plotly.express as px
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    num_cols = df.select_dtypes(include=['number']).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        df[col] = df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else "Unknown")
    return df

def get_findings(df):
    return {
        "rows": len(df),
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict()
    }
def create_visuals(df):
    num_df = df.select_dtypes(include=['number'])
    visuals = []
    
    if not num_df.empty:
        visuals.append(px.imshow(df.corr(numeric_only=True), title="Correlation Heatmap"))
    
    visuals.append(px.histogram(df, x=df.columns[0], title=f"Distribution of {df.columns[0]}"))
    
    if not num_df.empty:
        visuals.append(px.scatter_matrix(num_df, title="Feature Interaction Matrix"))
        
    cat_cols = df.select_dtypes(include=['object']).columns
    if len(cat_cols) > 0:
        visuals.append(px.sunburst(df, path=[cat_cols[0]], title="Composition Analysis"))
    
    if not num_df.empty:
        visuals.append(px.violin(num_df, box=True, title="Statistical Distribution"))
        
    if not num_df.empty:
        visuals.append(px.parallel_coordinates(num_df, title="Multidimensional Trends"))
        
    return visuals