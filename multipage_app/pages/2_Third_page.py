import streamlit as st

st.set_page_config(page_title="Third page")
st.title("Third page")
st.write("Visits counted:", st.session_state.get("visits", 0))