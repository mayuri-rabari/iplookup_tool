import requests

API_KEY = "your_abuseipdb_api_key_here"

def check_threat(ip):
    try:
        url = "https://api.abuseipdb.com/api/v2/check"
        headers = {
            "Key": API_KEY,
            "Accept": "application/json"
        }
        params = {
            "ipAddress": ip,
            "maxAgeInDays": "90"
        }
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        return data["data"]
    except Exception as e:
        return {"error": str(e)}
