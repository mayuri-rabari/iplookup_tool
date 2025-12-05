import requests
import ipaddress

IPINFO_TOKEN = "9124495fba60ea"
IPGEOLOCATION_API_KEY = "23d4318e795c4ab986e37412831fd532"

def is_private_ip(ip):
    try:
        return ipaddress.ip_address(ip).is_private
    except ValueError:
        return False

def get_public_ip():
    try:
        return requests.get("https://api.ipify.org").text.strip()
    except:
        return None

def get_ip_info(ip):
    # Handle private IP automatically
    if is_private_ip(ip):
        ip = get_public_ip()

    # 1️⃣ Try ipwho.is
    try:
        res = requests.get(f"https://ipwho.is/{ip}").json()
        if res.get("success", False):
            return {
                "status": "success",
                "query": res.get("ip"),
                "city": res.get("city"),
                "regionName": res.get("region"),
                "country": res.get("country"),
                "zip": res.get("postal"),
                "timezone": res.get("timezone", {}).get("id", ""),
                "isp": res.get("connection", {}).get("isp", ""),
                "org": res.get("connection", {}).get("org", ""),
                "as": res.get("connection", {}).get("asn", ""),
                "lat": res.get("latitude"),
                "lon": res.get("longitude")
            }
    except:
        pass

    # 2️⃣ Try ipinfo.io
    try:
        res = requests.get(f"https://ipinfo.io/{ip}?token={IPINFO_TOKEN}").json()
        loc = res.get("loc", "").split(",")
        return {
            "status": "success",
            "query": res.get("ip"),
            "city": res.get("city"),
            "regionName": res.get("region"),
            "country": res.get("country"),
            "zip": res.get("postal", ""),
            "timezone": res.get("timezone", ""),
            "isp": res.get("org", ""),
            "org": res.get("org", ""),
            "as": res.get("asn", {}).get("asn", ""),
            "lat": float(loc[0]) if len(loc) == 2 else None,
            "lon": float(loc[1]) if len(loc) == 2 else None
        }
    except:
        pass

    # 3️⃣ Try ipgeolocation.io
    try:
        res = requests.get(f"https://api.ipgeolocation.io/ipgeo?apiKey={IPGEOLOCATION_API_KEY}&ip={ip}").json()
        return {
            "status": "success",
            "query": res.get("ip"),
            "city": res.get("city"),
            "regionName": res.get("state_prov"),
            "country": res.get("country_name"),
            "zip": res.get("zipcode"),
            "timezone": res.get("time_zone", {}).get("name", ""),
            "isp": res.get("isp"),
            "org": res.get("organization"),
            "as": res.get("asn"),
            "lat": float(res.get("latitude")),
            "lon": float(res.get("longitude"))
        }
    except:
        pass

    # ❌ All failed
    return {
        "status": "fail",
        "message": "Unable to retrieve IP information from all sources."
    }
