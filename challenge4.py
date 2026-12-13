import time
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Challenge Dashboard")   # first Streamlit command


# @st.cache_data: slow work runs once, then the result is reused
@st.cache_data
def load_devices():
    time.sleep(1)      # pretend this is a slow load
    return pd.DataFrame({
        "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
        "type": ["router", "switch", "access point", "router"],
        "open_issues": [12, 3, 0, 45],
    })


df = load_devices()

# st.sidebar: a filter in the left panel
st.sidebar.title("Filters")
chosen_type = st.sidebar.selectbox("Type", ["all"] + sorted(df["type"].unique()))

if chosen_type != "all":
    df = df[df["type"] == chosen_type]

st.title("Device Dashboard")

# st.columns: two metrics side by side
col1, col2 = st.columns(2)
col1.metric("Devices shown", len(df))
col2.metric("Total open issues", int(df["open_issues"].sum()))

st.dataframe(df)