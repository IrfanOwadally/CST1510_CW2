"""
schema.py - Week 10: create the tables.
"""

# Define a function which is called create_user_table(conn)
def create_user_table(conn):
    """Create the users table if it is not there yet."""
    # Create a variable to run SQL commands
    cur = conn.cursor()
    # End the SQL stream and execute call
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role          TEXT DEFAULT 'user'
        )
    """)
    # Save the changes of database file
    conn.commit()