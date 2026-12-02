"""
db.py - Week 10: how the rest of the project connects to the database.
"""

# Import the library sqlite3 from databases
import sqlite3
# Import the path to build file path
from pathlib import Path

# Redirects the path into DATA Folder 
DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

# Define a function which is called connect_database(path=DB_PATH)
def connect_database(path=DB_PATH):
    """Open the database file (it is created if it does not exist) and return the connection."""
    # Create a DATA Folder if it is not found, no error if it is there
    path.parent.mkdir(exist_ok=True)
    # Return the connection of object after creating the database file
    return sqlite3.connect(path)