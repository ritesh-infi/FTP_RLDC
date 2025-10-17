#!/usr/bin/env python3
"""
Change Data Fetching Interval
Dynamically change the data fetching interval without stopping the service.
"""

import json
import sys
import os

def change_interval(minutes: int):
    """Change the data fetching interval."""
    try:
        # Load current configuration
        with open("config.json", 'r') as f:
            config = json.load(f)
        
        # Update interval
        old_interval = config['schedule']['interval_minutes']
        config['schedule']['interval_minutes'] = minutes
        
        # Save configuration
        with open("config.json", 'w') as f:
            json.dump(config, f, indent=4)
        
        print(f"✅ Interval changed from {old_interval} minutes to {minutes} minutes")
        print(f"📝 Configuration saved to config.json")
        print()
        print("⚠️  Note: You need to restart the service for changes to take effect:")
        print("   nssm restart \"GridIndiaAPI-SFTP\"")
        
        return True
        
    except Exception as e:
        print(f"❌ Error changing interval: {e}")
        return False

def show_current_interval():
    """Show current interval setting."""
    try:
        with open("config.json", 'r') as f:
            config = json.load(f)
        
        interval = config['schedule']['interval_minutes']
        enabled = config['schedule']['enabled']
        
        print(f"📊 Current Settings:")
        print(f"   Interval: {interval} minutes")
        print(f"   Enabled: {enabled}")
        
        return interval
        
    except Exception as e:
        print(f"❌ Error reading configuration: {e}")
        return None

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Grid India API Data Fetcher - Interval Manager")
        print("Usage: python change_interval.py [command]")
        print()
        print("Commands:")
        print("  show                    - Show current interval")
        print("  change <minutes>        - Change interval to specified minutes")
        print("  examples                - Show common interval examples")
        print()
        print("Examples:")
        print("  python change_interval.py show")
        print("  python change_interval.py change 60")
        print("  python change_interval.py change 15")
        return
    
    command = sys.argv[1].lower()
    
    if command == "show":
        show_current_interval()
        
    elif command == "change":
        if len(sys.argv) < 3:
            print("❌ Please specify minutes: python change_interval.py change <minutes>")
            return
        
        try:
            minutes = int(sys.argv[2])
            if minutes < 1:
                print("❌ Interval must be at least 1 minute")
                return
            
            change_interval(minutes)
            
        except ValueError:
            print("❌ Please enter a valid number of minutes")
            
    elif command == "examples":
        print("📋 Common Interval Examples:")
        print("   5 minutes  - Very frequent (for testing)")
        print("   15 minutes - High frequency")
        print("   30 minutes - Default (balanced)")
        print("   60 minutes - Hourly")
        print("   120 minutes - Every 2 hours")
        print("   240 minutes - Every 4 hours")
        print("   480 minutes - Every 8 hours")
        print("   1440 minutes - Daily")
        print()
        print("Usage: python change_interval.py change <minutes>")
        
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
