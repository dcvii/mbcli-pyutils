#!/usr/bin/env python3
import os
import sys
import time
import datetime
import argparse

def get_file_stats(filename):
    """
    Retrieve and return file statistics using os.stat()
    """
    try:
        # Get file stats
        stats = os.stat(filename)
        return stats
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied for file '{filename}'.")
        sys.exit(1)
    except Exception as e:
        print(f"Error retrieving file stats: {e}")
        sys.exit(1)

def format_time(timestamp):
    """
    Convert a timestamp to a human-readable format
    """
    return datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def format_size(size_in_bytes):
    """
    Convert size in bytes to a human-readable format
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_in_bytes < 1024 or unit == 'TB':
            return f"{size_in_bytes:.2f} {unit}"
        size_in_bytes /= 1024

def format_permissions(mode):
    """
    Convert file mode to readable permissions string (like 'rwxr-xr-x')
    """
    perm_string = ""
    permissions = [
        (mode & 0o400, 'r'), (mode & 0o200, 'w'), (mode & 0o100, 'x'),
        (mode & 0o040, 'r'), (mode & 0o020, 'w'), (mode & 0o010, 'x'),
        (mode & 0o004, 'r'), (mode & 0o002, 'w'), (mode & 0o001, 'x')
    ]
    
    for perm, char in permissions:
        perm_string += char if perm else '-'
    
    return perm_string

def display_stats(filename, stats):
    """
    Display file statistics in a readable format
    """
    print(f"File Statistics for: {filename}")
    print("-" * 50)
    print(f"Size:                {format_size(stats.st_size)} ({stats.st_size} bytes)")
    print(f"Permissions:         {format_permissions(stats.st_mode)} (Mode: {oct(stats.st_mode)})")
    print(f"Owner ID:            {stats.st_uid}")
    print(f"Group ID:            {stats.st_gid}")
    print(f"Device:              {stats.st_dev}")
    print(f"Inode:               {stats.st_ino}")
    print(f"Number of Links:     {stats.st_nlink}")
    print(f"Last access time:    {format_time(stats.st_atime)}")
    print(f"Last modified time:  {format_time(stats.st_mtime)}")
    print(f"Last status change:  {format_time(stats.st_ctime)}")

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Display file statistics')
    parser.add_argument('filename', help='Name of the file to get statistics for')
    args = parser.parse_args()
    
    # Get and display stats
    stats = get_file_stats(args.filename)
    display_stats(args.filename, stats)

if __name__ == "__main__":
    main()

