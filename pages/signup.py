import streamlit as st
from utils import add_user

CAMEROON_REGIONS = [
    "Adamawa", "Centre", "East", "Far North", "Littoral",
    "North", "North-West", "South", "South-West", "West"
]

st.title("📝 Sign Up")

with st.form("signup_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")
    region = st.selectbox("Region of Origin", CAMEROON_REGIONS)
    tribe = st.text_input("Tribe")

    submitted = st.form_submit_button("Register")

    if submitted:
        if not username or not password or not confirm_password or not region or not tribe:
            st.error("Please fill in all fields.")
        elif password != confirm_password:
            st.error("Passwords do not match.")
        else:
            if add_user(username, password, region, tribe):
                st.success("Registration successful! Please proceed to login.")
                st.switch_page("pages/signin.py") # Redirect to signin page
            else:
                st.error("Username already exists. Please choose a different one.")
