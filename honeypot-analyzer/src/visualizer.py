"""
Honeypot Log Visualizer Module

This module creates charts and visualizations for honeypot analysis.
Helps SOC analysts quickly understand attack patterns visually.

Supported visualizations:
- Bar charts for top IPs, usernames, passwords
- Line charts for time-series attack patterns
- Summary tables
"""

import matplotlib.pyplot as plt
import pandas as pd
from typing import Optional
import os


class HoneypotVisualizer:
    """Create visualizations for honeypot analysis."""
    
    def __init__(self, output_dir: str = './output'):
        """
        Initialize the visualizer.
        
        Args:
            output_dir (str): Directory to save output images
        """
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Set style for better-looking charts
        plt.style.use('seaborn-v0_8-darkgrid')
        
        print(f"[*] Visualizer initialized. Output directory: {output_dir}")
    
    def plot_top_attacking_ips(self, df: pd.DataFrame, title: str = "Top Attacking IP Addresses",
                               limit: int = 10, filename: str = "top_ips.png") -> str:
        """
        Create a bar chart of top attacking IPs.
        
        Args:
            df (pd.DataFrame): DataFrame with 'IP Address' and 'Attack Count' columns
            title (str): Chart title
            limit (int): Number of IPs to display
            filename (str): Output filename
            
        Returns:
            str: Path to saved image
        """
        print(f"[*] Creating bar chart for top {limit} attacking IPs...")
        
        if df.empty:
            print("[-] No data to visualize")
            return ""
        
        # Limit data
        df_plot = df.head(limit)
        
        # Create figure and axis
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Create bar chart
        bars = ax.bar(range(len(df_plot)), df_plot['Attack Count'], color='#ff6b6b', edgecolor='black')
        
        # Customize chart
        ax.set_xticks(range(len(df_plot)))
        ax.set_xticklabels(df_plot['IP Address'], rotation=45, ha='right')
        ax.set_ylabel('Number of Attacks', fontsize=12, fontweight='bold')
        ax.set_xlabel('IP Address', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels on bars
        for i, (bar, value) in enumerate(zip(bars, df_plot['Attack Count'])):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(value)}',
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        # Add grid
        ax.grid(axis='y', alpha=0.3)
        ax.set_axisbelow(True)
        
        # Tight layout to prevent label cutoff
        plt.tight_layout()
        
        # Save figure
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"[+] Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_top_usernames(self, df: pd.DataFrame, title: str = "Top Targeted Usernames",
                           limit: int = 10, filename: str = "top_usernames.png") -> str:
        """
        Create a bar chart of top targeted usernames.
        
        Args:
            df (pd.DataFrame): DataFrame with 'Username' and 'Attempts' columns
            title (str): Chart title
            limit (int): Number of usernames to display
            filename (str): Output filename
            
        Returns:
            str: Path to saved image
        """
        print(f"[*] Creating bar chart for top {limit} usernames...")
        
        if df.empty:
            print("[-] No data to visualize")
            return ""
        
        df_plot = df.head(limit)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        bars = ax.bar(range(len(df_plot)), df_plot['Attempts'], color='#4ecdc4', edgecolor='black')
        
        ax.set_xticks(range(len(df_plot)))
        ax.set_xticklabels(df_plot['Username'], rotation=45, ha='right')
        ax.set_ylabel('Number of Attempts', fontsize=12, fontweight='bold')
        ax.set_xlabel('Username', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        for bar, value in zip(bars, df_plot['Attempts']):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(value)}',
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.grid(axis='y', alpha=0.3)
        ax.set_axisbelow(True)
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"[+] Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_attacks_by_time(self, df: pd.DataFrame, title: str = "Attack Frequency by Hour",
                             filename: str = "attacks_by_time.png") -> str:
        """
        Create a line chart showing attack frequency over time.
        
        Args:
            df (pd.DataFrame): DataFrame with 'Hour' and 'Attacks' columns
            title (str): Chart title
            filename (str): Output filename
            
        Returns:
            str: Path to saved image
        """
        print(f"[*] Creating line chart for attack frequency by time...")
        
        if df.empty:
            print("[-] No data to visualize")
            return ""
        
        fig, ax = plt.subplots(figsize=(14, 6))
        
        # Sort by hour
        df_plot = df.sort_values('Hour')
        
        # Create line chart
        ax.plot(df_plot['Hour'], df_plot['Attacks'], marker='o', linewidth=2,
               markersize=8, color='#ff6b6b', label='Attacks')
        
        # Fill area under the line
        ax.fill_between(df_plot['Hour'], df_plot['Attacks'], alpha=0.3, color='#ff6b6b')
        
        # Customize chart
        ax.set_xlabel('Hour of Day (UTC)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Number of Attacks', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(range(0, 24, 2))
        ax.grid(True, alpha=0.3)
        
        # Add value labels on points
        for x, y in zip(df_plot['Hour'], df_plot['Attacks']):
            ax.text(x, y, f'{int(y)}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"[+] Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_service_distribution(self, df: pd.DataFrame, 
                                  title: str = "Attack Distribution by Service",
                                  filename: str = "service_distribution.png") -> str:
        """
        Create a pie chart showing attack distribution by service.
        
        Args:
            df (pd.DataFrame): DataFrame with 'Service' and 'Attacks' columns
            title (str): Chart title
            filename (str): Output filename
            
        Returns:
            str: Path to saved image
        """
        print(f"[*] Creating pie chart for attack distribution by service...")
        
        if df.empty:
            print("[-] No data to visualize")
            return ""
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create pie chart
        colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#f7b731', '#5f27cd']
        wedges, texts, autotexts = ax.pie(df['Attacks'], labels=df['Service'],
                                           autopct='%1.1f%%', startangle=90,
                                           colors=colors[:len(df)], textprops={'fontsize': 11})
        
        # Customize text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"[+] Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def create_summary_report(self, analysis_data: dict, 
                             filename: str = "summary_report.txt") -> str:
        """
        Create a text summary report of the analysis.
        
        Args:
            analysis_data (dict): Analysis results dictionary
            filename (str): Output filename
            
        Returns:
            str: Path to saved file
        """
        print(f"[*] Creating summary report...")
        
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("HONEYPOT LOG ANALYSIS REPORT\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"Analysis Time: {analysis_data.get('analysis_time', 'N/A')}\n")
            f.write(f"Total Logs Analyzed: {analysis_data.get('total_logs_analyzed', 0)}\n\n")
            
            # Write key findings
            results = analysis_data.get('results', {})
            
            if 'total_attacks' in results:
                f.write(f"Total Attack Attempts: {results['total_attacks']}\n\n")
            
            if 'top_attacking_ips' in results and not results['top_attacking_ips'].empty:
                f.write("-" * 70 + "\n")
                f.write("TOP 10 ATTACKING IP ADDRESSES\n")
                f.write("-" * 70 + "\n")
                f.write(results['top_attacking_ips'].to_string(index=False))
                f.write("\n\n")
            
            if 'top_usernames' in results and not results['top_usernames'].empty:
                f.write("-" * 70 + "\n")
                f.write("TOP 10 TARGETED USERNAMES\n")
                f.write("-" * 70 + "\n")
                f.write(results['top_usernames'].to_string(index=False))
                f.write("\n\n")
            
            if 'attacks_by_service' in results and not results['attacks_by_service'].empty:
                f.write("-" * 70 + "\n")
                f.write("ATTACK DISTRIBUTION BY SERVICE\n")
                f.write("-" * 70 + "\n")
                f.write(results['attacks_by_service'].to_string(index=False))
                f.write("\n\n")
            
            if 'brute_force' in results and not results['brute_force'].empty:
                f.write("-" * 70 + "\n")
                f.write("SUSPICIOUS BRUTE-FORCE ACTIVITY\n")
                f.write("-" * 70 + "\n")
                f.write(results['brute_force'].to_string(index=False))
                f.write("\n\n")
            
            f.write("=" * 70 + "\n")
            f.write("END OF REPORT\n")
            f.write("=" * 70 + "\n")
        
        print(f"[+] Saved: {filepath}")
        return filepath
