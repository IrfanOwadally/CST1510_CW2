"""
session.py - Week 11: remember who is logged in. (st.session_state survives page reruns.)
"""

# Import the library streamlit and name it to st 
import streamlit as st

# Define a function which is called init_session()
def init_session():
    """Make sure the three login values exist."""
    # Run the first time if the key does not exist yet
    if "logged_in" not in st.session_state:
        # Set the session logged_in to False
        st.session_state["logged_in"] = False
        # No username has been logged in yet
        st.session_state["username"] = ""
        # No role is stored yet
        st.session_state["role"] = ""

# Define a function which is called log_in(username, role)
def log_in(username, role):
    # Set the session logged_in to True
    st.session_state["logged_in"] = True
    # Store the username that has succeeded
    st.session_state["username"] = username
    # Give the role dpending which username has been used
    st.session_state["role"] = role

# Define a function which is called log_out()
def log_out():
    # Log out the user by changing logged_in to False
    st.session_state["logged_in"] = False
    # Remove the username that has been stored
    st.session_state["username"] = ""
    # Remove the role that has been stored
    st.session_state["role"] = ""

# Define a function which is called require_login()
def require_login():
    """Put this at the top of every page that needs a login. Logged out? The page stops here."""
    # Check the databse if login value is existed
    init_session()
    # Check whether the user is not logged in
    if not st.session_state["logged_in"]:
        # Display a warning message to the user who has not logged in yet 
        st.warning("Please log in first: go to the Home page.")
        # Stop the script so the rest of the page is not displayed
        st.stop()
    # Display the username in bold in the sidebar
    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")