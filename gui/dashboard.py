"""
Main GUI Dashboard
Professional GUI for IP Intelligence
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
from pathlib import Path
from typing import Dict

from core.analyzer import IPAnalyzer
from utils.logger import setup_logger

logger = setup_logger(__name__)


class GUIApp:
    """Main GUI Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("IP Intelligence Pro - Dashboard")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Analyzer
        self.analyzer = IPAnalyzer()
        self.current_result = None
        
        # Build UI
        self._build_ui()
        
        # Configure colors
        self._configure_colors()
    
    def _configure_colors(self):
        """Configure color scheme"""
        self.root.configure(bg='#f0f0f0')
        
        self.style.configure('Title.TLabel', 
                           font=('Arial', 16, 'bold'),
                           background='#2c3e50',
                           foreground='white',
                           padding=10)
        
        self.style.configure('Header.TLabel',
                           font=('Arial', 12, 'bold'),
                           padding=5)
        
        self.style.configure('Suitable.TLabel',
                           font=('Arial', 14, 'bold'),
                           foreground='#27ae60',
                           padding=10)
        
        self.style.configure('NotSuitable.TLabel',
                           font=('Arial', 14, 'bold'),
                           foreground='#e74c3c',
                           padding=10)
    
    def _build_ui(self):
        """Build user interface"""
        # Title bar
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(fill='x', side='top')
        
        title_label = ttk.Label(title_frame,
                               text="🛡️ IP Intelligence Pro",
                               style='Title.TLabel')
        title_label.pack(pady=10)
        
        # Main container
        main_container = ttk.Frame(self.root, padding="10")
        main_container.pack(fill='both', expand=True)
        
        # Input section
        self._build_input_section(main_container)
        
        # Results notebook
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill='both', expand=True, pady=10)
        
        # Create tabs
        self._build_summary_tab()
        self._build_details_tab()
        self._build_raw_tab()
        self._build_log_tab()
    
    def _build_input_section(self, parent):
        """Build input section"""
        input_frame = ttk.LabelFrame(parent, text="IP Address Input", padding="10")
        input_frame.pack(fill='x', pady=(0, 10))
        
        # IP input
        ip_label = ttk.Label(input_frame, text="IP Address:")
        ip_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        self.ip_entry = ttk.Entry(input_frame, width=30, font=('Arial', 11))
        self.ip_entry.grid(row=0, column=1, padx=5, pady=5)
        self.ip_entry.bind('<Return>', lambda e: self.analyze_ip())
        
        # Google check
        self.google_check_var = tk.BooleanVar(value=True)
        google_check = ttk.Checkbutton(input_frame,
                                      text="Check Google Suitability",
                                      variable=self.google_check_var)
        google_check.grid(row=0, column=2, padx=10, pady=5)
        
        # Analyze button
        self.analyze_btn = ttk.Button(input_frame,
                                     text="🔍 Analyze",
                                     command=self.analyze_ip,
                                     width=15)
        self.analyze_btn.grid(row=0, column=3, padx=5, pady=5)
        
        # Export button
        export_btn = ttk.Button(input_frame,
                               text="📄 Export",
                               command=self.export_results,
                               width=15)
        export_btn.grid(row=0, column=4, padx=5, pady=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(input_frame,
                                       mode='indeterminate',
                                       length=300)
        self.progress.grid(row=1, column=0, columnspan=5, pady=10, sticky='ew')
        
        # Status label
        self.status_label = ttk.Label(input_frame,
                                     text="Ready to analyze",
                                     foreground='blue')
        self.status_label.grid(row=2, column=0, columnspan=5, pady=5)
    
    def _build_summary_tab(self):
        """Build summary tab"""
        self.summary_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.summary_frame, text="Summary")
        
        # Create summary text widget
        self.summary_text = scrolledtext.ScrolledText(
            self.summary_frame,
            wrap=tk.WORD,
            font=('Consolas', 10),
            height=25
        )
        self.summary_text.pack(fill='both', expand=True)
    
    def _build_details_tab(self):
        """Build details tab with structured view"""
        self.details_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.details_frame, text="Details")
        
        # Create tree view
        columns = ('Property', 'Value')
        self.details_tree = ttk.Treeview(self.details_frame,
                                        columns=columns,
                                        show='tree headings',
                                        height=25)
        
        self.details_tree.heading('Property', text='Property')
        self.details_tree.heading('Value', text='Value')
        
        self.details_tree.column('Property', width=300)
        self.details_tree.column('Value', width=700)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.details_frame,
                                 orient='vertical',
                                 command=self.details_tree.yview)
        self.details_tree.configure(yscrollcommand=scrollbar.set)
        
        self.details_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def _build_raw_tab(self):
        """Build raw JSON tab"""
        self.raw_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.raw_frame, text="Raw Data (JSON)")
        
        self.raw_text = scrolledtext.ScrolledText(
            self.raw_frame,
            wrap=tk.WORD,
            font=('Consolas', 9)
        )
        self.raw_text.pack(fill='both', expand=True)
    
    def _build_log_tab(self):
        """Build log viewer tab"""
        self.log_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.log_frame, text="Logs")
        
        self.log_text = scrolledtext.ScrolledText(
            self.log_frame,
            wrap=tk.WORD,
            font=('Consolas', 9),
            bg='#1e1e1e',
            fg='#00ff00'
        )
        self.log_text.pack(fill='both', expand=True)
        
        self.log("GUI initialized and ready")
    
    def analyze_ip(self):
        """Analyze IP address in background thread"""
        ip = self.ip_entry.get().strip()
        
        if not ip:
            messagebox.showwarning("Input Required", "Please enter an IP address")
            return
        
        # Disable button and start progress
        self.analyze_btn.config(state='disabled')
        self.progress.start()
        self.status_label.config(text=f"Analyzing {ip}...", foreground='orange')
        
        # Run analysis in thread
        thread = threading.Thread(target=self._analyze_thread, args=(ip,))
        thread.daemon = True
        thread.start()
    
    def _analyze_thread(self, ip: str):
        """Background analysis thread"""
        try:
            check_google = self.google_check_var.get()
            
            self.log(f"Starting analysis for {ip}")
            result = self.analyzer.analyze(ip, check_google=check_google)
            self.current_result = result
            
            # Update UI in main thread
            self.root.after(0, self._display_results, result)
            self.log(f"Analysis completed for {ip}")
            
        except Exception as e:
            logger.error(f"Analysis failed: {e}", exc_info=True)
            self.root.after(0, self._display_error, str(e))
            self.log(f"Analysis failed: {e}")
        
        finally:
            # Re-enable button and stop progress
            self.root.after(0, self._finish_analysis)
    
    def _finish_analysis(self):
        """Finish analysis UI updates"""
        self.analyze_btn.config(state='normal')
        self.progress.stop()
        self.status_label.config(text="Analysis complete", foreground='green')
    
    def _display_results(self, result: Dict):
        """Display analysis results"""
        # Update summary tab
        self._update_summary(result)
        
        # Update details tab
        self._update_details(result)
        
        # Update raw tab
        self._update_raw(result)
        
        # Switch to summary tab
        self.notebook.select(0)
    
    def _update_summary(self, result: Dict):
        """Update summary text"""
        self.summary_text.delete('1.0', tk.END)
        
        ip = result.get('ip', 'Unknown')
        validation = result.get('validation', {})
        
        # Header
        self.summary_text.insert(tk.END, "=" * 70 + "\n")
        self.summary_text.insert(tk.END, f"IP INTELLIGENCE ANALYSIS\n", 'header')
        self.summary_text.insert(tk.END, "=" * 70 + "\n\n")
        self.summary_text.insert(tk.END, f"IP Address: {ip}\n\n")
        
        # Validation
        if not validation.get('valid'):
            self.summary_text.insert(tk.END, "❌ Invalid IP Address\n", 'error')
            return
        
        self.summary_text.insert(tk.END, "✓ Valid IP Address\n", 'success')
        self.summary_text.insert(tk.END, f"  Version: IPv{validation.get('version')}\n")
        self.summary_text.insert(tk.END, f"  Type: {validation.get('type')}\n\n")
        
        # Geographic info
        geo = result.get('geo', {})
        if geo.get('success'):
            self.summary_text.insert(tk.END, "GEOGRAPHIC INFORMATION\n", 'section')
            self.summary_text.insert(tk.END, f"  Country: {geo.get('country', 'Unknown')}\n")
            self.summary_text.insert(tk.END, f"  City: {geo.get('city', 'Unknown')}\n")
            self.summary_text.insert(tk.END, f"  ISP: {geo.get('isp', 'Unknown')}\n")
            self.summary_text.insert(tk.END, f"  ASN: {geo.get('asn', 'Unknown')}\n\n")
        
        # Classification
        classification = result.get('classification', {})
        self.summary_text.insert(tk.END, "IP CLASSIFICATION\n", 'section')
        
        if classification.get('is_residential'):
            self.summary_text.insert(tk.END, "  ✓ Residential IP\n", 'success')
        if classification.get('is_mobile'):
            self.summary_text.insert(tk.END, "  ✓ Mobile Connection\n", 'success')
        if classification.get('is_datacenter'):
            self.summary_text.insert(tk.END, "  ✗ Datacenter IP\n", 'warning')
        if classification.get('is_vpn'):
            self.summary_text.insert(tk.END, "  ✗ VPN Detected\n", 'warning')
        if classification.get('is_proxy'):
            self.summary_text.insert(tk.END, "  ✗ Proxy Detected\n", 'warning')
        if classification.get('is_tor'):
            self.summary_text.insert(tk.END, "  ✗ TOR Exit Node\n", 'warning')
        
        self.summary_text.insert(tk.END, "\n")
        
        # Reputation
        reputation = result.get('reputation', {})
        self.summary_text.insert(tk.END, "REPUTATION & SECURITY\n", 'section')
        
        if reputation.get('blacklisted'):
            blacklists = ', '.join(reputation.get('blacklists', []))
            self.summary_text.insert(tk.END, f"  ✗ BLACKLISTED in: {blacklists}\n", 'error')
        else:
            self.summary_text.insert(tk.END, "  ✓ Not blacklisted\n", 'success')
        
        risk_level = reputation.get('risk_level', 'Unknown')
        abuse_score = reputation.get('abuse_score', 0)
        
        self.summary_text.insert(tk.END, f"  Risk Level: {risk_level}\n")
        self.summary_text.insert(tk.END, f"  Abuse Score: {abuse_score}/100\n\n")
        
        # Google decision
        google = result.get('google_clean', {})
        if google:
            self.summary_text.insert(tk.END, "=" * 70 + "\n")
            self.summary_text.insert(tk.END, "GOOGLE ACCOUNT SUITABILITY\n", 'header')
            self.summary_text.insert(tk.END, "=" * 70 + "\n\n")
            
            suitable = google.get('suitable_for_google', False)
            score = google.get('score', 0)
            
            if suitable:
                self.summary_text.insert(tk.END, "✓ SUITABLE for Google Account Creation\n", 'success_big')
            else:
                self.summary_text.insert(tk.END, "✗ NOT SUITABLE for Google Account Creation\n", 'error_big')
            
            self.summary_text.insert(tk.END, f"\nScore: {score}/100\n")
            self.summary_text.insert(tk.END, f"Confidence: {google.get('confidence', 'Unknown')}\n\n")
            
            # Reasons
            fail_reasons = google.get('fail_reasons', [])
            if fail_reasons:
                self.summary_text.insert(tk.END, "Fail Reasons:\n", 'section')
                for reason in fail_reasons:
                    self.summary_text.insert(tk.END, f"  • {reason}\n")
            
            pass_reasons = google.get('pass_reasons', [])
            if pass_reasons:
                self.summary_text.insert(tk.END, "\nPass Reasons:\n", 'section')
                for reason in pass_reasons:
                    self.summary_text.insert(tk.END, f"  • {reason}\n")
            
            recommendation = google.get('recommendation', '')
            self.summary_text.insert(tk.END, f"\nRecommendation:\n{recommendation}\n")
        
        # Configure tags
        self.summary_text.tag_config('header', font=('Arial', 12, 'bold'), foreground='#2c3e50')
        self.summary_text.tag_config('section', font=('Arial', 10, 'bold'), foreground='#34495e')
        self.summary_text.tag_config('success', foreground='#27ae60')
        self.summary_text.tag_config('success_big', font=('Arial', 14, 'bold'), foreground='#27ae60')
        self.summary_text.tag_config('error', foreground='#e74c3c')
        self.summary_text.tag_config('error_big', font=('Arial', 14, 'bold'), foreground='#e74c3c')
        self.summary_text.tag_config('warning', foreground='#f39c12')
    
    def _update_details(self, result: Dict):
        """Update details tree view"""
        # Clear existing items
        for item in self.details_tree.get_children():
            self.details_tree.delete(item)
        
        # Add sections
        self._add_tree_section('validation', result.get('validation', {}), "Validation")
        self._add_tree_section('geo', result.get('geo', {}), "Geographic Info")
        self._add_tree_section('dns', result.get('dns', {}), "DNS Information")
        self._add_tree_section('classification', result.get('classification', {}), "Classification")
        self._add_tree_section('reputation', result.get('reputation', {}), "Reputation")
        self._add_tree_section('google_clean', result.get('google_clean', {}), "Google Clean Check")
    
    def _add_tree_section(self, parent_id: str, data: dict, title: str):
        """Add section to tree view"""
        if not data:
            return
        
        # Add parent node
        parent = self.details_tree.insert('', 'end', text=title, values=('', ''))
        
        # Add child nodes
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                value = str(value)
            self.details_tree.insert(parent, 'end', text='', values=(key, value))
    
    def _update_raw(self, result: Dict):
        """Update raw JSON view"""
        import json
        
        self.raw_text.delete('1.0', tk.END)
        json_str = json.dumps(result, indent=2, ensure_ascii=False)
        self.raw_text.insert('1.0', json_str)
    
    def _display_error(self, error_msg: str):
        """Display error message"""
        messagebox.showerror("Analysis Error", f"Failed to analyze IP:\n\n{error_msg}")
        self.status_label.config(text="Analysis failed", foreground='red')
    
    def log(self, message: str):
        """Add log entry"""
        from datetime import datetime
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
    
    def export_results(self):
        """Export results to file"""
        if not self.current_result:
            messagebox.showwarning("No Results", "Please analyze an IP first")
            return
        
        # Ask for file format
        file_types = [
            ("JSON files", "*.json"),
            ("Text files", "*.txt"),
            ("HTML files", "*.html"),
            ("All files", "*.*")
        ]
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=file_types,
            initialfile=f"ip_analysis_{self.current_result.get('ip', 'unknown').replace('.', '_')}"
        )
        
        if filename:
            try:
                import json
                
                if filename.endswith('.json'):
                    with open(filename, 'w') as f:
                        json.dump(self.current_result, f, indent=2)
                elif filename.endswith('.txt'):
                    with open(filename, 'w') as f:
                        f.write(self.summary_text.get('1.0', tk.END))
                elif filename.endswith('.html'):
                    self._export_html(filename)
                
                messagebox.showinfo("Export Successful", f"Results exported to:\n{filename}")
                self.log(f"Results exported to {filename}")
                
            except Exception as e:
                messagebox.showerror("Export Failed", f"Failed to export:\n{e}")
                self.log(f"Export failed: {e}")
    
    def _export_html(self, filename: str):
        """Export as HTML"""
        import json
        
        result = self.current_result
        suitable = result.get('google_clean', {}).get('suitable_for_google', False)
        status_class = 'suitable' if suitable else 'not-suitable'
        status_text = 'SUITABLE' if suitable else 'NOT SUITABLE'
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>IP Analysis: {result.get('ip')}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1000px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 30px; }}
        .suitable {{ color: #27ae60; font-weight: bold; font-size: 24px; }}
        .not-suitable {{ color: #e74c3c; font-weight: bold; font-size: 24px; }}
        .info-grid {{ display: grid; grid-template-columns: 200px 1fr; gap: 10px; margin: 15px 0; }}
        .label {{ font-weight: bold; color: #555; }}
        .value {{ color: #333; }}
        pre {{ background: #f8f8f8; padding: 15px; border-radius: 5px; overflow-x: auto; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🛡️ IP Intelligence Analysis</h1>
        <div class="info-grid">
            <div class="label">IP Address:</div>
            <div class="value"><strong>{result.get('ip')}</strong></div>
            <div class="label">Analysis Date:</div>
            <div class="value">{result.get('timestamp')}</div>
        </div>
        
        <h2>Google Account Suitability</h2>
        <div class="{status_class}">{status_text}</div>
        <p>Score: {result.get('google_clean', {}).get('score', 0)}/100</p>
        
        <h2>Complete Analysis Data</h2>
        <pre>{json.dumps(result, indent=2)}</pre>
    </div>
</body>
</html>
        """
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
    
    def run(self):
        """Run the GUI application"""
        self.root.mainloop()


if __name__ == '__main__':
    app = GUIApp()
    app.run()