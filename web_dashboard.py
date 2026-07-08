#!/usr/bin/env python3
"""
ShutterShell Web Dashboard
Real-time web interface for viewing scan results.
"""
import csv
import os
import json
from datetime import datetime
from collections import defaultdict
from flask import Flask, render_template_string, jsonify, send_from_directory

app = Flask(__name__)

# Dashboard HTML template
DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShutterShell Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: #0a0a0a; color: #e0e0e0; }
        .header { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 20px 40px; border-bottom: 2px solid #e94560; }
        .header h1 { color: #e94560; font-size: 1.8em; }
        .header p { color: #a0a0a0; margin-top: 5px; }
        .container { max-width: 1400px; margin: 0 auto; padding: 20px; }
        .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 20px; }
        .stat { background: #1a1a2e; padding: 20px; border-radius: 10px; text-align: center; border: 1px solid #0f3460; }
        .stat h2 { color: #e94560; font-size: 2em; }
        .stat p { color: #a0a0a0; font-size: 0.9em; margin-top: 5px; }
        .grid { display: grid; grid-template-columns: 2fr 1fr; gap: 20px; }
        .panel { background: #1a1a2e; border-radius: 10px; padding: 20px; border: 1px solid #0f3460; }
        .panel h3 { color: #e94560; margin-bottom: 15px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #2a2a4a; }
        th { background: #16213e; color: #e94560; position: sticky; top: 0; }
        tr:hover { background: #16213e; }
        .badge { padding: 3px 8px; border-radius: 12px; font-size: 0.75em; }
        .badge-red { background: rgba(233,69,96,0.2); color: #e94560; }
        .badge-blue { background: rgba(0,188,212,0.2); color: #00bcd4; }
        .scrollable { max-height: 400px; overflow-y: auto; }
        .snapshot-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
        .snapshot { border-radius: 8px; overflow: hidden; }
        .snapshot img { width: 100%; height: 120px; object-fit: cover; }
        .snapshot p { padding: 5px 10px; background: #16213e; font-size: 0.8em; }
        .refresh { background: #e94560; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; }
        .refresh:hover { background: #d63651; }
        .live { color: #4caf50; animation: pulse 2s infinite; }
        @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
        code { background: #16213e; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🔥 ShutterShell Dashboard <span class="live">● LIVE</span></h1>
        <p>Real-time scan monitoring | Auto-refresh: 30s</p>
    </div>
    <div class="container">
        <div class="stats" id="stats">
            <div class="stat"><h2 id="total">-</h2><p>Total Findings</p></div>
            <div class="stat"><h2 id="unique">-</h2><p>Unique IPs</p></div>
            <div class="stat"><h2 id="creds">-</h2><p>Credentials</p></div>
            <div class="stat"><h2 id="snaps">-</h2><p>Snapshots</p></div>
        </div>
        <div class="grid">
            <div class="panel">
                <h3>🔓 Vulnerable Targets</h3>
                <div class="scrollable">
                    <table>
                        <thead><tr><th>IP</th><th>Port</th><th>Device</th><th>Vulnerability</th></tr></thead>
                        <tbody id="targets"></tbody>
                    </table>
                </div>
            </div>
            <div class="panel">
                <h3>🔑 Credentials Found</h3>
                <div class="scrollable">
                    <table>
                        <thead><tr><th>IP</th><th>User</th><th>Pass</th></tr></thead>
                        <tbody id="credentials"></tbody>
                    </table>
                </div>
            </div>
        </div>
        <div class="panel" style="margin-top: 20px;">
            <h3>📷 Snapshots</h3>
            <div class="snapshot-grid" id="snapshots"></div>
        </div>
    </div>
    <script>
        async function refresh() {
            try {
                const res = await fetch('/api/data');
                const data = await res.json();
                document.getElementById('total').textContent = data.total;
                document.getElementById('unique').textContent = data.unique_ips;
                document.getElementById('creds').textContent = data.credentials;
                document.getElementById('snaps').textContent = data.snapshots;
                document.getElementById('targets').innerHTML = data.targets.map(r =>
                    `<tr><td>${r.ip}</td><td>${r.port}</td><td><span class="badge badge-blue">${r.device}</span></td><td><span class="badge badge-red">${r.vulnerability}</span></td></tr>`
                ).join('');
                document.getElementById('credentials').innerHTML = data.creds.map(r =>
                    `<tr><td>${r.ip}</td><td><code>${r.username}</code></td><td><code>${r.password}</code></td></tr>`
                ).join('');
                document.getElementById('snapshots').innerHTML = data.snapshots_list.map(s =>
                    `<div class="snapshot"><img src="/snapshots/${s.file}" alt="snapshot"><p>${s.name}</p></div>`
                ).join('');
            } catch(e) { console.error(e); }
        }
        refresh();
        setInterval(refresh, 30000);
    </script>
</body>
</html>
"""

class Dashboard:
    def __init__(self, results_dir):
        self.results_dir = results_dir
        self.results_csv = os.path.join(results_dir, 'results.csv')
        self.snapshots_dir = os.path.join(results_dir, 'snapshots')

    def get_data(self):
        """Get all scan data."""
        results = []
        if os.path.exists(self.results_csv):
            with open(self.results_csv, 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    if len(row) >= 6:
                        results.append({
                            'ip': row[0], 'port': row[1], 'device': row[2],
                            'username': row[3], 'password': row[4], 'vulnerability': row[5]
                        })

        snapshots = []
        if os.path.exists(self.snapshots_dir):
            for f in os.listdir(self.snapshots_dir):
                if f.endswith(('.jpg', '.jpeg', '.png')):
                    snapshots.append({'file': f, 'name': f.replace('-', ':').split('.')[0]})

        return {
            'total': len(results),
            'unique_ips': len(set(r['ip'] for r in results)),
            'credentials': sum(1 for r in results if r['username']),
            'snapshots': len(snapshots),
            'targets': results,
            'creds': [r for r in results if r['username']],
            'snapshots_list': snapshots
        }


def create_app(results_dir):
    dashboard = Dashboard(results_dir)

    @app.route('/')
    def index():
        return render_template_string(DASHBOARD_HTML)

    @app.route('/api/data')
    def api_data():
        return jsonify(dashboard.get_data())

    @app.route('/snapshots/<filename>')
    def snapshot(filename):
        return send_from_directory(dashboard.snapshots_dir, filename)

    return app


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='ShutterShell Web Dashboard')
    parser.add_argument('-d', '--dir', required=True, help='Scan results directory')
    parser.add_argument('-p', '--port', type=int, default=8080, help='Port (default: 8080)')
    parser.add_argument('--host', default='0.0.0.0', help='Host (default: 0.0.0.0)')

    args = parser.parse_args()
    print(f"Starting ShutterShell Dashboard on http://{args.host}:{args.port}")
    print(f"Monitoring: {args.dir}")
    create_app(args.dir).run(host=args.host, port=args.port, debug=False)
