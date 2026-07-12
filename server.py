from fastapi import FastAPI
from fastmcp import FastMCP
import pandas as pd
from aengine import clean_data, get_findings
app = FastAPI()
mcp = FastMCP("DataPulseAgent")
@mcp.tool
def analyze_dataset(file_path: str) -> dict:
    df = pd.read_csv(file_path)
    return get_findings(df)

@mcp.tool
def auto_clean_dataset(file_path: str) -> str:
    df = pd.read_csv(file_path)
    cleaned_df = clean_data(df)
    save_path = file_path.replace(".csv", "_cleaned.csv")
    cleaned_df.to_csv(save_path, index=False)
    return f"Cleaned {len(df) - len(cleaned_df)} rows. Saved to: {save_path}"

if __name__ == "__main__":
    mcp.run()
    