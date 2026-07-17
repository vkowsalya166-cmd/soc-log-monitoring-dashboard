# 🔒 SOC Log Monitoring Dashboard

A Security Operations Center (SOC) log monitoring dashboard built with Python Flask. This dashboard provides real-time visualization of security logs and events.

## Features

- ✅ Real-time security log display
- ✅ Alert severity classification (Critical, High, Medium, Low)
- ✅ Statistics and metrics visualization
- ✅ RESTful API endpoints
- ✅ Responsive web interface
- ✅ Auto-refresh functionality

## Project Structure

```
soc-log-monitoring-dashboard/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Dashboard HTML template
├── static/
│   ├── css/
│   │   └── style.css          # Dashboard styling
│   └── js/
│       └── script.js          # Frontend JavaScript
└── README.md                  # Project documentation
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/vkowsalya166-cmd/soc-log-monitoring-dashboard.git
   cd soc-log-monitoring-dashboard
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the dashboard**
   - Open your browser and go to: `http://localhost:5000`

## API Endpoints

### GET `/`
- Returns the main dashboard page

### GET `/api/logs`
- Returns a list of recent security logs
- Response format:
  ```json
  [
    {
      "id": 1,
      "timestamp": "2024-01-15 10:30:45",
      "event_type": "Authentication Failed",
      "severity": "High",
      "source_ip": "192.168.1.100",
      "description": "Security event detected"
    }
  ]
  ```

### GET `/api/statistics`
- Returns dashboard statistics
- Response format:
  ```json
  {
    "total_events": 100,
    "critical_alerts": 5,
    "high_alerts": 15,
    "medium_alerts": 30,
    "low_alerts": 50,
    "last_updated": "2024-01-15 10:35:20"
  }
  ```

### GET `/api/event-types`
- Returns distribution of event types
- Response format:
  ```json
  {
    "Authentication Failed": 25,
    "Unauthorized Access": 18,
    "Malware Detected": 12,
    "DDoS Attempt": 10
  }
  ```

## Technologies Used

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with dark theme

## Future Enhancements

- [ ] Database integration (MySQL, MongoDB)
- [ ] Real log file parsing
- [ ] User authentication
- [ ] Advanced filtering and search
- [ ] Charts and graphs (using Chart.js or similar)
- [ ] Email/Slack alerts
- [ ] Log export functionality
- [ ] Multi-user support

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## License

This project is open source and available under the MIT License.

## Support

For questions or issues, please create an issue on the GitHub repository.

---

**Happy Monitoring! 🔐**
