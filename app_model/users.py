"""
users.py - Week 10: everything about users, now stored in the database.

generate_hash and is_valid_hash are the Week 9 functions, unchanged.
register_user and login_user keep the same shape: they return (True or False, message).
"""

# Import the library sqlite3 to access database
import sqlite3

# Import the library bcrpyt to encrypt the password
import bcrypt


# ---- passwords (Week 9) -----------------------------------------------------

# Define a function which is called generate_hash(password)
def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    # Create a variable so that the string converts to bytes
    byte_password = password.encode("utf-8")
    # Create a variable so that indentical password gets different hashes
    salt = bcrypt.gensalt()
    # Create a variable so that it assigns the byte_password and the salt
    hashed = bcrypt.hashpw(byte_password, salt)
    # Return the hash back to text
    return hashed.decode("utf-8")

# Define a function which is called is_valid_hash(password, hashed)
def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    # Return true or false if the password is corresponding or not to hash password
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


# ---- SQL: create, read, update, delete -------------------------------------

# Define a function which is called add_user(conn, username, password_hash, role="user")
def add_user(conn, username, password_hash, role="user"):
    """INSERT one user. Raises sqlite3.IntegrityError if the username is taken."""
    # Create a variable so that it executes the SQL command
    cur = conn.cursor()
    # Run the SQL command
    cur.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
    # Save the database file
    conn.commit()

# Define a function which is called get_user(conn, username)
def get_user(conn, username):
    """SELECT one user: (id, username, password_hash, role), or None."""
    # Create a variable so that it executes the SQL command
    cur = conn.cursor()
    # Run the SQL command
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    # Return the first matching row
    return cur.fetchone()

# Define a function which is called get_all_users(conn)
def get_all_users(conn):
    """SELECT every user."""
    # Create a variable so that it executes the SQL command
    cur = conn.cursor()
    # Run the SQL command
    cur.execute("SELECT * FROM users")
    # Return all users as a list
    return cur.fetchall()

# Define a function which is called update_role(conn, username, new_role)
def update_role(conn, username, new_role):
    """UPDATE one user's role."""
    # Create a variable so that it executes the SQL command
    cur = conn.cursor()
    # Run the SQL command
    cur.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    # Save the database file
    conn.commit()

# Define a function which is called delete_user(conn, username)
def delete_user(conn, username):
    """DELETE one user. (Without the WHERE it would delete everybody!)"""
    # Create a variable so that it executes the SQL command
    cur = conn.cursor()
    # Run the SQL command
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    # Save the database file
    conn.commit()


# ---- register and log in (Week 9, now using the database) --------------------

# Define a function which is called register_user(conn, username, password)
def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""
    # Create a variable to remove the space from both end of the username
    username = username.strip()
    # Check the condition if username has blank space
    if username == "":
        # Return to False and it prompts a message to the user
        return False, "Username cannot be empty."
    # Check the condition if password length is less than 8
    if len(password) < 8:
        # Return to False and it prompts a message to the user
        return False, "Password must be at least 8 characters."
    # Check the condition if it has met the criteria
    try:
        # Save the new user
        add_user(conn, username, generate_hash(password))
    except sqlite3.IntegrityError:          # the UNIQUE rule on username
        # Return to False and it prompts a message to the user
        return False, "That username is already taken."
    # Return to True and it prompts a successful message to the user
    return True, "Registered. You can log in now."

# Define a function which is called login_user(conn, username, password)
def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""
    # Create a variable so that it gets the user
    user = get_user(conn, username.strip())
    # Check the condition if the user exist and the password matches the hash
    if user is not None and is_valid_hash(password, user[2]):
        # Return to True and it prompts a successful message to the user
        return True, "Welcome back!"
    # Return to False and it prompts a message to the user
    return False, "Wrong username or password."      # same message for both problems

# Define a function which is called migrate_users_file(conn, path)
def migrate_users_file(conn, path):
    """Copy the users from the Week 9 users.txt into the database. Returns how many were added."""
    # Check the condition if the path does not exist
    if not path.exists():
        # Return to 0
        return 0
    # Create a variable and initialise it
    added = 0
    # Open the file as read mode
    with open(path, "r") as file:
        # Loop to seperate line from file
        for line in file:
            # Remove the spaces and tabs from both ends of the line into name and password_hash
            name, password_hash = line.strip().split(",", 1)
            # Check the condition if user is already existed in the database
            if get_user(conn, name) is None:
                # Add the user and hash
                add_user(conn, name, password_hash)
                # adder is incremented by 1
                added += 1
    # Return the number of users that were added
    return added