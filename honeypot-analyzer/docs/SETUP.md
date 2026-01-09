# Honeypot Log Analyzer - Installation & Setup Guide

## Step-by-Step Installation

### 1. Prerequisites Check

Before starting, ensure you have Python installed:

```bash
python --version
```

You should see Python 3.8 or higher. If not, download from [python.org](https://www.python.org/downloads/).

### 2. Install Required Libraries

Navigate to the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- **pandas** (2.0.3): Data manipulation and analysis
- **matplotlib** (3.7.1): Creating charts and visualizations
- **numpy** (1.24.3): Numerical computing support

**Expected Output**:
```
Successfully installed pandas-2.0.3 matplotlib-3.7.1 numpy-1.24.3
```

### 3. Verify Installation

Test that everything works:

```bash
python -c "import pandas as pd; import matplotlib.pyplot as plt; print('✓ Installation successful!')"
```

If you see "Installation successful!", you're ready to go!

### 4. Running Your First Analysis

Use the sample honeypot logs included in the project:

```bash
python analyze.py logs/sample_honeypot_logs.json
```

**What you'll see**:
```
======================================================================
HONEYPOT LOG ANALYZER
======================================================================
[STEP 1] Loading honeypot logs...
[+] Successfully loaded 12 log entries from JSON

[STEP 2] Cleaning and preparing data...
[*] Cleaning log data...
    - Original entries: 12
    - Columns: timestamp, ip, source_ip, username, ...
    - Converted 'timestamp' to datetime format
[+] Cleaning complete. Final entries: 12

[STEP 3] Initializing security analyzer...
[*] Analyzer initialized with 12 log entries

[STEP 4] Performing security analysis...
[+] Total attack attempts: 12

[*] Analyzing top 10 attacking IP addresses...
[+] Top attacking IPs identified:
    1. 192.168.1.105: 5 attacks (41.67%)
    2. 192.168.1.106: 2 attacks (16.67%)
    ...
```

### 5. Check Output

After analysis completes, check the `output/` folder for:
- `top_ips.png` - Chart of attacking IPs
- `top_usernames.png` - Chart of targeted usernames
- `attacks_by_time.png` - Attack timeline
- `service_distribution.png` - Service breakdown
- `summary_report.txt` - Text summary

## Troubleshooting

### Problem: "command not found: python"

**Solution**: Python isn't in your PATH. Try:
```bash
python3 analyze.py logs/sample_honeypot_logs.json
```

If that works, replace all `python` commands with `python3`.

### Problem: "No module named 'pandas'"

**Solution**: Reinstall packages:
```bash
pip install --upgrade pandas matplotlib numpy
```

### Problem: "Permission denied" or access error

**Windows**: Run Command Prompt as Administrator
**Mac/Linux**: Use `sudo pip install` if needed

### Problem: Charts not saving

**Solution**: Ensure output directory exists:
```bash
mkdir output
```

### Problem: "Could not find log file"

**Solution**: Check file path is correct:
```bash
python analyze.py ./logs/sample_honeypot_logs.json
```

Use `./` to specify current directory.

## Using Your Own Honeypot Logs

### Format Your Log File

Your logs can be JSON or CSV format.

**JSON Example** (save as `.json`):
```json
[
  {
    "timestamp": "2026-01-08T08:15:23Z",
    "ip": "192.168.1.105",
    "username": "admin",
    "password": "password123",
    "service": "SSH",
    "result": "failed"
  },
  {
    "timestamp": "2026-01-08T08:16:45Z",
    "ip": "192.168.1.105",
    "username": "root",
    "password": "admin",
    "service": "SSH",
    "result": "failed"
  }
]
```

**CSV Example** (save as `.csv`):
```
timestamp,ip,username,password,service,result
2026-01-08T08:15:23Z,192.168.1.105,admin,password123,SSH,failed
2026-01-08T08:16:45Z,192.168.1.105,root,admin,SSH,failed
```

### Place Log File in Project

1. Save your log file to the `logs/` folder
2. Run analyzer:
   ```bash
   python analyze.py logs/your_logfile.json
   ```

## Advanced Options

### Custom IP Threshold

Flag IPs as suspicious after N attempts (default is 5):

```bash
python analyze.py logs/honeypot_logs.json --ip-threshold 10
```

### Custom Username Threshold

Flag usernames as suspicious after N attempts (default is 10):

```bash
python analyze.py logs/honeypot_logs.json --username-threshold 20
```

### Custom Output Directory

Save results to a specific folder:

```bash
python analyze.py logs/honeypot_logs.json --output-dir ./my_results
```

### Skip Visualizations (Terminal Only)

Only print results without creating PNG files:

```bash
python analyze.py logs/honeypot_logs.json --no-visualizations
```

## System Requirements

| Requirement | Minimum | Recommended |
|------------|---------|-------------|
| Python | 3.8 | 3.9+ |
| RAM | 512 MB | 2 GB |
| Disk Space | 50 MB | 500 MB |
| OS | Windows/Mac/Linux | Any |

## Next Steps

1. ✅ Run sample analysis
2. ✅ Review generated charts
3. ✅ Analyze your own honeypot logs
4. ✅ Customize thresholds for your needs
5. ✅ Add findings to portfolio

## Performance Notes

- **Small logs** (< 10K entries): < 1 second
- **Medium logs** (10K - 100K): 1-5 seconds
- **Large logs** (> 100K): May take longer

For very large logs, consider splitting them before analysis.

## Getting Help

If you encounter issues:

1. Check Troubleshooting section above
2. Review the README.md for detailed documentation
3. Examine sample log file format in `logs/sample_honeypot_logs.json`
4. Verify all required columns exist in your log file

Happy analyzing! 🔍
