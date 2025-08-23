import streamlit as st
from utils import authenticate_user

st.title("🔒 Sign In")

with st.form("signin_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    submitted = st.form_submit_button("Login")

    if submitted:
        if authenticate_user(username, password):
            st.success("Logged in successfully!")
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.switch_page("pages/chatbot.py") # Redirect to chatbot page
        else:
            st.error("Invalid username or password.")
