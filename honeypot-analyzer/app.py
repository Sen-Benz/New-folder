"""
Honeypot Log Analyzer - Streamlit Web Dashboard

Interactive web interface for analyzing honeypot logs.
Features:
  - File upload (JSON/CSV)
  - Real-time analysis
  - Interactive charts
  - Adjustable thresholds
  - Export results

Usage:
    streamlit run app.py

Then open http://localhost:8501 in your browser
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path
import io

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from log_parser import load_logs, clean_logs, get_log_summary
from analyzer import HoneypotAnalyzer
from visualizer import HoneypotVisualizer


# ============ PAGE CONFIG ============
st.set_page_config(
    page_title="Honeypot Log Analyzer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============ CUSTOM STYLING ============
st.markdown("""
    <style>
        .main-title {
            color: #FF6B6B;
            font-size: 2.5em;
            text-align: center;
            margin-bottom: 10px;
        }
        .subtitle {
            color: #666;
            text-align: center;
            margin-bottom: 30px;
        }
        .metric-card {
            background-color: #f0f2f6;
            padding: 20px;
            border-radius: 10px;
            margin: 10px 0;
        }
        .warning-box {
            background-color: #fff3cd;
            padding: 15px;
            border-left: 4px solid #ff6b6b;
            border-radius: 5px;
            margin: 20px 0;
        }
    </style>
