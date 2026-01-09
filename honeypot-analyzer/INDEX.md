# 📚 Documentation Index

Welcome to the Honeypot Log Analyzer project! Here's your guide to all documentation.

## 🎯 Start Here

### For First-Time Users
1. **[QUICKSTART.md](./QUICKSTART.md)** (5 min read) - Get running in 5 minutes
2. **[README.md](./README.md)** (15 min read) - Full project overview

### For Installation Help
- **[docs/SETUP.md](./docs/SETUP.md)** - Step-by-step installation guide with troubleshooting

### For Learning
- **[docs/LEARNING_GUIDE.md](./docs/LEARNING_GUIDE.md)** - Learn cybersecurity concepts behind the project

### For Portfolio/Interviews
- **[docs/PORTFOLIO.md](./docs/PORTFOLIO.md)** - How to present this project professionally
- **[docs/SOC_REPORT_TEMPLATE.md](./docs/SOC_REPORT_TEMPLATE.md)** - Write professional security reports

---

## 📖 Documentation Guide

### QUICKSTART.md
**Best for**: Getting started immediately
- 5-minute setup
- Running sample analysis
- Understanding basic output
- Common commands
- Troubleshooting quick fixes

**Read this if**: You want to run the tool RIGHT NOW

---

### README.md
**Best for**: Complete project understanding
- Project overview
- Feature list
- Detailed installation
- Log file formats
- How SOC analysts use this
- Customization options
- Troubleshooting

**Read this if**: You want to understand the whole project

---

### docs/SETUP.md
**Best for**: Installation and environment setup
- Step-by-step Python setup
- Dependency installation
- Verification testing
- Troubleshooting specific errors
- Advanced options
- System requirements

**Read this if**: You're having setup problems or want detailed installation steps

---

### docs/LEARNING_GUIDE.md
**Best for**: Understanding cybersecurity concepts
- What is a honeypot?
- What is a SOC?
- Why log analysis matters
- Attack patterns explained
- Data analysis concepts
- Real SOC workflows
- Career path connections
- Learning resources

**Read this if**: You want to understand WHY you're doing this, not just HOW

---

### docs/PORTFOLIO.md
**Best for**: Presenting your project professionally
- Project elevator pitch
- Resume bullet points
- Portfolio presentation
- Live demo scripts
- Interview talking points
- GitHub setup
- Competitive advantages
- Supporting documentation

**Read this if**: You're putting this on your portfolio, resume, or preparing for interviews

---

### docs/SOC_REPORT_TEMPLATE.md
**Best for**: Writing professional security reports
- Executive summary format
- Findings presentation
- Risk assessment
- Recommendations
- Threat actor profiling
- Technical analysis details
- Report template with examples

**Read this if**: You want to write professional security reports like a real SOC analyst

---

## 🗂️ File Structure

```
honeypot-analyzer/
├── QUICKSTART.md               ← Start here for fast setup
├── README.md                   ← Main documentation
├── INDEX.md                    ← This file
├── requirements.txt            ← Python packages needed
├── analyze.py                  ← Main program (run this!)
│
├── src/                        ← Source code
│   ├── log_parser.py          ← Load and clean logs
│   ├── analyzer.py            ← Security analysis
│   └── visualizer.py          ← Create charts
│
├── logs/                       ← Log files
│   └── sample_honeypot_logs.json  ← Example data (run analysis on this!)
│
├── output/                     ← Results (created after running)
│   ├── top_ips.png            ← Chart of attacking IPs
│   ├── top_usernames.png      ← Chart of targeted usernames
│   ├── attacks_by_time.png    ← Timeline of attacks
│   ├── service_distribution.png ← Pie chart of services
│   └── summary_report.txt     ← Text summary
│
└── docs/                       ← Detailed documentation
    ├── SETUP.md               ← Installation guide
    ├── LEARNING_GUIDE.md      ← Cybersecurity education
    ├── PORTFOLIO.md           ← Portfolio/interview tips
    └── SOC_REPORT_TEMPLATE.md ← Report writing guide
```

---

## 🚀 Quick Navigation

### "I just want to run it"
→ [QUICKSTART.md](./QUICKSTART.md)

### "I'm having installation problems"
→ [docs/SETUP.md](./docs/SETUP.md)

### "I want to understand what I'm analyzing"
→ [docs/LEARNING_GUIDE.md](./docs/LEARNING_GUIDE.md)

