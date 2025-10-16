import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Configurable variables
SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
SPREADSHEET_ID = "1VXo8ULAqizoddQz54t8md2eWsbqHixKJz1JEsbK5w_4"
RANGE_NAME = "Sheet1!A1:E4"             # Updated to include rows 1 and 2

def main():
    """Reads and prints values from a Google Spreadsheet."""
    creds = None
    # Load credentials from token.json if it exists
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    
    # Authenticate if no valid credentials
    try:
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists("credentials.json"):
                    raise FileNotFoundError("Missing credentials.json. Please download it from Google Cloud Console.")
                flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
                creds = flow.run_local_server(port=0)
            # Save credentials for future use
            with open("token.json", "w") as token:
                token.write(creds.to_json())
    except Exception as e:
        print(f"Authentication failed: {e}")
        return

    try:
        # Build the Sheets API client
        service = build("sheets", "v4", credentials=creds)
        sheet = service.spreadsheets()
        result = sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=RANGE_NAME).execute()
        values = result.get("values", [])

        if not values:
            print(f"No data found in range {RANGE_NAME}. Check the spreadsheet ID, sheet name, or range.")
            return

        print("Name, Major:")
        for row in values:
            # Safely access columns with default values if indices are missing
            name = row[0] if len(row) > 0 else "N/A"
            major = row[1] if len(row) > 1 else "N/A"
            extra = row[2] if len(row) > 2 else "N/A"
            okay = row[3] if len(row) > 3 else "N/A"
            print(f"{name}, {major}, {extra}, {okay}")

    except HttpError as err:
        print(f"Google Sheets API error: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()