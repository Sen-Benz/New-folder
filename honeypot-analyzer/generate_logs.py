"""
Honeypot Log Generator - Create Sample Logs for Testing

This script generates realistic honeypot logs for testing the analyzer.
Use this to create various attack scenarios.

Usage:
    python generate_logs.py > logs/test_logs.json

Educational Purpose:
    Shows how honeypot systems generate log data
"""

import json
from datetime import datetime, timedelta
import random

# Common usernames attackers use
USERNAMES = ['admin', 'root', 'user', 'test', 'guest', 'operator', 'support', 
             'administrator', 'manager', 'oracle', 'postgres', 'mysql']

# Common passwords attackers use (from public dictionaries)
PASSWORDS = ['password', 'password123', '123456', 'admin', 'admin123', 'root',
             'welcome', 'letmein', 'qwerty', 'abc123', 'password1', 'welcome123',
             'default', 'test', 'test123', 'user', 'user123']

# Attacker IP addresses (using private range for safety)
ATTACKER_IPS = [
    '192.168.1.100', '192.168.1.101', '192.168.1.102',
    '192.168.1.103', '192.168.1.104', '192.168.1.105'
]

# Target services
SERVICES = ['SSH', 'Web', 'FTP', 'Telnet', 'Database']

# Ports for each service
SERVICE_PORTS = {
    'SSH': 22,
    'Web': 80,
    'FTP': 21,
    'Telnet': 23,
    'Database': 3306
}


def generate_realistic_logs(num_logs=100, start_date=None):
    """
    Generate realistic honeypot logs.
    
    Args:
        num_logs (int): Number of log entries to generate
        start_date (datetime): Starting date for logs (default: now)
        
    Returns:
        list: List of log dictionaries
    """
    
    if start_date is None:
        start_date = datetime.utcnow() - timedelta(hours=24)
    
    logs = []
    current_date = start_date
    
    for i in range(num_logs):
        # Random attacker
        attacker_ip = random.choice(ATTACKER_IPS)
        
        # Some IPs attack more frequently (simulates persistent attackers)
        if random.random() < 0.6:  # 60% chance from top 2 attackers
            attacker_ip = random.choice(ATTACKER_IPS[:2])
        
        # Random target
        username = random.choice(USERNAMES)
        password = random.choice(PASSWORDS)
        service = random.choice(SERVICES)
        port = SERVICE_PORTS[service]
        
        log_entry = {
            'timestamp': current_date.isoformat() + 'Z',
            'ip': attacker_ip,
            'source_ip': attacker_ip,
            'username': username,
            'password': password,
            'service': service,
            'port': port,
            'result': 'failed'  # All honeypot attempts fail
        }
        
        logs.append(log_entry)
        
        # Increment time by 5-15 minutes
        current_date += timedelta(minutes=random.randint(5, 15))
    
    return logs


def generate_brute_force_scenario(target_username='admin', attacker_ip='192.168.1.200'):
    """
    Generate a realistic brute-force attack scenario.
    
    Args:
        target_username (str): Username being attacked
        attacker_ip (str): Attacker's IP address
        
    Returns:
        list: List of log entries representing brute-force attack
    """
    
    logs = []
    start_time = datetime.utcnow()
    
    # Generate 20 rapid-fire attempts from same IP
    for i, password in enumerate(PASSWORDS[:20]):
        log_entry = {
            'timestamp': (start_time + timedelta(seconds=i*3)).isoformat() + 'Z',
            'ip': attacker_ip,
            'source_ip': attacker_ip,
            'username': target_username,
            'password': password,
            'service': 'SSH',
            'port': 22,
            'result': 'failed'
        }
        logs.append(log_entry)
    
    return logs


def generate_distributed_attack_scenario(num_attackers=5, num_attempts=50):
    """
    Generate a distributed attack from multiple IPs.
    
    Args:
        num_attackers (int): Number of different attacker IPs
        num_attempts (int): Total attack attempts
        
    Returns:
        list: List of log entries representing distributed attack
    """
    
    logs = []
    start_time = datetime.utcnow()
    
    for i in range(num_attempts):
        attacker_ip = f"192.168.1.{150 + (i % num_attackers)}"
        
        log_entry = {
            'timestamp': (start_time + timedelta(seconds=i*2)).isoformat() + 'Z',
            'ip': attacker_ip,
            'source_ip': attacker_ip,
            'username': random.choice(USERNAMES),
            'password': random.choice(PASSWORDS),
            'service': random.choice(SERVICES),
            'port': random.choice(list(SERVICE_PORTS.values())),
            'result': 'failed'
        }
        logs.append(log_entry)
    
    return logs


def generate_mixed_scenario():
    """
    Generate a realistic mixed attack scenario with multiple patterns.
    
    Returns:
        list: Combined log entries
    """
    
    logs = []
    
    # Add random background noise (50 logs)
    logs.extend(generate_realistic_logs(num_logs=50))
    
    # Add brute-force attack (20 logs)
    logs.extend(generate_brute_force_scenario(
        target_username='admin',
        attacker_ip='192.168.1.200'
    ))
    
    # Add distributed attack (30 logs)
    logs.extend(generate_distributed_attack_scenario(
        num_attackers=5,
        num_attempts=30
    ))
    
    # Sort by timestamp
    logs.sort(key=lambda x: x['timestamp'])
    
    return logs


if __name__ == '__main__':
    """
    Example: Generate logs and print as JSON
    """
    
    print("=" * 70)
    print("HONEYPOT LOG GENERATOR")
    print("=" * 70)
    
    # Choose which scenario to generate
    scenario = 'mixed'  # Options: 'realistic', 'brute_force', 'distributed', 'mixed'
    
    print(f"\nGenerating {scenario} scenario logs...\n")
    
    if scenario == 'realistic':
        logs = generate_realistic_logs(num_logs=100)
    elif scenario == 'brute_force':
        logs = generate_brute_force_scenario()
    elif scenario == 'distributed':
        logs = generate_distributed_attack_scenario(num_attackers=5, num_attempts=50)
    elif scenario == 'mixed':
        logs = generate_mixed_scenario()
    else:
        logs = generate_realistic_logs()
    
    # Output as JSON
    print(json.dumps(logs, indent=2))
    
    print("\n" + "=" * 70)
    print(f"Generated {len(logs)} log entries")
    print("=" * 70)
    print("\nTo save to file:")
    print(f"  python generate_logs.py > logs/test_{scenario}_logs.json")
    print("\nTo analyze generated logs:")
    print(f"  python analyze.py logs/test_{scenario}_logs.json")
    print("=" * 70 + "\n")


# Usage examples as comments:
"""
Example 1: Generate realistic logs with 100 entries
    logs = generate_realistic_logs(num_logs=100)

Example 2: Generate brute-force attack pattern
    logs = generate_brute_force_scenario(target_username='admin')

Example 3: Generate distributed attack from 5 IPs
    logs = generate_distributed_attack_scenario(num_attackers=5)

Example 4: Generate mixed scenario
    logs = generate_mixed_scenario()

Example 5: Convert to JSON and save
    logs = generate_realistic_logs(100)
    with open('logs/generated_logs.json', 'w') as f:
        json.dump(logs, f, indent=2)
"""
