# 🎯 Honeypot Log Analyzer - Project Overview

## 📊 Complete Project Structure

```
honeypot-analyzer/
│
├── 🚀 ENTRY POINTS
│   ├── analyze.py              ← MAIN PROGRAM (RUN THIS!)
│   └── generate_logs.py        ← Create test data
│
├── 📖 START HERE (Documentation)
│   ├── QUICKSTART.md           ← 5-minute setup guide
│   ├── INDEX.md                ← Navigation guide
│   └── PROJECT_COMPLETE.md     ← What you have & next steps
│
├── 📚 DETAILED DOCS
│   ├── README.md               ← Full documentation
│   └── docs/
│       ├── SETUP.md            ← Installation help
│       ├── LEARNING_GUIDE.md   ← Cybersecurity education
│       ├── PORTFOLIO.md        ← Portfolio/interview tips
│       └── SOC_REPORT_TEMPLATE.md ← Professional reports
│
├── 🐍 SOURCE CODE
│   └── src/
│       ├── log_parser.py       ← Load & clean logs
│       ├── analyzer.py         ← Security analysis
│       └── visualizer.py       ← Chart generation
│
├── 💾 DATA & RESULTS
│   ├── logs/
│   │   └── sample_honeypot_logs.json ← Example data
│   └── output/                 ← Generated charts
│       ├── top_ips.png
│       ├── top_usernames.png
│       ├── attacks_by_time.png
│       ├── service_distribution.png
│       └── summary_report.txt
│
└── ⚙️ CONFIG
    ├── requirements.txt         ← Python packages
    └── .gitignore             ← Git ignore file
```

---

## ⚡ Quick Start (5 Minutes)

### 1. Install
```bash
pip install -r requirements.txt
```

### 2. Run
```bash
python analyze.py logs/sample_honeypot_logs.json
```

### 3. View Results
Open files in `output/` folder - see charts and summary!

---

## 📖 Documentation Map

### By Reading Time
```
5 min  → QUICKSTART.md
15 min → README.md
20 min → docs/SETUP.md
30 min → docs/LEARNING_GUIDE.md
25 min → docs/PORTFOLIO.md
20 min → docs/SOC_REPORT_TEMPLATE.md
```

### By Goal
```
"Run it now!"           → QUICKSTART.md
"Understand concepts"   → docs/LEARNING_GUIDE.md
"Fix installation"      → docs/SETUP.md
"Build portfolio"       → docs/PORTFOLIO.md
"Write report"          → docs/SOC_REPORT_TEMPLATE.md
"Everything"            → README.md
```

---

## 🎓 What This Project Does

### In Simple Terms
```
Honeypot Log File (100s-1000s of attacks)
         ↓
    LOADS & CLEANS DATA
         ↓
   ANALYZES PATTERNS
         ↓
   CREATES CHARTS
         ↓
Professional Report (what SOC analysts do!)
```

### What You Learn
- ✅ How to load & clean security data
- ✅ How to find attack patterns
- ✅ How to create professional visualizations
- ✅ How SOC analysts work
- ✅ Real cybersecurity concepts

### Skills Developed
- Python programming
- Data analysis (pandas)
- Data visualization (matplotlib)
- Cybersecurity fundamentals
- Professional reporting

---

## 🔍 Example Workflow

### Step 1: Prepare
```bash
# Your honeypot logs are in JSON or CSV
# Place in logs/ folder
```

### Step 2: Analyze
```bash
python analyze.py logs/honeypot_logs.json
```

### Step 3: Results Appear
```
Console Output:
  - Total attacks: 50
  - Top attacker: 192.168.1.50 (25 attacks)
  - Most targeted: admin (20 attempts)
  
Charts Generated:
  - top_ips.png
  - top_usernames.png
  - attacks_by_time.png
  - service_distribution.png
  - summary_report.txt
```

### Step 4: Interpret
```
What it means:
  - One IP is very active (suspicious!)
  - Admin account is target (needs strong password)
  - Attacks at consistent times (automated?)
```

### Step 5: Report
```
Professional Finding:
  "192.168.1.50 conducted 25 SSH brute-force attacks
   targeting admin account. Recommend immediate action."
```

---

## 🛠️ Using Your Honeypot Logs

### Format Your Logs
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

### Place in logs/ Folder
```
honeypot-analyzer/
└── logs/
    ├── sample_honeypot_logs.json (exists)
    └── your_logs.json (add here)
```

### Run Analyzer
```bash
python analyze.py logs/your_logs.json
```

---

## 💡 Key Features

### Analysis Performed
- ✅ Total attack count
- ✅ Top attacking IPs
- ✅ Most targeted usernames
- ✅ Most common passwords
- ✅ Attacks by service type
- ✅ Attacks by time of day
- ✅ Brute-force pattern detection

### Visualizations Created
- ✅ Bar charts (top IPs, usernames)
- ✅ Line graph (attacks over time)
- ✅ Pie chart (service distribution)
- ✅ Text report (summary)

### Detection Capabilities
- ✅ Single IP with many attempts
- ✅ Multiple IPs attacking same account
- ✅ High-frequency password guessing
- ✅ Targeted vs. random attacks

---

## 🎯 Perfect For

### Students
- Learning cybersecurity
- School projects
- Understanding security operations

### Job Seekers
- Building portfolio
- Preparing for interviews
- Learning data analysis

