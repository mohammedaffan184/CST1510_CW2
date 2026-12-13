import streamlit as st

st.title("User Registration")

with st.form("registration_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Register")

    if submitted:
        st.success(f"Registered {username} .")