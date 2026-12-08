"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""

# Import the library streamlit and name it to st
import streamlit as st

# Define a function called connect_database to open the database connection
from app_model.db import connect_database
# Define a function called create_user_table to create a user table
from app_model.schema import create_user_table
# Define functions called init_session, log_in, log_out to remember the user who has logged in
from app_model.session import init_session, log_in, log_out
# Define functions called get_user, login_user, register_user so as to look up, check and create users 
from app_model.users import get_user, login_user, register_user

# Give a title and set layout to full wide
st.set_page_config(page_title="CST1510 Data App", layout="wide")
# To ensure the logged value exists in session state
init_session()

# Create a variable so that it stores the called function to open the connection to database
conn = connect_database()
# Create a user table if it does not exist
create_user_table(conn)

# Give a title name
st.title("CST1510 Data App")

# Check the condition if user is already logged in 
if st.session_state["logged_in"]:
    # Display a successful message with the username
    st.success(f"You are logged in as {st.session_state['username']}.")
    # Prompt the user to use the menu of the left
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
    # Check the condition if user clicks a logout button
    if st.button("Log out"):
        # Log out the username and role that is given
        log_out()
        # Rerun the page after user has logged out
        st.rerun()
# Check the condition if the above criteria has not been met
else:
    # Create Log in and Register tabs
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    # Open login_tab
    with login_tab:
        # Insert the input in a login form
        with st.form("login_form"):
            # Create a variable so that it stored the username
            username = st.text_input("Username")
            # Create a variable so that it stores the hidden password
            password = st.text_input("Password", type="password")
            # Create a variable so that it creates a sumbit button
            submitted = st.form_submit_button("Log in")
            # Check the condition if the criteria has been met
        if submitted:
            # Verify the username and the password and return the message if true or false
            ok, message = login_user(conn, username, password)
            # Check the condition if the criteria has been met
            if ok:
                # Get the username from database and removes space from both ends
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                # Rerun  the page
                st.rerun()
            # Check the condition if the above criteria has not been met
            else:
                # Display an error message
                st.error(message)
    # Open register_tab
    with register_tab:
        # Insert all registration inputs in a register form
        with st.form("register_form"):
            # Create a variable so that it inserts a username
            new_name = st.text_input("Choose a username")
            # Create a variable so that it inserts the hidden password
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            # Create a variable so as to re-type the hidden password
            confirm = st.text_input("Confirm password", type="password")
            # Create a variable so that it creates submit button
            registered = st.form_submit_button("Register")
        # Check the condition if the criteria has been met
        if registered:
            # Check the condition if new password is not corresponding to confirm password
            if new_password != confirm:
                # Display an error message
                st.error("The two passwords do not match.")
            # Check the condition if the above criteria has not been met
            else:
                # Create a new user account with a true or false message
                ok, message = register_user(conn, new_name, new_password)
                # Check the condition if ok
                if ok:
                    # Display a successful message
                    st.success(message)
                # Check the condition if the above criteria has not been met
                else:
                    # Display an error message
                    st.error(message)

# Close the database connection
conn.close()