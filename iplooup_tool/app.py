import ipaddress
import requests
from flask import Flask, render_template, request, session
from utils.threat_score import calculate_threat_score
from utils.ip_lookup import get_ip_info
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "your_secret_key_here"
app.permanent_session_lifetime = timedelta(days=7)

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

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    ip_note = None
    history = session.get("history", [])

    if request.method == "POST":
        ip = request.form.get("ip") or request.remote_addr
        user_ip = ip.strip()

        if is_private_ip(user_ip):
            public_ip = get_public_ip()
            ip_note = f"Private IP ({user_ip}) detected. Showing info for public IP: {public_ip}."
            user_ip = public_ip or user_ip

        data = get_ip_info(user_ip)

        if data.get("status") != "success":
            result = {
                "ip": user_ip,
                "error": data.get("message", "Unable to get IP info."),
                "note": ip_note
            }
        else:
            result = {
                "ip": data.get("query"),
                "country": data.get("country"),
                "region": data.get("regionName"),
                "city": data.get("city"),
                "zip": data.get("zip"),
                "latitude": data.get("lat"),
                "longitude": data.get("lon"),
                "timezone": data.get("timezone"),
                "isp": data.get("isp"),
                "organization": data.get("org"),
                "as": data.get("as"),
                "note": ip_note
            }

            result["threat_score"], result["threat_reason"] = calculate_threat_score(result)

            entry = {
                "ip": result["ip"],
                "country": result["country"],
                "region": result["region"],
                "city": result["city"],
                "provider": result["isp"]
            }

            if entry not in history:
                history.insert(0, entry)
                history = history[:10]

            session["history"] = history

    return render_template("index.html", result=result, history=history)

if __name__ == "__main__":
    app.run(debug=True)
