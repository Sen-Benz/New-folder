"""
Honeypot Log Parser Module

This module handles reading and parsing honeypot logs from JSON or CSV files.
It converts raw log data into a pandas DataFrame for analysis.

Educational Purpose: This teaches how SOC analysts load and clean security logs.
"""

import json
import csv
import pandas as pd
from datetime import datetime
from typing import Dict, List, Tuple
import os


def load_json_logs(file_path: str) -> pd.DataFrame:
    """
    Load honeypot logs from a JSON file.
    
    Args:
        file_path (str): Path to the JSON log file
        
    Returns:
        pd.DataFrame: DataFrame containing all log entries
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        json.JSONDecodeError: If JSON is malformed
    """
    try:
        print(f"[*] Loading JSON logs from {file_path}...")
        
        # Read the JSON file
        with open(file_path, 'r', encoding='utf-8') as f:
            logs = json.load(f)
        
        # Ensure logs is a list (in case it's a single dict)
        if isinstance(logs, dict):
            logs = [logs]
        
        # Convert to DataFrame
        df = pd.DataFrame(logs)
        print(f"[+] Successfully loaded {len(df)} log entries from JSON")
        return df
        
    except FileNotFoundError:
        print(f"[-] Error: File not found - {file_path}")
        raise
    except json.JSONDecodeError as e:
        print(f"[-] Error: Invalid JSON format - {e}")
        raise


def load_csv_logs(file_path: str) -> pd.DataFrame:
    """
    Load honeypot logs from a CSV file.
    
    Args:
        file_path (str): Path to the CSV log file
        
    Returns:
        pd.DataFrame: DataFrame containing all log entries
        
    Raises:
        FileNotFoundError: If the file doesn't exist
    """
    try:
        print(f"[*] Loading CSV logs from {file_path}...")
        
        # Read the CSV file
        df = pd.read_csv(file_path)
        
        print(f"[+] Successfully loaded {len(df)} log entries from CSV")
        return df
        
    except FileNotFoundError:
        print(f"[-] Error: File not found - {file_path}")
        raise
    except Exception as e:
        print(f"[-] Error reading CSV: {e}")
        raise


def load_logs(file_path: str) -> pd.DataFrame:
    """
    Automatically detect file format and load logs.
    
    Args:
        file_path (str): Path to log file (JSON or CSV)
        
    Returns:
        pd.DataFrame: DataFrame containing log entries
    """
    if not os.path.exists(file_path):
        print(f"[-] Error: File not found - {file_path}")
        raise FileNotFoundError(f"Log file not found: {file_path}")
    
    # Determine file type by extension
    if file_path.lower().endswith('.json'):
        return load_json_logs(file_path)
    elif file_path.lower().endswith('.csv'):
        return load_csv_logs(file_path)
    else:
        print(f"[-] Error: Unsupported file format. Use .json or .csv")
        raise ValueError("Unsupported file format")


def clean_logs(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize log data for analysis.
    
    This includes:
    - Converting timestamp strings to datetime objects
    - Removing duplicate entries
    - Handling missing values
    - Standardizing column names to lowercase
    
    Args:
        df (pd.DataFrame): Raw log DataFrame
        
    Returns:
        pd.DataFrame: Cleaned DataFrame
    """
    print("[*] Cleaning log data...")
    
    # Copy to avoid modifying original
    df_clean = df.copy()
    
    # Standardize column names to lowercase
    df_clean.columns = df_clean.columns.str.lower()
    
    # Display initial info
    print(f"    - Original entries: {len(df_clean)}")
    print(f"    - Columns: {', '.join(df_clean.columns.tolist())}")
    
    # Remove duplicate rows
    initial_count = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    duplicates_removed = initial_count - len(df_clean)
    if duplicates_removed > 0:
        print(f"    - Removed {duplicates_removed} duplicate entries")
    
    # Convert timestamp column if present
    timestamp_cols = ['timestamp', 'time', 'datetime', 'date']
    for col in timestamp_cols:
        if col in df_clean.columns:
            try:
                df_clean[col] = pd.to_datetime(df_clean[col])
                print(f"    - Converted '{col}' to datetime format")
                break
            except:
                pass
    
    # Check for missing values
    missing_count = df_clean.isnull().sum().sum()
    if missing_count > 0:
        print(f"    - Found {missing_count} missing values")
        # Fill missing string columns with 'UNKNOWN'
        for col in df_clean.columns:
            if df_clean[col].dtype == 'object':
                df_clean[col].fillna('UNKNOWN', inplace=True)
    
    print(f"[+] Cleaning complete. Final entries: {len(df_clean)}")
    return df_clean


def get_log_summary(df: pd.DataFrame) -> Dict:
    """
    Generate a summary of the log data.
    
    Args:
        df (pd.DataFrame): Cleaned log DataFrame
        
    Returns:
        Dict: Summary statistics
    """
    summary = {
        'total_entries': len(df),
        'columns': df.columns.tolist(),
        'date_range': None,
        'missing_values': df.isnull().sum().to_dict()
    }
    
    # Add date range if timestamp column exists
    timestamp_cols = ['timestamp', 'time', 'datetime', 'date']
    for col in timestamp_cols:
        if col in df.columns:
            try:
                summary['date_range'] = {
                    'start': str(df[col].min()),
                    'end': str(df[col].max())
                }
                break
            except:
                pass
    
    return summary
