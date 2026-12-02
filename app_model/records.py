"""
records.py - Week 10: your API data, stored in the 'records' table.

The table is created from raw.csv, so its columns are whatever your data has.
Each row can be found by its row_id (SQLite's built-in rowid).
"""

# Import the library pandas to organise the data as pd
import pandas as pd

# Create a constant so that it stores the name of the table that will never change
TABLE = "records"

# Define a function which is called load_csv(conn, csv_path)
def load_csv(conn, csv_path):
    """Copy a CSV file into the records table (replacing what was there). Returns the number of rows."""
    # Create a variable so that it reads the CSV file
    df = pd.read_csv(csv_path)
    # Move the DataFrame into Database as a TABLE
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    # Return how many DataFrames were loaded
    return len(df)


# Define a function which is called get_columns(conn)
def get_columns(conn):
    """The column names of the records table."""
    # Create a variable so that it executes the SQL commands
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
    # Return Specific the column that needs to be displayed
    return [column[0] for column in cur.description]


# Define a function which is called get_all_records(conn)
def get_all_records(conn):
    """Every row, as a table, with a row_id column at the front."""
    # Return every row with its columns
    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", conn)


# Define a function which is called count_records(conn)
def count_records(conn):
    # Create a variable so that it executes SQL commands
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
    # Return the first matching row with index 0
    return cur.fetchone()[0]


# Define a function which is called _check_column(conn, column)
def _check_column(conn, column):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""
    # Check the condition if the name is not found in the table column
    if column not in get_columns(conn):
        # Handling exception
        raise ValueError(f"Unknown column: {column}")

# Define a function which is called search_records(conn, column, text)
def search_records(conn, column, text):
    """Rows where a column contains some text."""
    # Call the function of _check_column(conn, column) if the column name exists
    _check_column(conn, column)
    # Create a variable so that it stores SQL script
    sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"
    # Return rows where the contains text
    return pd.read_sql(sql, conn, params=(f"%{text}%",))


# Define a function which is called add_record(conn, values)
def add_record(conn, values):
    """INSERT one row. 'values' is a dictionary {column: value}."""
    # Loop to check at each each column name
    for column in values:
        # Call the function _check_column(conn, column) if the column name exists
        _check_column(conn, column)
    # Create a variable so that it joins the columns with commas
    names = ", ".join(values)
    # Create a variable so that it inserts ? placeholder per column with commas 
    marks = ", ".join("?" for _ in values)
    # Create a variable so that it executes SQL commands
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(f"INSERT INTO {TABLE} ({names}) VALUES ({marks})", tuple(values.values()))
    # Save the database file
    conn.commit()

# Define a function which is called update_record(conn, row_id, column, value)
def update_record(conn, row_id, column, value):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""
    # Call the function _check_column(conn, column) if the column name exists
    _check_column(conn, column)
    # Create a variable so that it executes SQL commands
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?", (value, row_id))
    # Save the database file
    conn.commit()
    # Return how many rows the UPDATE change
    return cur.rowcount


# Define a function which is called delete_record(conn, row_id)
def delete_record(conn, row_id):
    """DELETE one row. Returns how many rows were deleted."""
    # Create a variable so that it executes SQL commands
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))
    # Save the database file
    conn.commit()
    # Return how many rows the UPDATE change
    return cur.rowcount