"""
Honeypot Log Analyzer Module

This module performs security analysis on honeypot logs, identifying:
- Top attacking IPs
- Most common usernames/passwords
- Attack frequency patterns
- Suspicious brute-force behavior

Educational Purpose: This teaches SOC analysts how to extract insights from security logs.
"""

import pandas as pd
from datetime import datetime
from typing import Dict, List, Tuple
from collections import Counter


class HoneypotAnalyzer:
    """Main analyzer class for processing honeypot logs."""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize the analyzer with log data.
        
        Args:
            df (pd.DataFrame): Cleaned honeypot log DataFrame
        """
        self.df = df
        self.analysis_results = {}
        print("[*] Analyzer initialized with {} log entries".format(len(df)))
    
    def get_total_attacks(self) -> int:
        """
        Get total number of attack attempts.
        
        Returns:
            int: Total attack count
        """
        total = len(self.df)
        self.analysis_results['total_attacks'] = total
        print(f"[+] Total attack attempts: {total}")
        return total
    
    def get_top_attacking_ips(self, limit: int = 10) -> pd.DataFrame:
        """
        Identify the most active attacking IP addresses.
        
        This is crucial for SOC analysts to identify threat actors and determine
        which IPs to block or investigate further.
        
        Args:
            limit (int): Number of top IPs to return
            
        Returns:
            pd.DataFrame: Top IP addresses with attack counts
        """
        print(f"\n[*] Analyzing top {limit} attacking IP addresses...")
        
        # Check if 'ip' or 'source_ip' column exists
        ip_col = None
        for col in ['ip', 'source_ip', 'attacker_ip', 'src_ip']:
            if col in self.df.columns:
                ip_col = col
                break
        
        if ip_col is None:
            print("[-] Warning: No IP column found")
            return pd.DataFrame()
        
        # Count attacks per IP
        ip_counts = self.df[ip_col].value_counts().head(limit)
        
        # Convert to DataFrame for better display
        top_ips = pd.DataFrame({
            'IP Address': ip_counts.index,
            'Attack Count': ip_counts.values,
            'Percentage': (ip_counts.values / len(self.df) * 100).round(2)
        })
        
        self.analysis_results['top_attacking_ips'] = top_ips
        
        print("[+] Top attacking IPs identified:")
        for idx, row in top_ips.iterrows():
            print(f"    {idx+1}. {row['IP Address']}: {row['Attack Count']} attacks ({row['Percentage']}%)")
        
        return top_ips
    
    def get_top_usernames(self, limit: int = 10) -> pd.DataFrame:
        """
        Identify the most commonly targeted usernames.
        
        This helps identify which accounts are targets of brute-force attacks.
        
        Args:
            limit (int): Number of top usernames to return
            
        Returns:
            pd.DataFrame: Top usernames with attempt counts
        """
        print(f"\n[*] Analyzing top {limit} targeted usernames...")
        
        # Find username column
        username_col = None
        for col in ['username', 'user', 'login', 'account']:
            if col in self.df.columns:
                username_col = col
                break
        
        if username_col is None:
            print("[-] Warning: No username column found")
            return pd.DataFrame()
        
        # Count attempts per username
        username_counts = self.df[username_col].value_counts().head(limit)
        
        top_usernames = pd.DataFrame({
            'Username': username_counts.index,
            'Attempts': username_counts.values,
            'Percentage': (username_counts.values / len(self.df) * 100).round(2)
        })
        
        self.analysis_results['top_usernames'] = top_usernames
        
        print("[+] Most targeted usernames:")
        for idx, row in top_usernames.iterrows():
            print(f"    {idx+1}. {row['Username']}: {row['Attempts']} attempts ({row['Percentage']}%)")
        
        return top_usernames
    
    def get_top_passwords(self, limit: int = 10) -> pd.DataFrame:
        """
        Identify the most commonly used passwords in attacks.
        
        Args:
            limit (int): Number of top passwords to return
            
        Returns:
            pd.DataFrame: Top passwords with attempt counts
        """
        print(f"\n[*] Analyzing top {limit} passwords used...")
        
        # Find password column
        password_col = None
        for col in ['password', 'passwd', 'pass', 'pwd']:
            if col in self.df.columns:
                password_col = col
                break
        
        if password_col is None:
            print("[-] Warning: No password column found")
            return pd.DataFrame()
        
        # Count attempts per password
        password_counts = self.df[password_col].value_counts().head(limit)
        
        top_passwords = pd.DataFrame({
            'Password': password_counts.index,
            'Attempts': password_counts.values,
            'Percentage': (password_counts.values / len(self.df) * 100).round(2)
        })
        
        self.analysis_results['top_passwords'] = top_passwords
        
        print("[+] Most commonly used passwords:")
        for idx, row in top_passwords.iterrows():
            # Show masked password for security
            masked_pwd = '*' * len(row['Password']) if len(row['Password']) > 0 else 'empty'
            print(f"    {idx+1}. {masked_pwd}: {row['Attempts']} attempts ({row['Percentage']}%)")
        
        return top_passwords
    
    def get_attacks_by_service(self) -> pd.DataFrame:
        """
        Get attack distribution by service type.
        
        Args:
            Returns:
            pd.DataFrame: Attacks grouped by service
        """
        print(f"\n[*] Analyzing attacks by service...")
        
        # Find service column
        service_col = None
        for col in ['service', 'protocol', 'target_service', 'type']:
            if col in self.df.columns:
                service_col = col
                break
        
        if service_col is None:
            print("[-] Warning: No service column found")
            return pd.DataFrame()
        
        # Count by service
        service_counts = self.df[service_col].value_counts()
        
        service_dist = pd.DataFrame({
            'Service': service_counts.index,
            'Attacks': service_counts.values,
            'Percentage': (service_counts.values / len(self.df) * 100).round(2)
        })
        
        self.analysis_results['attacks_by_service'] = service_dist
        
        print("[+] Attack distribution by service:")
        for idx, row in service_dist.iterrows():
            print(f"    {row['Service']}: {row['Attacks']} attacks ({row['Percentage']}%)")
        
        return service_dist
    
    def get_attacks_by_time(self) -> pd.DataFrame:
        """
        Get attack frequency by hour/day.
        
        This helps identify attack patterns and peak times.
        
        Returns:
            pd.DataFrame: Attacks grouped by time
        """
        print(f"\n[*] Analyzing attacks by time...")
        
        # Find timestamp column
        timestamp_col = None
        for col in ['timestamp', 'time', 'datetime', 'date']:
            if col in self.df.columns:
                timestamp_col = col
                break
        
        if timestamp_col is None:
            print("[-] Warning: No timestamp column found")
            return pd.DataFrame()
        
        # Ensure column is datetime
        if not pd.api.types.is_datetime64_any_dtype(self.df[timestamp_col]):
            try:
                df_temp = self.df.copy()
                df_temp[timestamp_col] = pd.to_datetime(df_temp[timestamp_col])
            except:
                print("[-] Could not convert timestamp to datetime")
                return pd.DataFrame()
        else:
            df_temp = self.df.copy()
        
        # Extract hour
        df_temp['hour'] = df_temp[timestamp_col].dt.hour
        
        # Count by hour
        hourly_counts = df_temp['hour'].value_counts().sort_index()
        
        time_dist = pd.DataFrame({
            'Hour': hourly_counts.index,
            'Attacks': hourly_counts.values
        })
        
        self.analysis_results['attacks_by_time'] = time_dist
        
        print("[+] Attack distribution by hour (UTC):")
        for idx, row in time_dist.iterrows():
            print(f"    Hour {int(row['Hour']):02d}:00 - {int(row['Attacks'])} attacks")
        
        return time_dist
    
    def detect_brute_force(self, ip_threshold: int = 5, 
                          username_threshold: int = 10) -> pd.DataFrame:
        """
        Detect suspicious brute-force attack patterns.
        
        Identifies:
        - IPs with multiple failed login attempts
        - Single IPs attacking multiple usernames
        - High-frequency password attempts
        
        Args:
            ip_threshold (int): Minimum attempts from one IP to flag
            username_threshold (int): Minimum attempts per username to flag
            
        Returns:
            pd.DataFrame: Suspicious activity records
        """
        print(f"\n[*] Detecting brute-force patterns...")
        print(f"    - IP threshold: {ip_threshold} attempts")
        print(f"    - Username threshold: {username_threshold} attempts")
        
        suspicious_activity = []
        
        # Check for IP thresholds
        ip_col = None
        for col in ['ip', 'source_ip', 'attacker_ip', 'src_ip']:
            if col in self.df.columns:
                ip_col = col
                break
        
        if ip_col:
            ip_counts = self.df[ip_col].value_counts()
            suspicious_ips = ip_counts[ip_counts >= ip_threshold]
            
            for ip, count in suspicious_ips.items():
                suspicious_activity.append({
                    'Type': 'High IP Activity',
                    'Target': ip,
                    'Count': count,
                    'Risk': 'High' if count > ip_threshold * 2 else 'Medium'
                })
        
        # Check for username targeting
        username_col = None
        for col in ['username', 'user', 'login', 'account']:
            if col in self.df.columns:
                username_col = col
                break
        
        if username_col:
            username_counts = self.df[username_col].value_counts()
            suspicious_usernames = username_counts[username_counts >= username_threshold]
            
            for username, count in suspicious_usernames.items():
                suspicious_activity.append({
                    'Type': 'Targeted Username',
                    'Target': username,
                    'Count': count,
                    'Risk': 'High' if count > username_threshold * 2 else 'Medium'
                })
        
        # Convert to DataFrame
        if suspicious_activity:
            brute_force_df = pd.DataFrame(suspicious_activity)
            self.analysis_results['brute_force'] = brute_force_df
            
            print(f"[!] Detected {len(brute_force_df)} suspicious patterns:")
            for idx, row in brute_force_df.iterrows():
                print(f"    [{row['Risk']}] {row['Type']}: {row['Target']} ({row['Count']} attempts)")
            
            return brute_force_df
        else:
            print("[+] No significant brute-force patterns detected")
            return pd.DataFrame()
    
    def get_analysis_summary(self) -> Dict:
        """
        Get a summary of all analysis results.
        
        Returns:
            Dict: Summary of findings
        """
        summary = {
            'analysis_time': datetime.now().isoformat(),
            'total_logs_analyzed': len(self.df),
            'results': self.analysis_results
        }
        
        return summary
