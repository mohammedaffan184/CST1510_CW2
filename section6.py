import streamlit as st
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import login_user

conn = connect_database()
create_user_table(conn)

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Log in")

if submitted:
    ok, message = login_user(conn, username, password)
    if ok:
        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.rerun()
    else:
        st.error(message)

if st.session_state.get("logged_in", False):
    st.success(f"Logged in as {st.session_state['username']}")

conn.close()