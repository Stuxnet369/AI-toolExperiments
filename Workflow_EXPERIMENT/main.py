import os
import webbrowser
import requests
from simple_salesforce import Salesforce, SalesforceOAuth2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Salesforce OAuth setup
CLIENT_ID = os.getenv('SF_CLIENT_ID')
CLIENT_SECRET = os.getenv('SF_CLIENT_SECRET')
REDIRECT_URI = 'http://localhost:8080/callback'  # Placeholder, need a local server to handle

def authenticate_salesforce():
    oauth = SalesforceOAuth2(CLIENT_ID, CLIENT_SECRET, REDIRECT_URI)
    authorize_url = oauth.get_authorize_url()
    print(f"Open this URL in your browser to authenticate: {authorize_url}")
    webbrowser.open(authorize_url)
    # In a real implementation, you'd need to capture the authorization code from the redirect
    # For now, placeholder: assume code is entered manually
    code = input("Enter the authorization code from the redirect URL: ")
    oauth.get_token(code)
    return Salesforce(instance_url=oauth.instance_url, session_id=oauth.access_token)

def pull_salesforce_data(sf):
    # Query leads for Name
    leads_query = sf.query("SELECT Name FROM Lead LIMIT 10")  # Limit for testing
    lead_names = [record['Name'] for record in leads_query['records']]

    # Query accounts for Name
    accounts_query = sf.query("SELECT Name FROM Account LIMIT 10")
    account_names = [record['Name'] for record in accounts_query['records']]

    return lead_names + account_names

def call_lovable_api(data):
    # Placeholder for Lovable.dev API
    # Replace with actual endpoint and payload
    url = 'https://api.lovable.dev/placeholder'  # Temporary
    payload = {'names': data}
    headers = {'Authorization': f'Bearer {os.getenv("LOVABLE_API_KEY")}'}
    response = requests.post(url, json=payload, headers=headers)
    return response

def main():
    try:
        # Authenticate with Salesforce
        sf = authenticate_salesforce()

        # Pull data
        data = pull_salesforce_data(sf)
        print(f"Pulled data: {data}")

        # Call Lovable API
        response = call_lovable_api(data)
        print(f"Lovable API response: {response.status_code}, {response.text}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

