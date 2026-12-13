import streamlit as st

api_key = st.secrets["AI_API_KEY"]
st.write("Key loaded, length:", len(api_key))