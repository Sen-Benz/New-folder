# 🌐 Streamlit Dashboard Guide

Interactive web dashboard for analyzing honeypot logs with real-time results.

## 🚀 Quick Start

### 1. Install Streamlit
```bash
pip install -r requirements.txt
# or specifically:
pip install streamlit==1.28.1
```

### 2. Run the Dashboard
```bash
streamlit run app.py
```

### 3. Open in Browser
```
http://localhost:8501
```

That's it! Dashboard opens automatically. 🎉

---

## 📊 Dashboard Features

### Left Sidebar
```
⚙️ CONFIGURATION
├── 📁 Input Method
│   ├── Upload File (JSON/CSV)
│   └── Use Sample Data
├── 📈 Analysis Settings
│   ├── IP Attack Threshold (2-20)
│   ├── Username Attack Threshold (5-50)
│   └── Top N Items (5-20)
```

### Main Content - Five Tabs

#### 1️⃣ **Summary Tab** 
```
Executive Summary
├── Total Attack Attempts
├── Time Period
├── Top Attacker IP
├── Most Targeted Account
└── Primary Service Attacked

Key Metrics
├── Unique IPs
├── Unique Usernames
├── Unique Passwords
└── Services Targeted
```

#### 2️⃣ **Visualizations Tab**
```
Interactive Charts
├── Bar Chart: Top Attacking IPs
├── Bar Chart: Top Targeted Usernames
├── Line Chart: Attacks by Time
└── Bar Chart: Service Distribution
```

#### 3️⃣ **Detailed Analysis Tab**
```
Data Tables (Selectable)
├── Top Attacking IPs
├── Top Targeted Usernames
├── Top Passwords (masked)
├── Service Breakdown
└── Time Distribution
```

#### 4️⃣ **Alerts Tab**
```
Suspicious Activity Detection
├── Brute-Force Patterns
├── High-Risk Threats
├── Medium-Risk Threats
└── Risk Assessment
```

#### 5️⃣ **Export Tab**
```
Download Results
├── Export as CSV
├── Export as JSON
└── Download Original Logs
```

---

## 🎮 Using the Dashboard

### Upload Your Own Logs
1. Select "📁 Upload File" in sidebar
2. Click "Choose a log file"
3. Select JSON or CSV from your computer
4. Dashboard auto-analyzes! 📊

### Adjust Analysis Settings
1. Use sliders in sidebar to change:
   - **IP Threshold**: Lower = more IPs flagged as suspicious
   - **Username Threshold**: Lower = more usernames flagged
   - **Top N**: Show 5-20 items in each category
2. Results update in real-time! ⚡

### View Different Analysis
1. Click tabs to switch between:
   - Summary (big picture)
   - Visualizations (charts)
   - Detailed Analysis (tables)
   - Alerts (suspicious activity)
   - Export (download data)

### Download Results
1. Go to "Export" tab
2. Choose format:
   - CSV (spreadsheet format)
   - JSON (structured data)
   - Original Logs (cleaned)
3. Click download button ⬇️

---

## 📁 Log File Requirements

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
```csv
timestamp,ip,username,password,service,result
2026-01-08T08:15:23Z,192.168.1.105,admin,password123,SSH,failed
```

### Required Columns (at least one of each type)
- **Timestamp**: timestamp, time, datetime, date
- **IP Address**: ip, source_ip, attacker_ip, src_ip
- **Username**: username, user, login, account
- **Password**: password, passwd, pass, pwd
- **Service**: service, protocol, target_service, type

---

## 🎨 Dashboard Sections Explained

### Summary Tab
**What You See**: Key numbers and findings at a glance

**Useful For**: 
- Quick overview of attack scale
- Identifying top threats
- Executive summaries

**Example Output**:
```
Total Attack Attempts: 50
Top Attacker: 192.168.1.105 (25 attacks)
Most Targeted: admin (15 attempts)
Primary Service: SSH (30 attacks)
```

