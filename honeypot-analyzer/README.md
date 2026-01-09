# Honeypot Log Analyzer & Attack Dashboard

A beginner-friendly Python tool for analyzing and visualizing honeypot attack logs. Learn SOC analyst skills by processing security data and extracting actionable insights.

## 📋 Project Overview

This project demonstrates how Security Operations Center (SOC) analysts work with honeypot data to understand attacker behavior. You'll learn:

- **Data Analysis**: Parse and clean security logs
- **Pattern Recognition**: Identify brute-force attacks and suspicious activity
- **Visualization**: Create charts that tell a security story
- **Reporting**: Generate security-focused summaries

### What is a Honeypot?

A honeypot is a decoy system that attracts attackers. It logs all their activities without compromising real systems. This project analyzes those logs to understand attacker tactics.

## 🎯 Features

### Core Analysis
- ✅ Load logs from JSON or CSV files
- ✅ Clean and standardize log data
- ✅ Count total attack attempts
- ✅ Identify top attacking IP addresses
- ✅ Find most targeted usernames
- ✅ Detect common passwords used
- ✅ Analyze attack patterns by time and service

### Detection & Insights
- ✅ Detect brute-force attack patterns
- ✅ Flag suspicious IP activity
- ✅ Identify targeted usernames
- ✅ Generate risk assessments

### Visualizations
- ✅ Bar charts for top attackers and targets
- ✅ Line graphs for time-based attack patterns
- ✅ Pie charts for service distribution
- ✅ Summary reports in text format

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Python Packages

```bash
pip install -r requirements.txt
```

This installs:
- **pandas**: Data manipulation and analysis
- **matplotlib**: Chart creation and visualization
- **numpy**: Numerical computing (dependency)

### Step 2: Verify Installation

```bash
python -c "import pandas; import matplotlib; print('✓ All packages installed!')"
```

## 🚀 Quick Start

### Option 1: Use Sample Data (Recommended First)

```bash
python analyze.py logs/sample_honeypot_logs.json
```

### Option 2: Analyze Your Own Honeypot Logs

```bash
python analyze.py logs/your_honeypot_logs.json
```

### With Custom Thresholds

```bash
python analyze.py logs/honeypot_logs.json --ip-threshold 10 --username-threshold 15
```

### Skip Visualizations (Terminal Only)

```bash
python analyze.py logs/honeypot_logs.json --no-visualizations
```

## 📊 Output Files

After running the analyzer, check the `output/` directory:

| File | Description |
|------|-------------|
| `top_ips.png` | Bar chart of most active attacking IPs |
| `top_usernames.png` | Bar chart of most targeted usernames |
| `service_distribution.png` | Pie chart showing attack breakdown by service |
| `attacks_by_time.png` | Line graph showing attack patterns by hour |
| `summary_report.txt` | Text summary of all findings |

## 📁 Log File Format

### JSON Format

```json
[
  {
    "timestamp": "2026-01-08T08:15:23Z",
    "ip": "192.168.1.105",
    "username": "admin",
    "password": "password123",
    "service": "SSH",
    "result": "failed"
  }
]
```

### CSV Format

```
timestamp,ip,username,password,service,result
2026-01-08T08:15:23Z,192.168.1.105,admin,password123,SSH,failed
2026-01-08T08:16:45Z,192.168.1.105,root,admin,SSH,failed
```

### Required Fields

- `timestamp` or `time` or `datetime` - When the attack occurred
- `ip` or `source_ip` - Attacker's IP address
- `username` or `user` or `login` - Target username
- `password` or `passwd` or `pass` - Password attempted
- `service` or `protocol` - Target service (SSH, Web, FTP, etc.)

## 🔍 Understanding the Analysis

### Total Attacks
The sum of all attack attempts in your honeypot logs.

### Top Attacking IPs
Which IP addresses conducted the most attacks. These are your primary threat actors.

**What it means**: If an IP has 100+ attacks, it's likely an automated botnet or sustained attack.

### Top Targeted Usernames
Which usernames were attacked most frequently.

**Why it matters**: Attackers often target common usernames (admin, root, test) using password lists.

### Top Passwords Used
The most common passwords attackers attempted.

**Security insight**: Shows which default credentials attackers rely on.

### Attack Distribution by Service
What percentage of attacks target SSH vs Web vs other services.

**Use case**: Helps prioritize defense - if 80% target SSH, focus on SSH hardening.

### Attack Patterns by Hour
When most attacks occur (time of day, timezone).

**Analyst tip**: Correlates with attacker's timezone and activity patterns.

