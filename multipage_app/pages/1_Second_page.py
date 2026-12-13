import streamlit as st

st.set_page_config(page_title="Second page")
st.title("Second page")
st.write("Visits counted on the home page:", st.session_state.get("visits", 0))

if "visits" not in st.session_state:
    st.info("Go to the home page and press the button first.")