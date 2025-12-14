"""
CLI Argument Parser
"""

import argparse


def create_parser() -> argparse.ArgumentParser:
    """Create and configure argument parser"""
    parser = argparse.ArgumentParser(
        description='IP Intelligence Pro - Advanced IP Analysis Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --ip 8.8.8.8
  %(prog)s --ip 8.8.8.8 --google-check
  %(prog)s --ip 8.8.8.8 --export json
  %(prog)s --file ips.txt --google-check
  %(prog)s --gui
        """
    )
    
    parser.add_argument('--ip', type=str, help='IP address to analyze')
    parser.add_argument('--file', type=str, 
                       help='File containing IP addresses (one per line)')
    parser.add_argument('--google-check', action='store_true',
                       help='Check if IP is suitable for Google account creation')
    parser.add_argument('--export', type=str, choices=['json', 'txt', 'html'],
                       help='Export results to file')
    parser.add_argument('--gui', action='store_true', 
                       help='Launch GUI dashboard')
    parser.add_argument('--verbose', '-v', action='store_true', 
                       help='Verbose output')
    
    return parser