### Brute-Force Detection
Flags suspicious patterns like:
- Single IP with 10+ attempts
- Single username targeted 20+ times
- Rapid-fire password attempts

## 💡 How SOC Analysts Use This Data

1. **Threat Intelligence**: Share top IPs with blocklists or SIEM
2. **Incident Response**: Investigate high-risk patterns
3. **Security Hardening**: Fix services targeted most
4. **Metrics Reporting**: Document attack volume trends
5. **Trend Analysis**: Identify new attack campaigns

## 🐍 Project Structure

```
honeypot-analyzer/
├── analyze.py                      # Main entry point
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── src/
│   ├── log_parser.py              # Log loading & cleaning
│   ├── analyzer.py                # Security analysis
│   └── visualizer.py              # Chart generation
├── logs/
│   └── sample_honeypot_logs.json   # Example data
└── output/                         # Generated reports & charts
```

## 📚 Learning Concepts

### For Beginners
- Reading and parsing JSON/CSV files
- Data cleaning and standardization
- Using pandas DataFrames
- Creating visualizations with matplotlib
- Command-line arguments with argparse

### For Intermediate
- Pattern detection algorithms
- Time-series analysis
- Data aggregation and grouping
- Risk scoring methodologies

## 🔐 Security & Ethics

**Important**:
- ✅ **Only analyze logs from YOUR OWN honeypot**
- ✅ **Do NOT attack or scan real systems**
- ✅ **This is for EDUCATIONAL purposes only**
- ✅ **Do NOT share honeypot data publicly**
- ✅ **Respect privacy and legal regulations**

## 🛠️ Customization

### Add More Analysis

Edit `src/analyzer.py` to add new methods:

```python
def get_attack_success_rate(self):
    """Calculate percentage of successful attacks."""
    if 'result' not in self.df.columns:
        return 0
    successful = (self.df['result'] == 'success').sum()
    return (successful / len(self.df) * 100)
```

### Modify Visualization Colors

In `src/visualizer.py`, change color values:

```python
colors = ['#ff6b6b', '#4ecdc4', '#45b7d1']  # RGB hex codes
```

## ❓ Troubleshooting

### "No module named 'pandas'"
```bash
pip install pandas matplotlib numpy
```

### "File not found" error
Ensure your log file path is correct and uses forward slashes (`/`) or raw strings.

### Charts not saving
Check that the `output/` directory exists and is writable:
```bash
mkdir output
```

### Empty analysis results
Verify your log file has the required columns (see Log File Format section).

## 📝 Portfolio Tips

### For Your Resume/Portfolio

**Project Description**:
> "Developed a Python-based log analysis tool that processes honeypot attack data, identifying attack patterns and generating security visualizations. Simulates SOC analyst workflows including data cleaning, pattern detection, and threat reporting. Demonstrates skills in Python, pandas, data visualization, and cybersecurity concepts."

**Key Skills Demonstrated**:
- Python programming (pandas, matplotlib)
- Data analysis and pattern recognition
- Security operations and threat analysis
- Command-line tool development
- Data visualization
- Problem-solving and debugging

### GitHub Portfolio

1. Upload to GitHub
2. Add sample outputs to `/output/` folder
3. Include your analysis findings in a Discussion post
4. Document what you learned

### For Internship/OJT Applications

Reference this project when discussing:
- Data analysis experience
- Security operations knowledge
- Python programming skills
- Real-world problem-solving ability

## 🎓 Educational Extensions

**Try these to expand your skills**:

1. **Add Database Support**: Store results in SQLite
2. **Real-time Monitoring**: Watch logs as they're written
3. **Email Alerts**: Send reports when suspicious activity detected
4. **Machine Learning**: Use clustering to find new attack patterns
5. **Web Dashboard**: Create a Flask/Django web interface
6. **API Integration**: Send alerts to Slack/Teams
7. **Geolocation**: Map attacks by country using IP geolocation

## 📖 Further Reading

- [SANS: Security Onion Docs](https://securityonion.net/)
- [Splunk Log Analysis Guide](https://www.splunk.com/)
- [Python pandas Tutorial](https://pandas.pydata.org/docs/user_guide/index.html)
- [Matplotlib Visualization](https://matplotlib.org/stable/contents.html)

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review sample log format in `logs/sample_honeypot_logs.json`
3. Verify all required packages are installed

## 📄 License

This project is provided for educational purposes. Use responsibly and ethically.

---

**Created**: January 2026
**Purpose**: Educational cybersecurity project
**Skill Level**: Beginner to Early-Intermediate