### Professionals
- Training/education
- Proof-of-concept
- Honeypot log analysis

---

## 🚀 Getting Started

### Your First Run
```bash
# 1. Install packages
pip install -r requirements.txt

# 2. Run on sample data
python analyze.py logs/sample_honeypot_logs.json

# 3. Check output folder
# Windows: dir output
# Mac/Linux: ls output
```

**Total Time: 5 minutes** ⏱️

### Understanding It
```bash
# Read QUICKSTART.md for overview (5 min)
# Run the analyzer to see it work (1 min)
# Read docs/LEARNING_GUIDE.md to understand (30 min)
```

**Total Time: 35 minutes** 📚

### Portfolio Building
```bash
# Run analyzer (1 min)
# Generate test logs to experiment (10 min)
# Write professional report (30 min)
# Add to GitHub with screenshots (20 min)
```

**Total Time: 1 hour** 💼

---

## 📊 Output Examples

### Console Output
```
======================================================================
HONEYPOT LOG ANALYZER
======================================================================

[STEP 1] Loading honeypot logs...
[+] Successfully loaded 12 log entries

[STEP 2] Cleaning and preparing data...
[+] Cleaning complete. Final entries: 12

[STEP 4] Performing security analysis...
[+] Total attack attempts: 12

[+] Top attacking IPs:
    1. 192.168.1.105: 6 attacks (50%)
    2. 192.168.1.106: 2 attacks (17%)

[+] Most targeted usernames:
    1. admin: 6 attempts (50%)
    
[STEP 5] Creating visualizations...
[+] Saved: output/top_ips.png
[+] Saved: output/summary_report.txt

======================================================================
ANALYSIS COMPLETE
======================================================================
```

### Generated Charts
```
top_ips.png
  Bar chart showing 192.168.1.105 leads with 6 attacks
  
top_usernames.png
  Bar chart showing "admin" most targeted with 6 attempts
  
attacks_by_time.png
  Line graph showing attacks spread throughout day
  
service_distribution.png
  Pie chart: SSH 58%, Web 42%
```

### Text Report
```
======================================================================
HONEYPOT LOG ANALYSIS REPORT
======================================================================

Total Attack Attempts: 12

TOP 10 ATTACKING IP ADDRESSES
IP Address  Attack Count  Percentage
192.168.1.105      6         50.00

SUSPICIOUS BRUTE-FORCE ACTIVITY
[Medium] High IP Activity: 192.168.1.105 (6 attempts)

======================================================================
```

---

## 🔐 Security Notes

✅ **Safe to Use**
- Works only on your own honeypot logs
- No external calls or data transmission
- Fully offline operation

⚠️ **Important**
- Only analyze YOUR honeypot logs
- Do NOT scan or attack other systems
- Educational purposes only

---

## 🎓 Learning Outcomes

After completing this project, you'll understand:

### Cybersecurity
- How honeypots work
- How SOC analysts think
- Attack patterns & detection
- Threat assessment methodology
- Professional security reporting

### Programming
- Python best practices
- Data processing workflows
- Command-line tool development
- Error handling
- Documentation

### Data Analysis
- Loading different formats (JSON, CSV)
- Data cleaning techniques
- Pattern recognition
- Visualization best practices
- Statistical analysis

---

## 🚀 Next Level

### Want to Expand?
1. **Add ML** - Anomaly detection
2. **Real-time** - Live log monitoring
3. **Web UI** - Flask dashboard
4. **Integration** - SIEM connectivity
5. **Reporting** - Automated alerts

See docs/PORTFOLIO.md for advanced tips!

---

## 📞 Quick Reference

### Common Commands
```bash
# Analyze with defaults
python analyze.py logs/sample_honeypot_logs.json

# Custom IP threshold (alert after 10 attempts)
python analyze.py logs/honeypot_logs.json --ip-threshold 10

# Terminal output only (no charts)
python analyze.py logs/honeypot_logs.json --no-visualizations

# Custom output directory
python analyze.py logs/honeypot_logs.json --output-dir ./results

# Generate test logs
python generate_logs.py > logs/test_logs.json

# Get help
python analyze.py --help
```

### File Locations
```
Log files:     honeypot-analyzer/logs/
Results:       honeypot-analyzer/output/
Source code:   honeypot-analyzer/src/
Documentation: honeypot-analyzer/docs/ & root folder
```

---

## ✨ What Makes This Special

✅ **Complete** - Everything you need
✅ **Documented** - Guides for every level
✅ **Practical** - Real SOC workflows
✅ **Professional** - Portfolio-ready code
✅ **Educational** - Learn while doing
✅ **Extensible** - Easy to customize
✅ **Beginner-Friendly** - Clear explanations

---

## 🎉 Ready to Start?

### Option 1: Just Run It
```bash
pip install -r requirements.txt
python analyze.py logs/sample_honeypot_logs.json
```
**Time: 2 min** ⚡

### Option 2: Learn First
1. Read QUICKSTART.md
2. Read docs/LEARNING_GUIDE.md
3. Run analyzer
4. **Time: 40 min** 📚

### Option 3: Full Deep Dive
1. Read all docs
2. Run analyzer
3. Generate test logs
4. Write report
5. Add to portfolio
**Time: 2-3 hours** 🏆

---

**Choose your path and get started!** 🚀

Next: [👉 Read QUICKSTART.md](./QUICKSTART.md)
