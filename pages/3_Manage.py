"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

# Import the library panadas and name it to pd to organise the structure
import pandas as pd
# Import the library streamlit and name it to st
import streamlit as st

# Define a function called connect_database to open the database connection
from app_model.db import connect_database
# Define functions called add_record, delete_record, get_all_records, get_columns, update_record to add, delete, read and update records, and list the column name
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
# Define a function called require_login so as to block the users who are not logged in
from app_model.session import require_login

# Give a title and set layout to full wide
st.set_page_config(page_title="Manage", layout="wide")
# Send user to the login page if they are not logged in
require_login()

# Give a name of title
st.title("Manage the data")
# Create a variable so that it stores the called function to open the connection to database
conn = connect_database()

# Create a variable so that it loads all record into a panda DataFrame
df = get_all_records(conn)

# Check the condition if the Database is empty
if df.empty:
    # Display a message to the user on how to load data into a database
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    # Stop the streamlit running
    st.stop()

# Create a variable to display a list of columns
columns = get_columns(conn)
# Create a variable so that it stores if True for each number of column and False for each text column
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

# Create a three tabs on the page
add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

# Add a row tab so as to input values for each column, click Add row so as to save the new row
with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            add_record(conn, values)
            st.success("Row added.")

# Edit a row or column so as to enter new values, and then click save change button to update it
with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id.")

# Delete a row so as to remove an existing row
with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

# Close the database connection
conn.close()