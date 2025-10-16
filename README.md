import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

What It Does: Imports libraries for file handling (os.path), Google API authentication, and API communication.
Key Learning:

Modules: Python uses import to bring in external code. Each library (e.g., google.oauth2.credentials) provides specific tools.
External Libraries: These Google libraries aren’t built into Python; you install them with pip.

Activity:

Look up one library (e.g., googleapiclient.discovery) in the Google API Python Client documentation.
Try printing the version of a library: import googleapiclient; print(googleapiclient.__version__).

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
SPREADSHEET_ID = "1VXo8ULAqizoddQz54t8md2eWsbqHixKJz1JEsbK5w_4"
RANGE_NAME = "Sheet1!A1:E4"

What It Does: Defines constants for the API scope (read-only access), spreadsheet ID, and range (rows 1–4, columns A–E).
Key Learning:

Variables: SCOPES is a list, SPREADSHEET_ID and RANGE_NAME are strings.
Google Sheets Range: A1:E4 means “columns A to E, rows 1 to 4.” Learn A1 notation (e.g., A1:B2 is a 2x2 block).

Activity:

Change RANGE_NAME to Sheet1!A1:E10 and predict what will happen (it will read 10 rows).
Create a test Google Sheet, get its ID (from the URL), and replace SPREADSHEET_ID.


creds = None
if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
try:
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists("credentials.json"):
                raise FileNotFoundError("Missing credentials.json...")
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
except Exception as e:
    print(f"Authentication failed: {e}")
    return

What It Does: Checks for saved credentials (token.json). If none exist or they’re invalid, it authenticates via OAuth, opens a browser for login, and saves credentials.
Key Learning:

File Handling: os.path.exists() checks if a file exists.
Conditional Logic: if statements control the flow (e.g., refresh credentials or start a new login).
Error Handling: try/except catches errors like missing files.
OAuth: This is how apps securely access user data (e.g., Google Sheets).


Activity:

Print os.path.exists("token.json") before and after running the script to see if the file is created.
Try deleting token.json and rerun to trigger the OAuth login process.
Research OAuth 2.0 briefly (e.g., watch a 5-minute YouTube video).

try:
    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets()
    result = sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=RANGE_NAME).execute()
    values = result.get("values", [])
    if not values:
        print(f"No data found in range {RANGE_NAME}...")
        return
    print("Name, Major:")
    for row in values:
        name = row[0] if len(row) > 0 else "N/A"
        major = row[1] if len(row) > 1 else "N/A"
        extra = row[2] if len(row) > 2 else "N/A"
        okay = row[3] if len(row) > 3 else "N/A"
        print(f"{name}, {major}, {extra}, {okay}")
except HttpError as err:
    print(f"Google Sheets API error: {err}")
except Exception as e:
    print(f"An error occurred: {e}")

What It Does: Connects to the Google Sheets API, fetches data from the specified range, and prints four columns per row, handling missing data with “N/A.”
Key Learning:

API Calls: build("sheets", "v4", credentials=creds) creates an API client.
Data Structure: values is a list of lists (each inner list is a row, e.g., ["Alice", "Math", "2023"]).
Loops: The for row in values loop processes each row.
Conditional Expressions: row[0] if len(row) > 0 else "N/A" prevents errors if a row is empty.
String Formatting: f"{name}, {major}, {extra}, {okay}" formats output cleanly.


Activity:

Add a print(values) before the loop to see the raw data structure.
Modify the loop to print only two columns (e.g., remove extra and okay).
Try changing the output format, e.g., print(f"Student: {name}, Major: {major}").

if __name__ == "__main__":
    main()

What It Does: Runs the main() function only if the script is executed directly (not imported as a module).
Key Learning:

This is a common Python idiom to organize code.


Activity:

Try importing the script into another Python file and verify that main() doesn’t run automatically.



3. Run and Experiment

Set Up:

Install Python (if not already installed).
Install libraries: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client.
Get credentials.json from the Google Cloud Console by enabling the Sheets API and creating OAuth credentials.
Create a Google Sheet, note its ID (from the URL), and ensure it has data in Sheet1!A1:E4.


Run the Script:

Save the code as sheets.py and run: python sheets.py.
Authenticate via the browser when prompted.


Experiments:

Change RANGE_NAME to Sheet1!A1:B2 and observe the output.
Add a new column to print (e.g., row[4] if len(row) > 4 else "N/A").
Try breaking the script (e.g., use an invalid SPREADSHEET_ID) and read the error message.



4. Practice with Mini-Projects
To solidify your learning, modify the script for small tasks:

Print Row Numbers: Add a counter in the loop, e.g., for i, row in enumerate(values, 1): print(f"Row {i}: {row[0]}").
Filter Data: Print only rows where major != "N/A".
Save to File: Instead of printing, write the output to a text file using with open("output.txt", "w") as f: f.write(...).
Dynamic Columns: Print all columns in each row, regardless of how many there are, using print(", ".join(row)).

5. Learn Key Python Concepts
This script uses several beginner-friendly Python concepts:

Variables and Data Types: Lists (SCOPES), strings (SPREADSHEET_ID), and None (creds = None).
Conditionals: if/else for authentication and data checks.
Loops: for loop to process rows.
Functions: main() organizes the code.
Error Handling: try/except prevents crashes.
File I/O: Reading/writing token.json.

Study these by reading tutorials or watching videos on:

Python basics (e.g., Codecademy, freeCodeCamp).
Lists and loops (e.g., “Python for loops” on YouTube).
Error handling (search “Python try except”).

6. Use Resources

Documentation:

Google Sheets API Python Quickstart.
Python Official Tutorial.


Interactive Tools:

Try the script in an online Python editor like Replit (upload credentials.json).
Use Jupyter Notebook to run the code cell by cell for better understanding.


Community:

Search for “Google Sheets API Python” on X to find tips or common issues.
Ask questions on forums like Stack Overflow.








