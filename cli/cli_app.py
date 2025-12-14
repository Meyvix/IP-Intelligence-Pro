"""
CLI Application
Main CLI interface implementation
"""

import json
from pathlib import Path
from typing import Optional
from core.analyzer import IPAnalyzer
from .formatter import CLIFormatter
from utils.logger import setup_logger

logger = setup_logger(__name__)


class CLIApp:
    """Command-line interface application"""
    
    def __init__(self):
        self.analyzer = IPAnalyzer()
        self.formatter = CLIFormatter()
    
    def analyze_single(self, ip: str, check_google: bool = False,
                      export: Optional[str] = None, verbose: bool = False):
        """Analyze a single IP address"""
        try:
            # Perform analysis
            result = self.analyzer.analyze(ip, check_google=check_google)
            
            # Display results
            self.formatter.print_summary(result)
            
            # Export if requested
            if export:
                self._export_result(result, export)
            
        except Exception as e:
            logger.error(f"Analysis failed: {e}", exc_info=verbose)
            print(f"\n[ERROR] Analysis failed: {e}\n")
    
    def analyze_batch(self, file_path: str, check_google: bool = False,
                     export: Optional[str] = None, verbose: bool = False):
        """Analyze multiple IP addresses from file"""
        try:
            # Read IPs from file
            with open(file_path, 'r') as f:
                ips = [line.strip() for line in f if line.strip()]
            
            print(f"\n[INFO] Found {len(ips)} IP addresses to analyze\n")
            
            results = []
            for i, ip in enumerate(ips, 1):
                print(f"[{i}/{len(ips)}] Analyzing {ip}...")
                
                try:
                    result = self.analyzer.analyze(ip, check_google=check_google)
                    results.append(result)
                    
                    if verbose:
                        self.formatter.print_summary(result)
                    
                except Exception as e:
                    logger.error(f"Failed to analyze {ip}: {e}")
                    print(f"  [ERROR] Failed: {e}")
            
            # Export batch results
            if export:
                self._export_batch(results, export)
            
            print(f"\n[INFO] Completed analysis of {len(results)}/{len(ips)} IPs\n")
            
        except FileNotFoundError:
            print(f"\n[ERROR] File not found: {file_path}\n")
        except Exception as e:
            logger.error(f"Batch analysis failed: {e}", exc_info=verbose)
            print(f"\n[ERROR] Batch analysis failed: {e}\n")
    
    def _export_result(self, result: dict, format: str):
        """Export single result to file"""
        # Create reports directory
        reports_dir = Path('reports') / format
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate filename
        ip = result.get('ip', 'unknown').replace('.', '_').replace(':', '_')
        filename = reports_dir / f"ip_analysis_{ip}.{format}"
        
        if format == 'json':
            with open(filename, 'w') as f:
                json.dump(result, f, indent=2)
        elif format == 'txt':
            self._export_txt(result, filename)
        elif format == 'html':
            self._export_html(result, filename)
        
        print(f"\n[INFO] Results exported to: {filename}\n")
    
    def _export_batch(self, results: list, format: str):
        """Export batch results to file"""
        reports_dir = Path('reports') / format
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = reports_dir / f"batch_analysis_{timestamp}.{format}"
        
        if format == 'json':
            with open(filename, 'w') as f:
                json.dump(results, f, indent=2)
        elif format == 'txt':
            self._export_batch_txt(results, filename)
        elif format == 'html':
            self._export_batch_html(results, filename)
        
        print(f"\n[INFO] Batch results exported to: {filename}\n")
    
    def _export_txt(self, result: dict, filename: Path):
        """Export result as plain text"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"IP Intelligence Analysis Report\n")
            f.write(f"{'=' * 50}\n\n")
            f.write(f"IP Address: {result.get('ip')}\n")
            f.write(f"Timestamp: {result.get('timestamp')}\n\n")
            
            # Write all sections
            for section, data in result.items():
                if section not in ['ip', 'timestamp'] and isinstance(data, dict):
                    f.write(f"\n{section.upper()}\n")
                    f.write(f"{'-' * 30}\n")
                    f.write(json.dumps(data, indent=2))
                    f.write("\n")
    
    def _export_html(self, result: dict, filename: Path):
        """Export result as HTML"""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>IP Analysis: {result.get('ip')}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #333; }}
        .section {{ margin: 20px 0; padding: 15px; background: #f5f5f5; border-radius: 5px; }}
        .suitable {{ color: green; font-weight: bold; }}
        .not-suitable {{ color: red; font-weight: bold; }}
        pre {{ background: #fff; padding: 10px; border: 1px solid #ddd; }}
    </style>
</head>
<body>
    <h1>IP Intelligence Analysis</h1>
    <p><strong>IP:</strong> {result.get('ip')}</p>
    <p><strong>Timestamp:</strong> {result.get('timestamp')}</p>
    
    <div class="section">
        <h2>Analysis Results</h2>
        <pre>{json.dumps(result, indent=2)}</pre>
    </div>
</body>
</html>
        """
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
    
    def _export_batch_txt(self, results: list, filename: Path):
        """Export batch results as text"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Batch IP Intelligence Analysis\n")
            f.write(f"{'=' * 50}\n\n")
            f.write(f"Total IPs Analyzed: {len(results)}\n\n")
            
            for i, result in enumerate(results, 1):
                f.write(f"\n{'=' * 50}\n")
                f.write(f"IP #{i}: {result.get('ip')}\n")
                f.write(f"{'=' * 50}\n")
                f.write(json.dumps(result, indent=2))
                f.write("\n")
    
    def _export_batch_html(self, results: list, filename: Path):
        """Export batch results as HTML"""
        rows = ""
        for result in results:
            ip = result.get('ip')
            suitable = result.get('google_clean', {}).get('suitable_for_google', False)
            score = result.get('google_clean', {}).get('score', 0)
            risk = result.get('reputation', {}).get('risk_level', 'Unknown')
            
            status_class = 'suitable' if suitable else 'not-suitable'
            status_text = 'SUITABLE' if suitable else 'NOT SUITABLE'
            
            rows += f"""
            <tr>
                <td>{ip}</td>
                <td class="{status_class}">{status_text}</td>
                <td>{score}/100</td>
                <td>{risk}</td>
            </tr>
            """
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Batch IP Analysis</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        .suitable {{ color: green; font-weight: bold; }}
        .not-suitable {{ color: red; font-weight: bold; }}
    </style>
</head>
<body>
    <h1>Batch IP Intelligence Analysis</h1>
    <p><strong>Total IPs:</strong> {len(results)}</p>
    
    <table>
        <tr>
            <th>IP Address</th>
            <th>Google Status</th>
            <th>Score</th>
            <th>Risk Level</th>
        </tr>
        {rows}
    </table>
</body>
</html>
        """
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)