### Visualizations Tab
**What You See**: Interactive charts showing patterns

**Useful For**:
- Understanding attack distribution
- Spotting trends
- Presentations

**Charts Show**:
- Which IPs are most active
- Which accounts are targeted
- When attacks occur
- Which services are attacked

### Detailed Analysis Tab
**What You See**: Exact numbers in table format

**Useful For**:
- Deep investigation
- Finding specific data
- Creating reports

**Tables Include**:
- Top 5-20 IPs with exact counts
- Targeted usernames with percentages
- Password usage statistics
- Service breakdown

### Alerts Tab
**What You See**: Flagged suspicious activity

**Useful For**:
- Identifying threats
- Understanding risk levels
- Prioritizing response

**Shows**:
- Brute-force patterns
- High-risk attacks
- Medium-risk activity
- Detailed threat info

### Export Tab
**What You See**: Download options for results

**Useful For**:
- Sharing findings
- Creating reports
- Further analysis
- Data preservation

**Download Formats**:
- CSV (Excel compatible)
- JSON (structured data)
- Original logs (cleaned)

---

## ⚙️ Tips & Tricks

### Tip 1: Adjust Thresholds
```
Lower thresholds = Catch more potential threats
Higher thresholds = Focus on critical threats

Example:
- Aggressive: IP threshold = 2 (flag after 2 attempts)
- Normal: IP threshold = 5 (default)
- Conservative: IP threshold = 10 (only major threats)
```

### Tip 2: Use Sample Data First
```
Don't have logs yet?
→ Use "Sample Data" option
→ See how dashboard works
→ Then upload your logs
```

### Tip 3: Compare Multiple Files
```
Analyze one file at a time
Switch between them using upload
Compare results in your notes
```

### Tip 4: Export for Reports
```
1. Analyze your logs
2. Export to CSV/JSON
3. Open in Excel/Python
4. Create detailed reports
```

### Tip 5: Screenshot Charts
```
Hover over any chart
→ Camera icon appears (top right)
→ Click to save as PNG
→ Use in presentations
```

---

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'streamlit'"
```bash
# Solution:
pip install streamlit==1.28.1
```

### Error: "File not found" when uploading
```
Make sure:
✅ File is JSON or CSV
✅ File path is correct
✅ File isn't corrupted
```

### Dashboard won't load
```bash
# Check Python version (3.9+)
python --version

# Restart Streamlit
Ctrl+C (stop it)
streamlit run app.py (restart)
```

### Charts not showing
```
Possible causes:
- Missing required columns in your log file
- Empty data after cleaning
- Try sample data first to verify
```

### Sliders not working
```
Make sure you:
✅ Uploaded a file or selected Sample Data
✅ Wait for initial analysis to complete
✅ Then adjust sliders
```

---

## 📊 Example Workflow

### Step 1: Start Dashboard
```bash
streamlit run app.py
# Opens http://localhost:8501
```

### Step 2: Load Data
```
Sidebar:
- Select "Upload File"
- Choose your honeypot_logs.json
- Wait for "✅ Loaded X entries"
```

### Step 3: Review Summary
```
Main area shows:
- Total attacks
- Top attacker IP
- Most targeted username
```

### Step 4: Explore Visualizations
```
Click "Visualizations" tab
- See attack patterns in charts
- Hover for exact numbers
- Screenshot if needed
```

### Step 5: Check for Threats
```
Click "Alerts" tab
- Review suspicious patterns
- See risk levels
- Identify action items
```

### Step 6: Download Results
```
Click "Export" tab
- Download as CSV
- Download as JSON
- Share with team
```

---

## 🎯 Common Scenarios

### Scenario 1: "Is my honeypot being attacked?"
1. Upload logs
2. Check Summary tab
3. If Total Attacks > 0 → Yes, being attacked
4. View severity in Alerts tab

