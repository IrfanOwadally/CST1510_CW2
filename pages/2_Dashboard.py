"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

# Which has the highest average id per name?

# Import the library streamlit and name it to st
import streamlit as st

# Define a function called connect_database to open the database connection
from app_model.db import connect_database
# Define a function called get_all_records so as to read each record into a DataFrame
from app_model.records import get_all_records
# Define a function called require_login so as to block users who are not logged in
from app_model.session import require_login

# Give a title and set layout to full wide
st.set_page_config(page_title="Dashboard", layout="wide")
# Send user to the login page if they are not logged in
require_login()

# Give a name of title
st.title("Dashboard")
# Create a variable so that it stores the called function to open the connection to database
conn = connect_database()
# Create a variable so that it loads all record into a panda DataFrame
df = get_all_records(conn)
# Close the Database connection
conn.close()

# Check the condition if the Database is empty
if df.empty:
    # Display a message to the user on how to load data into a database
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    # Stop the streamlit running
    st.stop()

# choose what to look at
# Create a variable so that it creates a list of column which can contain only text
text_columns = list(df.select_dtypes(exclude="number").columns)
# Create a variable so it creates a list of the number columns 
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

# Create a variable so that it creates a sidebar dropdown
category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

# Check the condition if whether the filters removed every row
if df.empty:
    # Display a warning message
    st.warning("No rows match these filters.")
    # Stop the streamlit running
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))