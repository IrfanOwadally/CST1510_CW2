"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""

# Import the library streamlit and name it to st
import streamlit as st

# Define a function called connect_database to open the database connection
from app_model.db import connect_database
# Define a function called count_records, get_all_records, get_columns, search_records to count, read the record, list the column, and search the record
from app_model.records import count_records, get_all_records, get_columns, search_records
# Define a function called require_login so as to block the users who are not logged in
from app_model.session import require_login

# Give a title and set layout to full wide
st.set_page_config(page_title="Data", layout="wide")
# Send user to the login page if they are not logged in
require_login()

# Give a name of title
st.title("Data")
# Create a variable so that it stores the called function to open the connection to database
conn = connect_database()

# List all the records, if the records table do not exist yet, display a message and stop
try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)

# Close the database connection
conn.close()