### Scenario 2: "Who are the main attackers?"
1. Go to Visualizations tab
2. Look at "Top Attacking IPs" chart
3. See exact count in Detailed Analysis tab
4. Export list for blocking/monitoring

### Scenario 3: "What do attackers want?"
1. Check Summary tab → "Most Targeted"
2. Go to Detailed Analysis → "Top Targeted Usernames"
3. See exact targeting patterns
4. Harden those accounts first

### Scenario 4: "When do attacks happen?"
1. Go to Visualizations tab
2. Check "Attacks by Time" line chart
3. See patterns by hour of day
4. Adjust monitoring/staffing accordingly

### Scenario 5: "Create a report"
1. Analyze your logs
2. Take screenshots of key findings
3. Go to Export tab
4. Download CSV with all data
5. Create your report with charts + data

---

## 🚀 Advanced Usage

### Generate Custom Test Logs
```bash
python generate_logs.py > logs/test_logs.json
```

Then upload `test_logs.json` to dashboard!

### Analyze Multiple Log Files
```
1. Upload File A → view results → screenshot
2. Upload File B → compare findings
3. Upload File C → check trends over time
```

### Create Automated Reports
```bash
# Export CSV
# Open in Python/R
# Generate detailed analysis
# Email to stakeholders
```

---

## 📱 Browser Compatibility

Works on:
- ✅ Chrome
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

**Best experience**: Desktop browser, 1200px+ wide

---

## 💡 Tips for Presentations

### Demo to Management
```
1. Start with Summary tab (executive overview)
2. Show Visualizations (impressive charts)
3. Highlight Alerts (action items)
4. Export data (shows professionalism)
```

### Demo to Tech Team
```
1. Detailed Analysis tab (exact data)
2. Visualizations (spot patterns)
3. Alerts (threat investigation)
4. Export options (further analysis)
```

### Demo in Interviews
```
1. Explain your methodology (why you analyzed this)
2. Show Summary findings (what you found)
3. Walk through Visualizations (how analysis works)
4. Discuss Alerts (demonstrate threat thinking)
```

---

## ✨ What Makes This Dashboard Special

✅ **Real-Time** - See results instantly as you adjust settings
✅ **Interactive** - Click tabs, upload files, adjust sliders
✅ **Professional** - Clean, modern interface
✅ **Exportable** - Download your results
✅ **Beginner-Friendly** - Clear labels and organization
✅ **Portfolio-Ready** - Impressive for interviews
✅ **Educational** - Learn while using it

---

## 🔐 Data Privacy

### Your Data is Safe
- ✅ Dashboard runs locally (on your computer)
- ✅ No data sent to internet
- ✅ No cloud storage
- ✅ Complete privacy

### Security Notes
- Only analyze YOUR honeypot logs
- Don't share honeypot data publicly
- Use for education only
- Respect privacy regulations

---

## 🎓 Learning Path

### Beginner
```
1. Use sample data
2. Explore all tabs
3. Adjust sliders to see changes
4. Learn what each chart means
```

### Intermediate
```
1. Generate custom test logs
2. Upload different scenarios
3. Compare results
4. Download and analyze data
```

### Advanced
```
1. Modify app.py code
2. Add custom analysis
3. Create unique visualizations
4. Extend functionality
```

---

## 📞 Quick Reference

| Action | How |
|--------|-----|
| Start Dashboard | `streamlit run app.py` |
| Upload Logs | Sidebar → Upload File |
| Use Sample Data | Sidebar → Use Sample Data |
| Adjust Sensitivity | Sidebar → Move sliders |
| View Charts | Click Visualizations tab |
| See Details | Click Detailed Analysis tab |
| Check Threats | Click Alerts tab |
| Download Results | Click Export tab |
| Stop Dashboard | Ctrl+C in terminal |

---

**Enjoy your interactive honeypot analysis dashboard!** 🎉

For CLI version, use: `python analyze.py logs/your_logs.json`
For GUI version, use: `streamlit run app.py`
