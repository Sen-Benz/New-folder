"""
Honeypot Log Analyzer - Main Script

This is the entry point for analyzing honeypot logs.

Usage:
    python analyze.py <path_to_logfile> [--ip-threshold N] [--username-threshold N]

Example:
    python analyze.py logs/honeypot_logs.json
    python analyze.py logs/attacks.csv --ip-threshold 10 --username-threshold 15

This script will:
1. Load and parse the honeypot logs
2. Clean the data
3. Perform security analysis
4. Generate visualizations
5. Create a summary report

Educational Purpose:
This teaches how SOC analysts process raw security data into actionable insights.
"""

import sys
import argparse
from pathlib import Path

# Add src directory to path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from log_parser import load_logs, clean_logs, get_log_summary
from analyzer import HoneypotAnalyzer
from visualizer import HoneypotVisualizer


def main():
    """Main function to run the honeypot analyzer."""
    
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Honeypot Log Analyzer - Analyze and visualize honeypot attack logs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python analyze.py logs/honeypot_logs.json
  python analyze.py logs/attacks.csv --ip-threshold 10
        """
    )
    
    parser.add_argument('logfile', 
                       help='Path to honeypot log file (JSON or CSV)')
    parser.add_argument('--ip-threshold', type=int, default=5,
                       help='Minimum attacks from one IP to flag as suspicious (default: 5)')
    parser.add_argument('--username-threshold', type=int, default=10,
                       help='Minimum attacks on one username to flag (default: 10)')
    parser.add_argument('--output-dir', default='./output',
                       help='Directory to save output files (default: ./output)')
    parser.add_argument('--no-visualizations', action='store_true',
                       help='Skip creating visualization charts')
    
    args = parser.parse_args()
    
    # Check if log file exists
    if not Path(args.logfile).exists():
        print(f"[-] Error: Log file not found: {args.logfile}")
        sys.exit(1)
    
    print("\n" + "=" * 70)
    print("HONEYPOT LOG ANALYZER")
    print("=" * 70)
    print(f"Log file: {args.logfile}")
    print(f"Output directory: {args.output_dir}")
    print("=" * 70 + "\n")
    
    try:
        # ============ STEP 1: Load and Parse Logs ============
        print("[STEP 1] Loading honeypot logs...")
        df = load_logs(args.logfile)
        
        # ============ STEP 2: Clean Data ============
        print("\n[STEP 2] Cleaning and preparing data...")
        df_clean = clean_logs(df)
        
        # Display log summary
        print("\n[*] Log Summary:")
        summary = get_log_summary(df_clean)
        for key, value in summary.items():
            if key == 'columns':
                print(f"    - Columns: {', '.join(value)}")
            elif key == 'date_range' and value:
                print(f"    - Date range: {value['start']} to {value['end']}")
            elif key == 'missing_values':
                missing_count = sum(value.values())
                if missing_count > 0:
                    print(f"    - Missing values: {missing_count}")
        
        # ============ STEP 3: Initialize Analyzer ============
        print("\n[STEP 3] Initializing security analyzer...")
        analyzer = HoneypotAnalyzer(df_clean)
        
        # ============ STEP 4: Perform Analysis ============
        print("\n[STEP 4] Performing security analysis...")
        
        # Get total attacks
        total_attacks = analyzer.get_total_attacks()
        
        # Get top attacking IPs
        top_ips = analyzer.get_top_attacking_ips(limit=10)
        
        # Get top usernames
        top_usernames = analyzer.get_top_usernames(limit=10)
        
        # Get top passwords (masked for security)
        top_passwords = analyzer.get_top_passwords(limit=10)
        
        # Get service distribution
        service_dist = analyzer.get_attacks_by_service()
        
        # Get time-based analysis
        time_dist = analyzer.get_attacks_by_time()
        
        # Detect brute-force patterns
        print()
        brute_force = analyzer.detect_brute_force(
            ip_threshold=args.ip_threshold,
            username_threshold=args.username_threshold
        )
        
        # ============ STEP 5: Create Visualizations ============
        if not args.no_visualizations:
            print("\n[STEP 5] Creating visualizations...")
            visualizer = HoneypotVisualizer(output_dir=args.output_dir)
            
            # Create charts
            if not top_ips.empty:
                visualizer.plot_top_attacking_ips(top_ips)
            
            if not top_usernames.empty:
                visualizer.plot_top_usernames(top_usernames)
            
            if not service_dist.empty:
                visualizer.plot_service_distribution(service_dist)
            
            if not time_dist.empty:
                visualizer.plot_attacks_by_time(time_dist)
            
            # Create summary report
            analysis_results = analyzer.get_analysis_summary()
            visualizer.create_summary_report(analysis_results)
        
        # ============ STEP 6: Display Final Summary ============
        print("\n" + "=" * 70)
        print("ANALYSIS COMPLETE")
        print("=" * 70)
        print(f"\n[+] Successfully analyzed {total_attacks} attack attempts")
        
        if not args.no_visualizations:
            print(f"[+] Visualizations and reports saved to: {args.output_dir}")
        
        print("\n[*] Key Findings:")
        print(f"    - Total attack attempts: {total_attacks}")
        
        if not top_ips.empty:
            print(f"    - Most active attacker IP: {top_ips.iloc[0]['IP Address']} "
                  f"({top_ips.iloc[0]['Attack Count']} attacks)")
        
        if not top_usernames.empty:
            print(f"    - Most targeted username: {top_usernames.iloc[0]['Username']} "
                  f"({top_usernames.iloc[0]['Attempts']} attempts)")
        
        if not service_dist.empty:
            print(f"    - Most targeted service: {service_dist.iloc[0]['Service']} "
                  f"({service_dist.iloc[0]['Attacks']} attacks)")
        
        print("\n[+] Analysis complete! Check the output directory for results.")
        print("=" * 70 + "\n")
        
        return 0
        
    except Exception as e:
        print(f"\n[-] Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
