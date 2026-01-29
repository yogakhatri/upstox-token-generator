"""
Upstox Security Key Generator
Automated OAuth 2.0 authentication for Upstox trading API using Selenium WebDriver.
This script handles login, TOTP verification, and token exchange.
"""

import json
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

AUTH_URL = "https://api.upstox.com/v2/login/authorization/dialog"
TOKEN_URL = "https://api.upstox.com/v2/login/authorization/token"

# Load credentials from configuration file
try:
    with open("credentials.json") as f:
        creds = json.load(f)
except FileNotFoundError:
    print("❌ Error: credentials.json not found!")
    print("📝 Please create credentials.json from the template:")
    print("   cp credentials.json.template credentials.json")
    exit(1)

CLIENT_ID = creds.get("client_id")
CLIENT_SECRET = creds.get("client_secret")
REDIRECT_URI = creds.get("redirect_uri")

# Validate credentials
if not all([CLIENT_ID, CLIENT_SECRET, REDIRECT_URI]):
    print("❌ Error: Missing required credentials in credentials.json")
    print("Required fields: client_id, client_secret, redirect_uri")
    exit(1)

# Check if credentials are still template values
if CLIENT_ID == "YOUR_UPSTOX_API_KEY":
    print("❌ Error: Please update credentials.json with your actual API credentials")
    exit(1)

# ---------- Selenium Setup ----------
print("🚀 Initializing Chrome WebDriver...")
options = Options()
options.add_argument("--start-maximized")

try:
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
except Exception as e:
    print(f"❌ Error: Failed to initialize Chrome WebDriver: {e}")
    print("📝 Please ensure Google Chrome is installed")
    exit(1)

auth_url = (
    f"{AUTH_URL}?response_type=code"
    f"&client_id={CLIENT_ID}"
    f"&redirect_uri={REDIRECT_URI}"
)

print("🌐 Opening Upstox login page...")
driver.get(auth_url)

print("🔐 Please login manually using TOTP...")
print("⏳ Waiting for redirect...")

auth_code = None
timeout = 300  # 5 minutes timeout
start_time = time.time()

while True:
    if time.time() - start_time > timeout:
        driver.quit()
        print("❌ Error: Timeout waiting for authorization code")
        print("⏳ Please try again and ensure you complete the login process quickly")
        exit(1)
    
    try:
        current_url = driver.current_url
        if "code=" in current_url:
            auth_code = current_url.split("code=")[1].split("&")[0]
            break
    except Exception as e:
        print(f"⚠️  Warning: {e}")
    
    time.sleep(1)

driver.quit()
print("✅ Authorization code captured")

# ---------- Exchange code for token ----------
payload = {
    "code": auth_code,
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET,
    "redirect_uri": REDIRECT_URI,
    "grant_type": "authorization_code"
}

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
    "Accept": "application/json"
}

response = requests.post(TOKEN_URL, data=payload, headers=headers)

try:
    token_data = response.json()
except json.JSONDecodeError:
    print(f"❌ Error: Invalid response from token endpoint: {response.text}")
    exit(1)

if "access_token" not in token_data:
    print(f"❌ Error: Failed to obtain access token")
    print(f"Response: {json.dumps(token_data, indent=2)}")
    exit(1)

with open("token.json", "w") as f:
    json.dump(token_data, f, indent=4)

print("✅ Success! Authorization code exchanged for access token")
print("💾 Access token saved to token.json")
print(f"⏰ Token expires in {token_data.get('expires_in', 'unknown')} seconds")