### "I need to present this for school/interview"
→ [docs/PORTFOLIO.md](./docs/PORTFOLIO.md)

### "I want to write a professional report"
→ [docs/SOC_REPORT_TEMPLATE.md](./docs/SOC_REPORT_TEMPLATE.md)

### "I need complete project info"
→ [README.md](./README.md)

---

## 📊 Document Reading Time

| Document | Time | Best For |
|----------|------|----------|
| QUICKSTART.md | 5 min | Getting started |
| README.md | 15 min | Full understanding |
| docs/SETUP.md | 20 min | Detailed setup help |
| docs/LEARNING_GUIDE.md | 30 min | Concepts & education |
| docs/PORTFOLIO.md | 25 min | Career/portfolio |
| docs/SOC_REPORT_TEMPLATE.md | 20 min | Professional reporting |

**Total**: 2-3 hours to read everything (but you don't need to!)

---

## 🎓 Reading Path by Role

### Student Wanting to Learn
1. QUICKSTART.md (run it first)
2. docs/LEARNING_GUIDE.md (understand concepts)
3. README.md (full context)
4. docs/SOC_REPORT_TEMPLATE.md (write report)

### Portfolio/Job Applicant
1. QUICKSTART.md (test it works)
2. docs/PORTFOLIO.md (prepare presentation)
3. README.md (reference)
4. docs/SOC_REPORT_TEMPLATE.md (write analysis)

### Cybersecurity Professional
1. README.md (understand features)
2. src/* (review code)
3. docs/SOC_REPORT_TEMPLATE.md (reporting)
4. Customize for your use case

---

## 💡 Tips for Maximum Learning

### Tip 1: Run First, Read Later
```bash
python analyze.py logs/sample_honeypot_logs.json
```
Then see what happens. Read docs to understand why.

### Tip 2: Experiment
- Try different log files
- Change thresholds (`--ip-threshold 20`)
- Skip visualizations (`--no-visualizations`)
- See what breaks and why

### Tip 3: Read for Context
After running the tool:
- Read docs/LEARNING_GUIDE.md to understand concepts
- Read docs/SOC_REPORT_TEMPLATE.md to interpret results
- Read docs/PORTFOLIO.md to present findings

### Tip 4: Connect to Real Work
- Understand how this relates to actual SOC jobs
- See career paths in docs/LEARNING_GUIDE.md
- Learn interview tips in docs/PORTFOLIO.md

---

## 🔍 Searching Documentation

### By Topic

**Installation Help**
- docs/SETUP.md (detailed)
- README.md → Troubleshooting section

**Understanding Honeypots**
- docs/LEARNING_GUIDE.md → "What is a Honeypot"
- README.md → Project Overview

**Writing Reports**
- docs/SOC_REPORT_TEMPLATE.md (full template)
- docs/PORTFOLIO.md → Report examples

**Portfolio Building**
- docs/PORTFOLIO.md (main)
- docs/LEARNING_GUIDE.md → Career sections

**Using the Tool**
- README.md → Features & How to Run
- QUICKSTART.md → Quick reference

---

## 📞 Getting Help

### Installation Issues
→ Check [docs/SETUP.md](./docs/SETUP.md) Troubleshooting section

### Understanding Concepts
→ Read [docs/LEARNING_GUIDE.md](./docs/LEARNING_GUIDE.md)

### How to Present Project
→ See [docs/PORTFOLIO.md](./docs/PORTFOLIO.md)

### Writing Professional Reports
→ Use [docs/SOC_REPORT_TEMPLATE.md](./docs/SOC_REPORT_TEMPLATE.md)

### Everything Else
→ Check [README.md](./README.md) FAQ section

---

## ✅ Checklist: Getting Started

- [ ] Read QUICKSTART.md (5 min)
- [ ] Run `pip install -r requirements.txt`
- [ ] Run `python analyze.py logs/sample_honeypot_logs.json`
- [ ] Check `output/` folder for results
- [ ] Read README.md for more info
- [ ] Read docs/LEARNING_GUIDE.md to understand concepts
- [ ] Prepare to show this project!

---

## 🎉 You're Ready!

**Next**: Run [QUICKSTART.md](./QUICKSTART.md) steps to get started!

**Questions?** Check the appropriate documentation above.

**Happy analyzing!** 🔍🛡️
