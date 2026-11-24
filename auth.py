"""
auth.py - Week 9: register and log in from the terminal.

Passwords are hashed with bcrypt. Users are kept in DATA/users.txt, one per line: username,hash

Run it:  python auth.py
"""

# Call the library path to locate the file or folder on any computer
from pathlib import Path

# Call the library bcrypt to encrypt the password
import bcrypt

#Redirects the path to store users.txt in DATA Folder
USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"

# Define a function which is called generate_hash(password)
def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    # Convert the text password into bytes
    byte_password = password.encode("utf-8")
    # Generate a password with a given salt
    salt = bcrypt.gensalt()
    # hash the password together with the salt
    hashed = bcrypt.hashpw(byte_password, salt)
    # Return the password from bytes to text such as it can be written to the file
    return hashed.decode("utf-8")

# Define a function which is called is_valid_hash(password, hashed)
def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    # Return both to bytes; bcrypt re-hashes the password with the stored salt 
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))

# Define a function which is called user_exists(username, path=USERS_FILE)
def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""
    # Check if the condition has met the criteria
    if not path.exists():
        # Return to False
        return False
    # Open the file as read mode
    with open(path, "r") as file:
        # Loop to seperate line from file
        for line in file:
            # Read the username from the line
            stored_name, _ = line.strip().split(",", 1)
            # Check if the condition has met the criteria
            if stored_name.lower() == username.lower():
                # Return to True
                return True
    # Return False that the username was not found in the file
    return False

# Define a function which is called register_user(username, password, path=USERS_FILE)
def register_user(username, password, path=USERS_FILE):
    """Add a new user. Returns (True or False, a message)."""
    # Get the username with no space for both ends
    username = username.strip()
    # Check if the condition has met the criteria with no blank name and comma
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    # Check if the password length is less than 8 characters
    if len(password) < 8:
        #  Return to False if password is less than 8 characters
        return False, "Password must be at least 8 characters."
    # Check if the username already exists
    if user_exists(username, path):
        # Return to False if username is already existed
        return False, "That username is already taken."
    # Create a folder if the latter does not exist
    path.parent.mkdir(exist_ok=True)
    # Open the file as append mode 
    with open(path, "a") as file:
        # Write the file including the username and the hashed password on a new line
        file.write(f"{username},{generate_hash(password)}\n")
    # Return to True if the user has registered successfully 
    return True, "Registered. You can log in now."

# Define a function which is called login_user(username, password, path=USERS_FILE)
def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Returns (True or False, a message)."""
    # Check if the path is existed
    if path.exists():
        # Open the file as read mode
        with open(path, "r") as file:
            # Loop to seperate line from file
            for line in file:
                # Seperate the line from stored_name and stored_hash
                stored_name, stored_hash = line.strip().split(",", 1)
                # Check if the condition has met the criteria
                if stored_name.lower() == username.strip().lower():
                    # Check if the password has matched the stored hash 
                    if is_valid_hash(password, stored_hash):
                        # Return to True if the username and password is successful
                        return True, "Welcome back!"
                    # Break the loop
                    break
    # Return to False if username or password is wrong
    return False, "Wrong username or password."      # the same message for both problems, on purpose

# Define a function which is called main()
def main():
    """A small menu to try it out."""
    # Loop while the condition is true
    while True:
        # Display a message to inform a user to enter the input corresponding to the number including 1 or 2 or 3
        print("\n1. Register\n2. Log in\n3. Exit")
        # Prompt a user to enter the choice either 1 or 2 or 3
        choice = input("> ")
        # Check if the choice is corresponding to 3
        if choice == "3":
            # Display Goodbye to inform the user that the program has ended
            print("Goodbye!")
            # Break the loop
            break
        # Check if choice is in 1 and/or 2
        if choice in ("1", "2"):
            # Prompt a user to enter the username
            name = input("Username: ")
            # Prompt a user to enter the password
            password = input("Password: ")
            # Check if the choice is corresponding to 1
            if choice == "1":
                # Try to register and get successful message
                ok, message = register_user(name, password)
            else:
                # Try to login and get successful message
                ok, message = login_user(name, password)
            # Display a message depending if the condition has met the criteria
            print(("OK: " if ok else "NO: ") + message)

# Check if __name__ is corresponding to __main__
if __name__ == "__main__":
    # Starts the menu
    main()