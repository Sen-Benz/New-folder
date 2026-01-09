# 🚀 Quick Start Guide - Honeypot Log Analyzer

Get up and running in 5 minutes!

## ⚡ The Fast Track

### 1. Install (30 seconds)
```bash
pip install -r requirements.txt
```

### 2. Run Sample Analysis (5 seconds)
```bash
python analyze.py logs/sample_honeypot_logs.json
```

### 3. View Results
Open files in `output/` folder:
- `top_ips.png` - See who attacked most
- `top_usernames.png` - See what they targeted
- `attacks_by_time.png` - See when attacks happened
- `service_distribution.png` - See attack breakdown
- `summary_report.txt` - Read findings

**Total time**: 5 minutes ✅

---

## 📚 What You're Seeing

### Sample Analysis Results
```
Total Attacks: 12
Top Attacker: 192.168.1.105 (50% of attacks)
Most Targeted: admin (6 attempts)
Primary Target: SSH (58% of attacks)
Suspicious Activity: 1 brute-force pattern detected
```

**Interpretation**:
- One attacker (192.168.1.105) is very active
- They're repeatedly trying the "admin" account
- They're focusing on SSH
- Pattern suggests automated brute-force attack

### Generated Charts Explained

**top_ips.png**
- Bar chart showing 192.168.1.105 is clear leader
- This attacker needs to be blocked/monitored

**top_usernames.png**
- "admin" account is prime target
- Suggests weak password risk on admin account

**attacks_by_time.png**
- Attacks spread throughout day (not one burst)
- Suggests either multiple attackers OR automated scanning

**service_distribution.png**
- SSH gets 58% of attacks
- Web gets 42% of attacks

---

## 🔧 Use Your Own Logs

### Step 1: Prepare Your Logs
Save honeypot logs as JSON or CSV in `logs/` folder:

**JSON format**:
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

**CSV format**:
```
timestamp,ip,username,password,service,result
2026-01-08T08:15:23Z,192.168.1.105,admin,password123,SSH,failed
```

### Step 2: Analyze
```bash
python analyze.py logs/your_logs.json
```

### Step 3: Check Results
```bash
ls output/
# or on Windows: dir output
```

---

## 🎯 Common Commands

### Analyze with Custom Thresholds
```bash
# Flag IPs after 10 attempts (instead of default 5)
python analyze.py logs/honeypot_logs.json --ip-threshold 10
```

### Skip Creating Charts (Terminal Only)
```bash
python analyze.py logs/honeypot_logs.json --no-visualizations
```

### Save Results to Different Folder
```bash
python analyze.py logs/honeypot_logs.json --output-dir ./my_results
```

### Get Help
```bash
python analyze.py --help
```

---

## ❓ Troubleshooting

### Error: "No module named 'pandas'"
```bash
pip install pandas matplotlib numpy
```

### Error: "File not found"
Make sure your log file path is correct:
```bash
python analyze.py ./logs/sample_honeypot_logs.json
```

### Charts not saving
Create output directory:
```bash
mkdir output
```

---

## 📊 Understanding the Output

### Console Output Means

✅ `[+]` = Success (green checkmark)
- "Successfully loaded 12 log entries"
- "Cleaning complete"

📋 `[*]` = Information (status update)
- "Analyzing top 10 attacking IPs..."
- "Creating bar chart..."

⚠️ `[-]` = Warning/Error (red)
- "No IP column found"

---

## 🎓 Next Steps

1. **Modify the analyzer** - Edit `src/analyzer.py` to add your own analysis
2. **Try different log data** - Analyze your real honeypot logs
3. **Adjust detection** - Change thresholds for your environment
4. **Portfolio building** - Take screenshots and write up findings

---

## 📝 Key Takeaways

- ✅ This tool automates what SOC analysts do manually
- ✅ Pattern detection saves hours of log review
- ✅ Visualization makes findings clear to non-technical people
- ✅ This is a real skill used in cybersecurity jobs

---

**Questions?** Check:
- `README.md` - Full documentation
- `docs/LEARNING_GUIDE.md` - Learn concepts
- `docs/SETUP.md` - Installation help
- `docs/SOC_REPORT_TEMPLATE.md` - Report writing
