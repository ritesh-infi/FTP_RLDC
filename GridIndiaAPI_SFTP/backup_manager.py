#!/usr/bin/env python3
"""
Grid India API Data Backup Manager
Manages 4-day data backup and cleanup.
"""

import os
import shutil
import json
from datetime import datetime, timedelta
import glob

class BackupManager:
    def __init__(self, backup_dir: str = "data_backup", retention_days: int = 4):
        """Initialize backup manager."""
        self.backup_dir = backup_dir
        self.retention_days = retention_days
        self.setup_backup_directory()
    
    def setup_backup_directory(self):
        """Create backup directory if it doesn't exist."""
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)
            print(f"✅ Created backup directory: {self.backup_dir}")
    
    def backup_current_data(self):
        """Backup current JSON files to backup directory."""
        try:
            # Find all JSON files in current directory
            json_files = glob.glob("*.json")
            
            if not json_files:
                print("ℹ️  No JSON files found to backup")
                return 0
            
            backed_up = 0
            for json_file in json_files:
                if os.path.exists(json_file):
                    # Create timestamped backup filename
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    backup_filename = f"{timestamp}_{json_file}"
                    backup_path = os.path.join(self.backup_dir, backup_filename)
                    
                    # Copy file to backup directory
                    shutil.copy2(json_file, backup_path)
                    backed_up += 1
                    print(f"✅ Backed up: {json_file} -> {backup_filename}")
            
            print(f"📁 Total files backed up: {backed_up}")
            return backed_up
            
        except Exception as e:
            print(f"❌ Error backing up files: {e}")
            return 0
    
    def cleanup_old_backups(self):
        """Remove backup files older than retention period."""
        try:
            cutoff_date = datetime.now() - timedelta(days=self.retention_days)
            removed_count = 0
            
            # Get all backup files
            backup_files = glob.glob(os.path.join(self.backup_dir, "*.json"))
            
            for backup_file in backup_files:
                try:
                    # Get file modification time
                    file_time = datetime.fromtimestamp(os.path.getmtime(backup_file))
                    
                    if file_time < cutoff_date:
                        os.remove(backup_file)
                        removed_count += 1
                        print(f"🗑️  Removed old backup: {os.path.basename(backup_file)}")
                        
                except Exception as e:
                    print(f"⚠️  Error processing {backup_file}: {e}")
            
            print(f"🧹 Cleaned up {removed_count} old backup files")
            return removed_count
            
        except Exception as e:
            print(f"❌ Error cleaning up old backups: {e}")
            return 0
    
    def get_backup_stats(self):
        """Get backup directory statistics."""
        try:
            backup_files = glob.glob(os.path.join(self.backup_dir, "*.json"))
            total_size = 0
            
            for backup_file in backup_files:
                total_size += os.path.getsize(backup_file)
            
            return {
                'file_count': len(backup_files),
                'total_size_mb': round(total_size / (1024 * 1024), 2),
                'oldest_file': min([os.path.getmtime(f) for f in backup_files]) if backup_files else None,
                'newest_file': max([os.path.getmtime(f) for f in backup_files]) if backup_files else None
            }
            
        except Exception as e:
            print(f"❌ Error getting backup stats: {e}")
            return None
    
    def run_backup_cycle(self):
        """Run complete backup cycle."""
        print("=" * 50)
        print("Grid India API Data Backup Manager")
        print("=" * 50)
        print(f"📅 Backup started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📁 Backup directory: {self.backup_dir}")
        print(f"⏰ Retention period: {self.retention_days} days")
        print()
        
        # Backup current data
        print("🔄 Backing up current data...")
        backed_up = self.backup_current_data()
        
        # Cleanup old backups
        print("\n🧹 Cleaning up old backups...")
        removed = self.cleanup_old_backups()
        
        # Show statistics
        print("\n📊 Backup Statistics:")
        stats = self.get_backup_stats()
        if stats:
            print(f"   📁 Total backup files: {stats['file_count']}")
            print(f"   💾 Total size: {stats['total_size_mb']} MB")
            if stats['oldest_file']:
                oldest = datetime.fromtimestamp(stats['oldest_file'])
                print(f"   📅 Oldest backup: {oldest.strftime('%Y-%m-%d %H:%M:%S')}")
            if stats['newest_file']:
                newest = datetime.fromtimestamp(stats['newest_file'])
                print(f"   📅 Newest backup: {newest.strftime('%Y-%m-%d %H:%M:%S')}")
        
        print(f"\n✅ Backup cycle completed!")
        print(f"   📥 Files backed up: {backed_up}")
        print(f"   🗑️  Files removed: {removed}")
        
        return backed_up, removed

def main():
    """Main backup function."""
    import sys
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "stats":
            # Show backup statistics
            manager = BackupManager()
            stats = manager.get_backup_stats()
            if stats:
                print("📊 Backup Statistics:")
                print(f"   📁 Total backup files: {stats['file_count']}")
                print(f"   💾 Total size: {stats['total_size_mb']} MB")
                if stats['oldest_file']:
                    oldest = datetime.fromtimestamp(stats['oldest_file'])
                    print(f"   📅 Oldest backup: {oldest.strftime('%Y-%m-%d %H:%M:%S')}")
                if stats['newest_file']:
                    newest = datetime.fromtimestamp(stats['newest_file'])
                    print(f"   📅 Newest backup: {newest.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print("❌ No backup statistics available")
        elif sys.argv[1] == "cleanup":
            # Cleanup only
            manager = BackupManager()
            removed = manager.cleanup_old_backups()
            print(f"🧹 Cleaned up {removed} old backup files")
        else:
            print("Usage: python backup_manager.py [stats|cleanup]")
    else:
        # Run full backup cycle
        manager = BackupManager()
        manager.run_backup_cycle()

if __name__ == "__main__":
    main()
