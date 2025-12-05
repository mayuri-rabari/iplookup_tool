# utils/threat_score.py

def calculate_threat_score(ip_info):
    score = 0
    reason = []

    risky_countries = ['Russia', 'North Korea', 'Iran', 'China']
    risky_asns = ['AS14061', 'AS202425', 'AS13335']  # Add more if needed
    risky_isps = ['DigitalOcean', 'OVH SAS', 'Contabo', 'M247', 'Hetzner']

    # Safely get values from the IP info dictionary
    country = ip_info.get("country", "")
    asn = str(ip_info.get("as", ""))  # Convert ASN to string in case it's an int
    isp = ip_info.get("isp", "")

    # Threat scoring logic
    if country in risky_countries:
        score += 3
        reason.append(f"Risky country: {country}")

    if any(r_asn in asn for r_asn in risky_asns):
        score += 3
        reason.append(f"Suspicious ASN: {asn}")

    if any(r_isp.lower() in isp.lower() for r_isp in risky_isps):
        score += 2
        reason.append(f"Known risky ISP: {isp}")

    if "data center" in isp.lower() or "hosting" in isp.lower():
        score += 1
        reason.append("Data center or hosting provider")

    if score == 0:
        reason.append("No major threats detected")

    return score, "; ".join(reason)
