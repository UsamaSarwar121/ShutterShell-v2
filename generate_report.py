#!/usr/bin/env python3
"""
ShutterShell HTML Report Generator
Generates visual HTML reports from scan results.
"""
import csv
import os
import base64
from datetime import datetime
from collections import defaultdict


def image_to_base64(image_path):
    """Convert image file to base64 data URI."""
    try:
        with open(image_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode()
        ext = os.path.splitext(image_path)[1].lower()
        mime = 'image/jpeg' if ext in ['.jpg', '.jpeg'] else 'image/png'
        return f"data:{mime};base64,{img_data}"
    except:
        return None


def generate_report(results_dir, output_file='report.html'):
    """Generate HTML report from scan results.

    Args:
        results_dir: Directory containing results.csv and snapshots/
        output_file: Output HTML file path
    """
    results_csv = os.path.join(results_dir, 'results.csv')
    snapshots_dir = os.path.join(results_dir, 'snapshots')

    if not os.path.exists(results_csv):
        print(f"Error: {results_csv} not found")
        return

    # Read results
    results = []
    with open(results_csv, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 6:
                results.append({
                    'ip': row[0],
                    'port': row[1],
                    'device': row[2],
                    'username': row[3],
                    'password': row[4],
                    'vulnerability': row[5]
                })

    # Load snapshots
    snapshots = {}
    if os.path.exists(snapshots_dir):
        for f in os.listdir(snapshots_dir):
            if f.endswith(('.jpg', '.jpeg', '.png')):
                ip_port = f.split('-')[0] + ':' + f.split('-')[1]
                snapshots[ip_port] = os.path.join(snapshots_dir, f)

    # Calculate stats
    total = len(results)
    unique_ips = len(set(r['ip'] for r in results))
    vuln_types = defaultdict(int)
    devices = defaultdict(int)
    for r in results:
        vuln_types[r['vulnerability']] += 1
        devices[r['device']] += 1
    with_creds = sum(1 for r in results if r['username'])

    # Generate HTML
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShutterShell Scan Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #0a0a0a; color: #e0e0e0; }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 20px; }}
        .header {{ background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 40px; border-radius: 15px; margin-bottom: 30px; border: 1px solid #0f3460; }}
        .header h1 {{ font-size: 2.5em; color: #e94560; margin-bottom: 10px; }}
        .header p {{ color: #a0a0a0; font-size: 1.1em; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-bottom: 30px; }}
        .stat-card {{ background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 25px; border-radius: 15px; text-align: center; border: 1px solid #0f3460; }}
        .stat-card h3 {{ color: #e94560; font-size: 2.5em; margin-bottom: 5px; }}
        .stat-card p {{ color: #a0a0a0; font-size: 0.9em; }}
        .section {{ background: #1a1a2e; padding: 25px; border-radius: 15px; margin-bottom: 20px; border: 1px solid #0f3460; }}
        .section h2 {{ color: #e94560; margin-bottom: 20px; font-size: 1.5em; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #2a2a4a; }}
        th {{ background: #16213e; color: #e94560; font-weight: 600; }}
        tr:hover {{ background: #16213e; }}
        .badge {{ padding: 5px 12px; border-radius: 20px; font-size: 0.85em; font-weight: 600; }}
        .badge-danger {{ background: rgba(233, 69, 96, 0.2); color: #e94560; }}
        .badge-warning {{ background: rgba(255, 193, 7, 0.2); color: #ffc107; }}
        .badge-info {{ background: rgba(0, 188, 212, 0.2); color: #00bcd4; }}
        .badge-success {{ background: rgba(76, 175, 80, 0.2); color: #4caf50; }}
        .snapshots {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }}
        .snapshot {{ background: #16213e; border-radius: 10px; overflow: hidden; }}
        .snapshot img {{ width: 100%; height: 200px; object-fit: cover; }}
        .snapshot-info {{ padding: 15px; }}
        .snapshot-info h4 {{ color: #e94560; margin-bottom: 5px; }}
        .snapshot-info p {{ color: #a0a0a0; font-size: 0.9em; }}
        .footer {{ text-align: center; padding: 20px; color: #666; font-size: 0.9em; }}
        .chart {{ display: flex; gap: 10px; flex-wrap: wrap; margin-top: 15px; }}
        .chart-item {{ flex: 1; min-width: 150px; background: #16213e; padding: 15px; border-radius: 10px; }}
        .chart-item .label {{ color: #a0a0a0; font-size: 0.85em; margin-bottom: 5px; }}
        .chart-item .value {{ color: #e94560; font-size: 1.8em; font-weight: bold; }}
        .chart-bar {{ height: 8px; background: #2a2a4a; border-radius: 4px; margin-top: 10px; overflow: hidden; }}
        .chart-bar-fill {{ height: 100%; background: linear-gradient(90deg, #e94560, #0f3460); border-radius: 4px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔥 ShutterShell Scan Report</h1>
            <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>Scan Results: {results_dir}</p>
        </div>

        <div class="stats">
            <div class="stat-card">
                <h3>{total}</h3>
                <p>Total Findings</p>
            </div>
            <div class="stat-card">
                <h3>{unique_ips}</h3>
                <p>Unique IPs</p>
            </div>
            <div class="stat-card">
                <h3>{with_creds}</h3>
                <p>Credentials Found</p>
            </div>
            <div class="stat-card">
                <h3>{len(snapshots)}</h3>
                <p>Snapshots</p>
            </div>
        </div>

        <div class="section">
            <h2>📊 Vulnerability Breakdown</h2>
            <div class="chart">
"""
    max_vuln = max(vuln_types.values()) if vuln_types else 1
    for vuln, count in sorted(vuln_types.items(), key=lambda x: -x[1]):
        pct = (count / max_vuln) * 100
        html += f"""                <div class="chart-item">
                    <div class="label">{vuln}</div>
                    <div class="value">{count}</div>
                    <div class="chart-bar"><div class="chart-bar-fill" style="width: {pct}%"></div></div>
                </div>
"""
    html += """            </div>
        </div>

        <div class="section">
            <h2>📹 Device Types</h2>
            <div class="chart">
"""
    max_dev = max(devices.values()) if devices else 1
    for dev, count in sorted(devices.items(), key=lambda x: -x[1]):
        pct = (count / max_dev) * 100
        html += f"""                <div class="chart-item">
                    <div class="label">{dev}</div>
                    <div class="value">{count}</div>
                    <div class="chart-bar"><div class="chart-bar-fill" style="width: {pct}%"></div></div>
                </div>
"""
    html += """            </div>
        </div>

        <div class="section">
            <h2>🔓 Discovered Credentials</h2>
            <table>
                <thead>
                    <tr>
                        <th>IP Address</th>
                        <th>Port</th>
                        <th>Device</th>
                        <th>Username</th>
                        <th>Password</th>
                        <th>Vulnerability</th>
                    </tr>
                </thead>
                <tbody>
"""
    creds = [r for r in results if r['username']]
    for r in creds:
        html += f"""                    <tr>
                        <td>{r['ip']}</td>
                        <td>{r['port']}</td>
                        <td><span class="badge badge-info">{r['device']}</span></td>
                        <td><code>{r['username']}</code></td>
                        <td><code>{r['password']}</code></td>
                        <td><span class="badge badge-danger">{r['vulnerability']}</span></td>
                    </tr>
"""
    html += """                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>📷 All Vulnerable Targets</h2>
            <table>
                <thead>
                    <tr>
                        <th>IP Address</th>
                        <th>Port</th>
                        <th>Device</th>
                        <th>Vulnerability</th>
                    </tr>
                </thead>
                <tbody>
"""
    for r in results:
        html += f"""                    <tr>
                        <td>{r['ip']}</td>
                        <td>{r['port']}</td>
                        <td><span class="badge badge-info">{r['device']}</span></td>
                        <td><span class="badge badge-danger">{r['vulnerability']}</span></td>
                    </tr>
"""
    html += """                </tbody>
            </table>
        </div>
"""
    # Add snapshots section
    if snapshots:
        html += """
        <div class="section">
            <h2>📸 Captured Snapshots</h2>
            <div class="snapshots">
"""
        for ip_port, img_path in list(snapshots.items())[:12]:  # Show max 12
            b64 = image_to_base64(img_path)
            if b64:
                html += f"""                <div class="snapshot">
                    <img src="{b64}" alt="Camera snapshot">
                    <div class="snapshot-info">
                        <h4>{ip_port}</h4>
                        <p>{os.path.basename(img_path)}</p>
                    </div>
                </div>
"""
        html += """            </div>
        </div>
"""

    html += f"""
        <div class="footer">
            <p>Generated by ShutterShell - IP Camera Security Testing Framework</p>
            <p>⚠️ For authorized security testing only</p>
        </div>
    </div>
</body>
</html>
"""

    # Write report
    with open(output_file, 'w') as f:
        f.write(html)

    print(f"Report generated: {output_file}")
    print(f"  Total findings: {total}")
    print(f"  Unique IPs: {unique_ips}")
    print(f"  Credentials found: {with_creds}")
    print(f"  Snapshots: {len(snapshots)}")


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='ShutterShell Report Generator')
    parser.add_argument('-i', '--input', required=True, help='Scan results directory')
    parser.add_argument('-o', '--output', default='report.html', help='Output HTML file')

    args = parser.parse_args()
    generate_report(args.input, args.output)
