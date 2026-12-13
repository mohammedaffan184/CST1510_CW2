import streamlit as st
from session_guard import require_login

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.sidebar.button("Log in (demo)"):
    st.session_state.logged_in = True
if st.sidebar.button("Log out (demo)"):
    st.session_state.logged_in = False

require_login()

st.title("Protected Dashboard")
st.write("If you can see this, you are logged in.")