#!/usr/bin/env python3
"""
IP Intelligence Pro - Main Entry Point
Professional IP analysis tool for security and OSINT
"""

import sys
import argparse
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from cli.cli_app import CLIApp
from gui.dashboard import GUIApp
from utils.logger import setup_logger

logger = setup_logger(__name__)


def main():
    """Main entry point for the application"""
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
    parser.add_argument('--file', type=str, help='File containing IP addresses (one per line)')
    parser.add_argument('--google-check', action='store_true', 
                       help='Check if IP is suitable for Google account creation')
    parser.add_argument('--export', type=str, choices=['json', 'txt', 'html'],
                       help='Export results to file')
    parser.add_argument('--gui', action='store_true', help='Launch GUI dashboard')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    # Launch GUI if requested
    if args.gui:
        logger.info("Launching GUI dashboard...")
        app = GUIApp()
        app.run()
        return
    
    # CLI mode
    if not args.ip and not args.file:
        parser.print_help()
        return
    
    cli_app = CLIApp()
    
    if args.ip:
        cli_app.analyze_single(args.ip, args.google_check, args.export, args.verbose)
    elif args.file:
        cli_app.analyze_batch(args.file, args.google_check, args.export, args.verbose)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)