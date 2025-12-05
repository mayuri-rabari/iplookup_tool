import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from utils.ip_lookup import get_ip_info

def process_bulk_ips(ip_list):
    results = []
    for ip in ip_list:
        ip = ip.strip()
        if ip:
            data = get_ip_info(ip)
            results.append({"ip": ip, "data": data})
    return results