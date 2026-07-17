/**
 * SOC Dashboard - JavaScript
 * Handles real-time log fetching and UI updates
 */

// Fetch and update logs
async function fetchLogs() {
    try {
        const response = await fetch('/api/logs');
        const logs = await response.json();
        displayLogs(logs);
    } catch (error) {
        console.error('Error fetching logs:', error);
    }
}

// Fetch and update statistics
async function fetchStatistics() {
    try {
        const response = await fetch('/api/statistics');
        const stats = await response.json();
        displayStatistics(stats);
    } catch (error) {
        console.error('Error fetching statistics:', error);
    }
}

// Display logs in table
function displayLogs(logs) {
    const tableBody = document.getElementById('logs-table-body');
    
    if (logs.length === 0) {
        tableBody.innerHTML = '<tr><td colspan="5">No logs found</td></tr>';
        return;
    }

    tableBody.innerHTML = logs.map(log => `
        <tr>
            <td>${log.timestamp}</td>
            <td>${log.event_type}</td>
            <td><span class="severity-${log.severity.toLowerCase()}">${log.severity}</span></td>
            <td>${log.source_ip}</td>
            <td>${log.description}</td>
        </tr>
    `).join('');
}

// Display statistics
function displayStatistics(stats) {
    document.getElementById('critical-count').textContent = stats.critical_alerts;
    document.getElementById('high-count').textContent = stats.high_alerts;
    document.getElementById('medium-count').textContent = stats.medium_alerts;
    document.getElementById('low-count').textContent = stats.low_alerts;
    document.getElementById('total-count').textContent = stats.total_events;
    document.getElementById('last-updated').textContent = stats.last_updated;
}

// Initialize dashboard
function initDashboard() {
    fetchLogs();
    fetchStatistics();
    
    // Refresh data every 10 seconds
    setInterval(() => {
        fetchLogs();
        fetchStatistics();
    }, 10000);
}

// Run on page load
document.addEventListener('DOMContentLoaded', initDashboard);
