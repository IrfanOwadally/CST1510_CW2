"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it:  python load_data.py
"""
# Import the library path to locate the file on any computer
from pathlib import Path

# Import the function that has connection with database
from app_model.db import connect_database
# Import the function that counts the records and load CSV file into a table
from app_model.records import count_records, load_csv
# Import the function that creates a user table
from app_model.schema import create_user_table
# Import the function that moves a user text file to database file
from app_model.users import migrate_users_file

# Create a constant so that it redirects the path to DATA Folder
DATA_FOLDER = Path(__file__).parent / "DATA"


# Check the condition if __name__ is corresponding __main__
if __name__ == "__main__":
    # Create a variable to open the connection to the database 
    conn = connect_database()
    # Generate a user table
    create_user_table(conn)

    # Create a variable so that it locates the DATA_FOLDER of raw.csv
    csv_file = DATA_FOLDER / "raw.csv"
    # Check the condition if the csv_file exists
    if csv_file.exists():
        # Load the record of csv_file
        load_csv(conn, csv_file)
        # Display how many rows are loded into the records table
        print(f"Loaded {count_records(conn)} rows into the records table.")
    # Check the condition if the above criteria has not met
    else:
        # Display a message
        print("DATA/raw.csv not found - run fetch_data.py first.")

    # Create a variable to call the function so that it moves users from users.txt to users table
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    # Display how many users has been moved to users table
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    # Close the connection to database file
    conn.close()