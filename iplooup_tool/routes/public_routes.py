from flask import Blueprint, request, render_template, redirect, url_for
from utils.threat_score import calculate_threat_score
from utils.ip_lookup import get_ip_info, is_private_ip, get_public_ip

public_routes = Blueprint("public_routes", __name__)

# Store lookup history in memory
lookup_history = []

@public_routes.route("/", methods=["GET"])
def home():
    return render_template("index.html", result=None, history=lookup_history)

@public_routes.route("/lookup", methods=["POST"])
def lookup():
    ip = request.form.get("ip") or request.remote_addr
    user_ip = ip.strip()

    note = None
    if is_private_ip(user_ip):
        public_ip = get_public_ip()
        note = f"Private IP ({user_ip}) detected. Showing results for public IP: {public_ip}."
        user_ip = public_ip

    data = get_ip_info(user_ip)

    if data.get("status") != "success":
        result = {
            "ip": user_ip,
            "error": data.get("message", "Unknown error"),
            "note": note
        }
        return render_template("index.html", result={"ip": user_ip, "error": result["error"], "note": note}, history=lookup_history)

    # Add threat score
    data["note"] = note
    data["threat_score"], data["threat_reason"] = calculate_threat_score(data)

    # Add result to history (first successful provider only)
    lookup_history.insert(0, {
        "ip": data.get("ip", user_ip),
        "provider": data.get("provider", "Unknown"),
        "country": data.get("country", "N/A"),
        "region": data.get("region", "N/A"),
        "city": data.get("city", "N/A")
    })

    # Limit history size (optional)
    if len(lookup_history) > 10:
        lookup_history.pop()

    return render_template("index.html", result={"default": data}, history=lookup_history)
