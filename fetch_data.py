"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""
# Call the library path to locate the file or folder on any computer
from pathlib import Path
# Call the library pandas to design any kind of table form and pd is the short name of pandas
import pandas as pd
# Call the library requests to let python access the website and APIs
import requests

# ---- Settings: the only part you change for your own data ----------------
# The link of API address where we can get data
URL = "https://api.github.com/orgs/python/repos"
# Limit the page to 100 at a time
PARAMS = {"per_page": 100}

RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)

RENAME = {}                       # ugly column name -> short column name
# The data that needs to be kept in the table
KEEP = ["id", "name", "full_name", "description", "html_url", "url"]                         
MUST_HAVE = ["id", "name"]                    # drop any row that is empty in these columns
# Note the path to save data
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

# ---- The functions ----------------------------------------------------------

# Define a function which is called get_data(url, params)
def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    # Check the condition if the internet goes down
    try:
        # Send the requests and give up after 15 seconds
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        # Return json text into a dictionary of python
        return response.json()
    # Handling exception
    except requests.RequestException as error:
        # Display a clear message
        print("Could not get the data:", error)
        # Return no data
        return None

# Define a function which is called make_table(data, records_key)
def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    # Create a variable that stores the data if the condition has been met
    records = data[records_key] if records_key else data
    # Return to create a table by using pd
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b

# Define a function which is called tidy_data(df)
def tidy_data(df):
    """Rename, keep and clean the columns."""
    # Rename the column using the RENAME Dictionary
    df = df.rename(columns=RENAME)
    # Extra cleaning for your own data can go here 
    df = df[KEEP]
    # Remove rows that has a missing value in any MUST_HAVE column
    df = df.dropna(subset=MUST_HAVE)
    # Return the clean table
    return df

# Define a function which is called save_data(df, path)
def save_data(df, path):
    """Save the table as a CSV file."""
    # Create a DATA folder if it does not exist 
    path.parent.mkdir(exist_ok=True)
    # Write a DataFrame table to the csv file
    df.to_csv(path, index=False)
    # Display how many rows have been saved and where
    print(f"Saved {len(df)} rows to {path}")

# Check if __name__ is corresponding to __main__
if __name__ == "__main__":
    # Ask APIs for data
    data = get_data(URL, PARAMS)
    # Check if a request works successfully
    if data is not None:
        # Convert json reply into a table
        table = make_table(data, RECORDS_KEY)
        # Rename, keep and clean the columns
        table = tidy_data(table)
        # Display the first rows of the table
        print(table.head())
        # Save the table as DATA/raw.csv
        save_data(table, RAW_FILE)