"""
SOC Log Monitoring Dashboard
Main Flask application for security log monitoring and visualization
"""

from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Sample data generator for demonstration
def generate_sample_logs(count=20):
    """Generate sample security logs for testing"""
    log_types = ["Authentication Failed", "Unauthorized Access", "Malware Detected", 
                 "DDoS Attempt", "Port Scan", "SQL Injection", "Brute Force Attack"]
    severity_levels = ["Low", "Medium", "High", "Critical"]
    sources = ["192.168.1.100", "10.0.0.50", "172.16.0.25", "203.0.113.45"]
    
    logs = []
    for i in range(count):
        logs.append({
            "id": i + 1,
            "timestamp": (datetime.now() - timedelta(minutes=random.randint(1, 120))).strftime("%Y-%m-%d %H:%M:%S"),
            "event_type": random.choice(log_types),
            "severity": random.choice(severity_levels),
            "source_ip": random.choice(sources),
            "description": f"Security event detected from {random.choice(sources)}"
        })
    return sorted(logs, key=lambda x: x['timestamp'], reverse=True)

@app.route('/')
def index():
    """Render the main dashboard page"""
    return render_template('index.html')

@app.route('/api/logs')
def get_logs():
    """API endpoint to fetch security logs"""
    logs = generate_sample_logs(20)
    return jsonify(logs)

@app.route('/api/statistics')
def get_statistics():
    """API endpoint to fetch dashboard statistics"""
    logs = generate_sample_logs(100)
    
    stats = {
        "total_events": len(logs),
        "critical_alerts": sum(1 for log in logs if log['severity'] == 'Critical'),
        "high_alerts": sum(1 for log in logs if log['severity'] == 'High'),
        "medium_alerts": sum(1 for log in logs if log['severity'] == 'Medium'),
        "low_alerts": sum(1 for log in logs if log['severity'] == 'Low'),
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return jsonify(stats)

@app.route('/api/event-types')
def get_event_types():
    """API endpoint to fetch event type distribution"""
    logs = generate_sample_logs(100)
    event_counts = {}
    
    for log in logs:
        event_type = log['event_type']
        event_counts[event_type] = event_counts.get(event_type, 0) + 1
    
    return jsonify(event_counts)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