""", unsafe_allow_html=True)

# ============ SIDEBAR - FILE UPLOAD & SETTINGS ============
st.sidebar.title("⚙️ Configuration")
st.sidebar.markdown("---")

# Upload method selection
upload_method = st.sidebar.radio(
    "Select Input Method:",
    ["📁 Upload File", "📊 Use Sample Data"],
    help="Upload your honeypot logs or analyze sample data"
)

# File uploader or sample data
df = None
if upload_method == "📁 Upload File":
    st.sidebar.subheader("Upload Honeypot Logs")
    uploaded_file = st.sidebar.file_uploader(
        "Choose a log file (JSON or CSV):",
        type=["json", "csv"],
        help="Select your honeypot log file"
    )
    
    if uploaded_file:
        try:
            # Read file based on type
            if uploaded_file.name.endswith('.json'):
                import json
                logs = json.load(uploaded_file)
                if isinstance(logs, dict):
                    logs = [logs]
                df = pd.DataFrame(logs)
            else:  # CSV
                df = pd.read_csv(uploaded_file)
            
            st.sidebar.success(f"✅ Loaded {len(df)} log entries")
        except Exception as e:
            st.sidebar.error(f"❌ Error loading file: {e}")
else:
    # Use sample data
    try:
        sample_path = Path(__file__).parent / 'logs' / 'sample_honeypot_logs.json'
        df = load_logs(str(sample_path))
        st.sidebar.success(f"✅ Loaded sample data ({len(df)} entries)")
    except Exception as e:
        st.sidebar.error(f"❌ Error loading sample data: {e}")

# Analysis settings
st.sidebar.subheader("📈 Analysis Settings")

if df is not None:
    ip_threshold = st.sidebar.slider(
        "IP Attack Threshold",
        min_value=2,
        max_value=20,
        value=5,
        help="Flag IPs with this many attempts as suspicious"
    )
    
    username_threshold = st.sidebar.slider(
        "Username Attack Threshold",
        min_value=5,
        max_value=50,
        value=10,
        help="Flag usernames with this many attempts as suspicious"
    )
    
    top_n = st.sidebar.slider(
        "Top N Items to Display",
        min_value=5,
        max_value=20,
        value=10,
        help="Number of top IPs, usernames, etc. to show"
    )
else:
    ip_threshold = 5
    username_threshold = 10
    top_n = 10

# ============ MAIN CONTENT ============
st.markdown("<h1 class='main-title'>🛡️ Honeypot Log Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Interactive Security Analysis Dashboard</p>", unsafe_allow_html=True)

if df is None:
    st.warning("⚠️ Please upload a file or select 'Use Sample Data' to begin analysis")
else:
    # ============ DATA OVERVIEW ============
    st.subheader("📋 Data Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Entries",
            f"{len(df):,}",
            help="Total number of log entries"
        )
    
    with col2:
        # Find IP column
        ip_col = None
        for col in ['ip', 'source_ip', 'attacker_ip', 'src_ip']:
            if col in df.columns:
                ip_col = col
                break
        
        unique_ips = df[ip_col].nunique() if ip_col else 0
        st.metric(
            "Unique Attackers",
            unique_ips,
            help="Number of unique IP addresses"
        )
    
    with col3:
        # Find username column
        username_col = None
        for col in ['username', 'user', 'login', 'account']:
            if col in df.columns:
                username_col = col
                break
        
        unique_users = df[username_col].nunique() if username_col else 0
        st.metric(
            "Targeted Accounts",
            unique_users,
            help="Number of unique usernames targeted"
        )
    
    with col4:
        # Find service column
        service_col = None
        for col in ['service', 'protocol', 'target_service', 'type']:
            if col in df.columns:
                service_col = col
                break
        
        unique_services = df[service_col].nunique() if service_col else 0
        st.metric(
            "Services Targeted",
            unique_services,
            help="Number of unique services attacked"
        )
    
    st.markdown("---")
    
    # ============ DATA CLEANING & ANALYSIS ============
    try:
        # Clean logs
        df_clean = clean_logs(df)
        
        # Initialize analyzer
        analyzer = HoneypotAnalyzer(df_clean)
        
        # Perform analysis
        total_attacks = analyzer.get_total_attacks()
        top_ips = analyzer.get_top_attacking_ips(limit=top_n)
        top_usernames = analyzer.get_top_usernames(limit=top_n)
        top_passwords = analyzer.get_top_passwords(limit=top_n)
        service_dist = analyzer.get_attacks_by_service()
        time_dist = analyzer.get_attacks_by_time()
        brute_force = analyzer.detect_brute_force(
            ip_threshold=ip_threshold,
            username_threshold=username_threshold
        )
        
        # ============ TABS FOR ORGANIZATION ============
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🎯 Summary",
            "📊 Visualizations",
            "🔍 Detailed Analysis",
            "🚨 Alerts",
            "💾 Export"
        ])
        
        # ============ TAB 1: SUMMARY ============
        with tab1:
            st.subheader("Executive Summary")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                summary_text = f"""
                **Total Attack Attempts:** {total_attacks}
                
                **Time Period:** {df_clean[df_clean.columns[0]].min()} to {df_clean[df_clean.columns[0]].max() if df_clean.columns[0] in ['timestamp', 'time', 'datetime'] else 'N/A'}
                
                **Top Attacker:** {top_ips.iloc[0]['IP Address'] if not top_ips.empty else 'N/A'} ({top_ips.iloc[0]['Attack Count'] if not top_ips.empty else 0} attacks)
                
                **Most Targeted:** {top_usernames.iloc[0]['Username'] if not top_usernames.empty else 'N/A'} ({top_usernames.iloc[0]['Attempts'] if not top_usernames.empty else 0} attempts)
                
                **Primary Service:** {service_dist.iloc[0]['Service'] if not service_dist.empty else 'N/A'} ({service_dist.iloc[0]['Attacks'] if not service_dist.empty else 0} attacks)
                """
                st.markdown(summary_text)
            
            with col2:
                st.subheader("Key Metrics")
                st.write(f"📍 Unique IPs: {top_ips.shape[0]}")
                st.write(f"👤 Unique Users: {top_usernames.shape[0]}")
                st.write(f"🔐 Unique Passwords: {top_passwords.shape[0]}")
                st.write(f"📡 Services: {service_dist.shape[0]}")
        
        # ============ TAB 2: VISUALIZATIONS ============
        with tab2:
            st.subheader("Attack Patterns & Visualizations")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Top Attacking IPs")
                if not top_ips.empty:
                    st.bar_chart(
                        data=top_ips.set_index('IP Address')['Attack Count'],
                        use_container_width=True,
                        height=400
                    )
                else:
                    st.info("No IP data available")
            
            with col2:
                st.subheader("Top Targeted Usernames")
                if not top_usernames.empty:
                    st.bar_chart(
                        data=top_usernames.set_index('Username')['Attempts'],
                        use_container_width=True,
                        height=400
                    )
                else:
                    st.info("No username data available")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Attacks by Time")
                if not time_dist.empty:
                    st.line_chart(
                        data=time_dist.set_index('Hour')['Attacks'],
                        use_container_width=True,
                        height=400
                    )
                else:
                    st.info("No time data available")
            
            with col2:
                st.subheader("Service Distribution")
                if not service_dist.empty:
                    st.bar_chart(
                        data=service_dist.set_index('Service')['Attacks'],
                        use_container_width=True,
                        height=400
                    )
                else:
                    st.info("No service data available")
        
        # ============ TAB 3: DETAILED ANALYSIS ============
        with tab3:
            st.subheader("Detailed Analysis Tables")
            
            analysis_type = st.radio(
                "Select Analysis:",
                ["Top Attacking IPs", "Top Targeted Usernames", "Top Passwords", "Service Breakdown", "Time Distribution"],
                horizontal=True
            )
            
            if analysis_type == "Top Attacking IPs":
                st.dataframe(top_ips, use_container_width=True)
            elif analysis_type == "Top Targeted Usernames":
                st.dataframe(top_usernames, use_container_width=True)
            elif analysis_type == "Top Passwords":
                # Mask passwords for display
                display_df = top_passwords.copy()
                display_df['Password'] = display_df['Password'].apply(lambda x: '*' * len(x) if len(x) > 0 else 'empty')
                st.dataframe(display_df, use_container_width=True)
            elif analysis_type == "Service Breakdown":
                st.dataframe(service_dist, use_container_width=True)
            else:  # Time Distribution
                st.dataframe(time_dist, use_container_width=True)
        
        # ============ TAB 4: ALERTS & SUSPICIOUS ACTIVITY ============
        with tab4:
            st.subheader("🚨 Suspicious Activity Detection")
            
            if not brute_force.empty:
                st.warning(f"⚠️ Detected {len(brute_force)} suspicious pattern(s)")
                st.dataframe(brute_force, use_container_width=True)
                
                st.markdown("**Risk Assessment:**")
                high_risk = brute_force[brute_force['Risk'] == 'High']
                medium_risk = brute_force[brute_force['Risk'] == 'Medium']
                
                col1, col2 = st.columns(2)
                with col1:
                    st.error(f"🔴 High Risk: {len(high_risk)}")
                with col2:
                    st.warning(f"🟡 Medium Risk: {len(medium_risk)}")
            else:
                st.success("✅ No significant suspicious patterns detected")
        
        # ============ TAB 5: EXPORT & DOWNLOAD ============
        with tab5:
            st.subheader("📥 Export Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Export as CSV**")
                
                # Prepare CSV data
                csv_buffer = io.StringIO()
                csv_data = "=== HONEYPOT LOG ANALYSIS REPORT ===\n\n"
                csv_data += f"Total Attacks: {total_attacks}\n\n"
                
                if not top_ips.empty:
                    csv_data += "TOP ATTACKING IPs:\n"
                    csv_data += top_ips.to_csv(index=False)
                    csv_data += "\n\n"
                
                if not top_usernames.empty:
                    csv_data += "TOP TARGETED USERNAMES:\n"
                    csv_data += top_usernames.to_csv(index=False)
                    csv_data += "\n\n"
                
                if not service_dist.empty:
                    csv_data += "SERVICE DISTRIBUTION:\n"
                    csv_data += service_dist.to_csv(index=False)
                
                st.download_button(
                    label="⬇️ Download CSV",
                    data=csv_data,
                    file_name="honeypot_analysis.csv",
                    mime="text/csv"
                )
            
            with col2:
                st.markdown("**Export Data**")
                
                # JSON export
                import json
                json_data = {
                    'total_attacks': int(total_attacks),
                    'top_ips': top_ips.to_dict('records') if not top_ips.empty else [],
                    'top_usernames': top_usernames.to_dict('records') if not top_usernames.empty else [],
                    'service_distribution': service_dist.to_dict('records') if not service_dist.empty else [],
                }
                
                st.download_button(
                    label="⬇️ Download JSON",
                    data=json.dumps(json_data, indent=2),
                    file_name="honeypot_analysis.json",
                    mime="application/json"
                )
            
            st.markdown("---")
            st.subheader("Raw Data Export")
            st.download_button(
                label="⬇️ Download Original Logs",
                data=df.to_csv(index=False),
                file_name="honeypot_logs_cleaned.csv",
                mime="text/csv"
            )
    
    except Exception as e:
        st.error(f"❌ Error during analysis: {str(e)}")
        st.info("Please check your log file format and try again")

# ============ FOOTER ============
st.markdown("---")
st.markdown("""
    <p style='text-align: center; color: #999; font-size: 0.9em;'>
    🛡️ Honeypot Log Analyzer | Interactive SOC Analysis Dashboard<br>
    For educational purposes | Analyze your own honeypot logs only
    </p>
""", unsafe_allow_html=True)
