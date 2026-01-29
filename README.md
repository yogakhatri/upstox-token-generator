# Upstox Security Key Generator

Automated OAuth 2.0 authentication for Upstox trading API using Selenium WebDriver. This tool simplifies the process of obtaining access tokens for programmatic trading with the Upstox platform.

## 🎯 Features

- **Automated Login**: Uses Selenium WebDriver to automate the Upstox login process
- **TOTP Support**: Handles Two-Factor Authentication (TOTP) with manual entry
- **Token Management**: Automatically exchanges authorization code for access token
- **Secure Token Storage**: Saves access token locally for future API calls
- **Error Handling**: Catches and displays meaningful error messages

## 📋 Requirements

- **Python 3.7+**
- **Google Chrome** browser (required for Selenium WebDriver)
- **Upstox API Credentials** (API Key & Secret from your Upstox developer account)

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/upstox-sec-key-gen.git
cd upstox-sec-key-gen
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
**if above does not work try below
```bash
pip3 install -r requirements.txt
```

### 3. Set Up Credentials
Copy the template and add your Upstox API credentials:
```bash
cp credentials.json.template credentials.json
```

Edit `credentials.json` and add your credentials:
```json
{
  "client_id": "YOUR_UPSTOX_API_KEY",
  "client_secret": "YOUR_UPSTOX_API_SECRET",
  "redirect_uri": "http://localhost"
}
```

> ⚠️ **Never commit `credentials.json` to version control!** It's in `.gitignore` by default.

## 🚀 Usage

Run the script from the command line:

```bash
python selenium_upstox_auth.py
```
if above does not work try below-
```bash
python3 selenium_upstox_auth.py
```

### What Happens Next:

1. **Chrome Browser Opens**: A Chrome window opens with the Upstox login page
2. **Manual Login**: You'll need to:
   - Enter your Upstox username/email
   - Enter your password
   - Enter your TOTP (Two-Factor Authentication) code from your authenticator app
3. **Auto Token Exchange**: After successful login, the script:
   - Captures the authorization code
   - Exchanges it for an access token
   - Saves the token to `token.json`

## 📁 File Structure

```
upstox-sec-key-gen/
├── README.md                      # This file
├── selenium_upstox_auth.py        # Main authentication script
├── credentials.json.template      # Template for API credentials
├── token.json                     # Generated access token (auto-created)
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── LICENSE                        # License information
```

## 📦 Generated Files

- **`token.json`**: Contains the access token response from Upstox. This file is generated automatically on first run and contains sensitive information.
  - Example structure:
    ```json
    {
      "access_token": "your_access_token_here",
      "token_type": "Bearer",
      "expires_in": 86400,
      "refresh_token": "your_refresh_token_here"
    }
    ```

## ⚙️ Configuration

### Changing Redirect URI
If you need to use a different redirect URI, update it in `credentials.json`:
```json
{
  "client_id": "YOUR_API_KEY",
  "client_secret": "YOUR_API_SECRET",
  "redirect_uri": "http://localhost:8000"
}
```

### ChromeDriver
The script uses Selenium's built-in Chrome WebDriver. Ensure you have:
- Google Chrome installed
- WebDriver Manager will handle the driver automatically

## 🔐 Security Best Practices

1. **Never commit credentials**: Always use `.gitignore` to exclude sensitive files
2. **Use environment variables** (optional enhancement):
   ```python
   import os
   client_id = os.getenv("UPSTOX_CLIENT_ID")
   client_secret = os.getenv("UPSTOX_CLIENT_SECRET")
   ```
3. **Rotate tokens regularly**: Regenerate tokens periodically for security
4. **Protect token.json**: The access token grants API access to your account
5. **Use HTTPS**: Always transmit sensitive data over secure connections

## 📝 Troubleshooting

### Issue: "Chrome driver not found"
**Solution**: Install webdriver-manager package:
```bash
pip install webdriver-manager
```

### Issue: "Chrome browser not installed"
**Solution**: Download and install Google Chrome from https://www.google.com/chrome/

### Issue: TOTP timeout
**Solution**: The script waits for redirect after login. Ensure you enter TOTP within a reasonable time.

### Issue: "Invalid redirect_uri"
**Solution**: Verify the redirect_uri matches your Upstox app settings.

## 🔄 Workflow Integration

After obtaining the access token from `token.json`, you can use it with the Upstox API:

```python
import json

with open("token.json") as f:
    token_data = json.load(f)

access_token = token_data["access_token"]
headers = {"Authorization": f"Bearer {access_token}"}

# Use headers in your API requests
```

## 📚 Resources

- [Upstox API Documentation](https://upstox.com/developer/api)
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [OAuth 2.0 Authorization Code Flow](https://oauth.net/2/grant-types/authorization-code/)

## 📄 License

This project is open source and available under the MIT License. See LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## ⚠️ Disclaimer

This tool is for educational and personal use only. Ensure you comply with:
- Upstox API Terms of Service
- Your local laws and regulations regarding API usage
- Any trading platform's policies

## 📞 Support

For issues specific to:
- **Upstox API**: Contact [Upstox Support](https://support.upstox.com/)
- **This Tool**: Open an issue on GitHub

---

**Last Updated**: January 2026  
**Python Version**: 3.7+  
**Status**: Active
