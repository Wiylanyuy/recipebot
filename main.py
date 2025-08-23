import streamlit as st
import sys

try:
    import bcrypt
except ImportError:
    st.error("The 'bcrypt' library is not installed. Please install it using: pip install bcrypt")
    st.stop()

st.set_page_config(page_title="Cameroonian Nutrition Chatbot", page_icon="🍲")

# Initialize session state for login status
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = None

st.title("Welcome to the Cameroonian Nutrition Chatbot")
st.write("Please sign in or sign up to continue.")

# If not logged in, default to sign-in page
if not st.session_state["logged_in"]:
    # Streamlit will automatically show the pages in the sidebar.
    # We don't need to explicitly call them here.
    pass
else:
    # If logged in, the chatbot page will be accessible via the sidebar.
    # We can add a logout button here or on the chatbot page.
    st.sidebar.write(f"Welcome, {st.session_state["username"]}!")
    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["username"] = None
        st.switch_page("main.py") # Redirect to main page (which will show sign-in/sign-up)