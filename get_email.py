import os
from dotenv import load_dotenv
import msal
import requests
from datetime import datetime, timedelta


from analyze_email import analyze_email_content

# Load env vars
load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
TENANT_ID = os.getenv("TENANT_ID", "common")
AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPES = os.getenv("SCOPES", "Mail.Read").split(",")
TOKEN_CACHE_FILE = "token_cache.json"

def acquire_token():
    cache = msal.SerializableTokenCache()

    if os.path.exists(TOKEN_CACHE_FILE):
        with open(TOKEN_CACHE_FILE, "r") as f:
            cache.deserialize(f.read())

    app = msal.PublicClientApplication(
        client_id=CLIENT_ID,
        authority=AUTHORITY,
        token_cache=cache
    )

    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
    else:
        flow = app.initiate_device_flow(scopes=SCOPES)
        if "user_code" not in flow:
            raise Exception("Failed to create device flow")
        print(f"Visit {flow['verification_uri']} and enter code: {flow['user_code']}")
        result = app.acquire_token_by_device_flow(flow)

    if "access_token" in result:
        with open(TOKEN_CACHE_FILE, "w") as f:
            f.write(cache.serialize())
        return result["access_token"]
    else:
        raise Exception(f"Failed to acquire token: {result.get('error_description')}")

def fetch_latest_emails(n=5):
    token = acquire_token()
    if not token:
        print("Could not acquire token")
        return

    headers = {
        'Authorization': f'Bearer {token}',
        'Accept': 'application/json'
    }

    cutoff = (datetime.utcnow() - timedelta(hours=72)).isoformat() + "Z"
    endpoint = (
        f"https://graph.microsoft.com/v1.0/me/messages"
        f"?$filter=receivedDateTime ge {cutoff}"
        f"&$orderby=receivedDateTime desc"
        f"&$top=50"
    )

    response = requests.get(endpoint, headers=headers)
    if response.status_code != 200:
        print(f"Graph API error: {response.status_code} - {response.text}")
        return


    emails = response.json().get("value", [])
    print(f"Received {len(emails)} emails in the past 72 hours.")

    combined_content = "\n\n---\n\n".join(
        f"Subject: {e.get('subject')}\n\n{e.get('body',{}).get('content','')}"
        for e in emails
    )

    summary = analyze_email_content("Multiple emails", combined_content)

    print("\n=== CUMULATIVE SUMMARY ===\n")
    print(summary)

if __name__ == "__main__":
    fetch_latest_emails(n=5)
