from flask import Blueprint, render_template, request, redirect, session, send_file, url_for
from utils.ip_lookup import get_ip_info
from utils.threat_score import calculate_threat_score  # ✅ Correct import
from utils.exporter import generate_pdf                # ✅ Make sure this file exists
from utils.bulk_lookup import process_bulk_ips         # ✅ Make sure this file exists
from utils.cache import cache_results                  # ✅ Optional cache functionality
from utils.whois_asn import get_asn_details            # ✅ ASN lookup
import os

routes = Blueprint('routes', __name__)

@routes.route('/')
def index():
    return render_template('index.html')

@routes.route('/lookup', methods=['POST'])
def lookup():
    ip = request.form['ip']
    ip_info = get_ip_info(ip)
    score = calculate_threat_score(ip_info)             # ✅ Fixed function usage
    ip_info['threat_score'] = score

    if 'username' in session:
        if 'history' not in session:
            session['history'] = []
        session['history'].append(ip_info)

    return render_template('result.html', ip_info=ip_info)

@routes.route('/bulk', methods=['POST'])
def bulk_lookup():
    ip_list = request.form['ips'].splitlines()
    results = process_bulk_ips(ip_list)

    if 'username' in session:
        if 'bulk_history' not in session:
            session['bulk_history'] = []
        session['bulk_history'].extend(results)

    return render_template('bulk_results.html', results=results)

@routes.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('auth.login'))

    ip_history = session.get('history', [])
    bulk_history = session.get('bulk_history', [])
    return render_template('dashboard.html', ip_history=ip_history, bulk_history=bulk_history, username=session['username'])

@routes.route('/export-pdf', methods=['POST'])
def export_pdf():
    if 'username' not in session:
        return redirect(url_for('auth.login'))

    ip_info = request.form.to_dict()
    pdf_path = generate_pdf(ip_info)
    return send_file(pdf_path, as_attachment=True)

@routes.route('/logout')
def logout():
    session.clear()
    return redirect('/')
