# utils/exporter.py

import csv
import pdfkit
from jinja2 import Template

def export_csv(ip_data_list, output_path="bulk_results.csv"):
    """
    Export a list of IP data dictionaries to a CSV file.
    """
    with open(output_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["IP", "Country", "City", "ISP", "Threat Score"])
        for ip in ip_data_list:
            writer.writerow([
                ip.get("query", ""),
                ip.get("country", ""),
                ip.get("city", ""),
                ip.get("isp", ""),
                ip.get("threat_score", "")
            ])
    return output_path


def generate_pdf(ip_data_list, output_path="bulk_results.pdf"):
    """
    Export a list of IP data dictionaries to a styled PDF file using HTML templates.
    """
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Bulk IP Lookup Results</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                padding: 20px;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }
            th, td {
                border: 1px solid #999;
                padding: 8px;
                text-align: left;
                font-size: 12px;
            }
            th {
                background-color: #f2f2f2;
            }
            h2 {
                color: #333;
            }
        </style>
    </head>
    <body>
        <h2>Bulk IP Lookup Results</h2>
        <table>
            <thead>
                <tr>
                    <th>IP</th>
                    <th>Country</th>
                    <th>City</th>
                    <th>ISP</th>
                    <th>Threat Score</th>
                </tr>
            </thead>
            <tbody>
                {% for ip in ip_data %}
                <tr>
                    <td>{{ ip.query }}</td>
                    <td>{{ ip.country }}</td>
                    <td>{{ ip.city }}</td>
                    <td>{{ ip.isp }}</td>
                    <td>{{ ip.threat_score }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </body>
    </html>
    """

    # Render HTML with Jinja2
    template = Template(html_template)
    rendered_html = template.render(ip_data=ip_data_list)

    # Generate PDF using pdfkit
    pdfkit.from_string(rendered_html, output_path)

    return output_path
