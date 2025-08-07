import os
from dotenv import load_dotenv
from msal import PublicClientApplication

load_dotenv()

client_id = os.getenv("CLIENT_ID")
authority = f"https://login.microsoftonline.com/{os.getenv('TENANT_ID')}"
scopes = ["User.Read", "Mail.Read"]

app = PublicClientApplication(client_id, authority=authority)

accounts = app.get_accounts()
if accounts:
    result = app.acquire_token_silent(scopes, account=accounts[0])
else:
    result = app.acquire_token_interactive(scopes=scopes)

if "access_token" in result:
    print("Access token acquired!")
else:
    print(f"Failed to acquire token: {result.get('error')}")