"""
Helper functions
"""

from datetime import datetime
import re


def format_timestamp(ts: str = None) -> str:
    """Format timestamp for display"""
    if ts:
        dt = datetime.fromisoformat(ts)
    else:
        dt = datetime.now()
    
    return dt.strftime('%Y-%m-%d %H:%M:%S')


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe file operations"""
    # Remove invalid characters
    filename = re.sub(r'[^\w\s-]', '', filename)
    # Replace spaces with underscores
    filename = re.sub(r'[\s]+', '_', filename)
    return filename.lower()


def parse_ip_file(filepath: str) -> list:
    """Parse IP addresses from file"""
    with open(filepath, 'r') as f:
        ips = [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return ips