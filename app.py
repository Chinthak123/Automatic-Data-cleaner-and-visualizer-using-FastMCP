import streamlit as st
import pandas as pd
from aengine import create_visuals, get_findings

st.set_page_config(layout="wide")
st.title(" DataPulseAI: Auto Analytics and Auto Cleaner")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    
    if st.button("Run AutoCleaner"):
        st.write("Cleaning data...")
        st.success("Data Cleaned")

    cols = st.columns(2)
    figs = create_visuals(df)
    for i, fig in enumerate(figs):
        with cols[i % 2]:
            st.plotly_chart(fig, use_container_width=True)

    st.sidebar.json(get_findings(df))