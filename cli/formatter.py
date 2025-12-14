"""
CLI Output Formatter
Formats analysis results for terminal display
"""

from typing import Dict
from colorama import Fore, Back, Style, init

# Initialize colorama
init(autoreset=True)


class CLIFormatter:
    """Formats output for CLI display"""
    
    @staticmethod
    def print_header(ip: str):
        """Print analysis header"""
        print("\n" + "=" * 70)
        print(f"{Fore.CYAN}{Style.BRIGHT}IP INTELLIGENCE ANALYSIS{Style.RESET_ALL}")
        print("=" * 70)
        print(f"{Fore.YELLOW}Target IP:{Style.RESET_ALL} {Fore.WHITE}{Style.BRIGHT}{ip}{Style.RESET_ALL}")
        print("=" * 70 + "\n")
    
    @staticmethod
    def print_validation(validation: Dict):
        """Print validation results"""
        print(f"{Fore.MAGENTA}[VALIDATION]{Style.RESET_ALL}")
        
        if validation.get('valid'):
            print(f"  ✓ Valid IP Address")
            print(f"  ✓ Version: IPv{validation.get('version')}")
            print(f"  ✓ Type: {validation.get('type')}")
        else:
            print(f"  ✗ {Fore.RED}Invalid IP Address{Style.RESET_ALL}")
            print(f"    Error: {validation.get('error')}")
        print()
    
    @staticmethod
    def print_geo(geo: Dict):
        """Print geographical information"""
        if not geo.get('success'):
            return
        
        print(f"{Fore.MAGENTA}[GEOGRAPHIC INFORMATION]{Style.RESET_ALL}")
        print(f"  Country:     {geo.get('country', 'Unknown')} ({geo.get('country_code', '')})")
        print(f"  City:        {geo.get('city', 'Unknown')}")
        print(f"  Region:      {geo.get('region', 'Unknown')}")
        print(f"  Timezone:    {geo.get('timezone', 'Unknown')}")
        print(f"  ISP:         {geo.get('isp', 'Unknown')}")
        print(f"  Org:         {geo.get('org', 'Unknown')}")
        print(f"  ASN:         {geo.get('asn', 'Unknown')}")
        
        lat = geo.get('latitude')
        lon = geo.get('longitude')
        if lat and lon:
            print(f"  Coordinates: {lat}, {lon}")
        print()
    
    @staticmethod
    def print_dns(dns: Dict):
        """Print DNS information"""
        print(f"{Fore.MAGENTA}[DNS INFORMATION]{Style.RESET_ALL}")
        
        hostname = dns.get('hostname') or dns.get('reverse_dns')
        if hostname:
            print(f"  Hostname:    {Fore.GREEN}{hostname}{Style.RESET_ALL}")
        else:
            print(f"  Hostname:    {Fore.YELLOW}No reverse DNS{Style.RESET_ALL}")
        
        ptr_records = dns.get('ptr_records', [])
        if ptr_records:
            print(f"  PTR Records: {', '.join(ptr_records)}")
        print()
    
    @staticmethod
    def print_classification(classification: Dict):
        """Print IP classification"""
        print(f"{Fore.MAGENTA}[IP CLASSIFICATION]{Style.RESET_ALL}")
        
        # Connection type
        conn_type = classification.get('connection_type', 'Unknown')
        print(f"  Connection Type: {conn_type}")
        
        # Flags
        flags = []
        if classification.get('is_residential'):
            flags.append(f"{Fore.GREEN}Residential{Style.RESET_ALL}")
        if classification.get('is_mobile'):
            flags.append(f"{Fore.GREEN}Mobile{Style.RESET_ALL}")
        if classification.get('is_datacenter'):
            flags.append(f"{Fore.RED}Datacenter{Style.RESET_ALL}")
        if classification.get('is_vpn'):
            flags.append(f"{Fore.RED}VPN{Style.RESET_ALL}")
        if classification.get('is_proxy'):
            flags.append(f"{Fore.RED}Proxy{Style.RESET_ALL}")
        if classification.get('is_tor'):
            flags.append(f"{Fore.RED}TOR{Style.RESET_ALL}")
        
        if flags:
            print(f"  Flags:           {', '.join(flags)}")
        
        confidence = classification.get('confidence', 0)
        print(f"  Confidence:      {confidence}%")
        print()
    
    @staticmethod
    def print_reputation(reputation: Dict):
        """Print reputation information"""
        print(f"{Fore.MAGENTA}[REPUTATION & SECURITY]{Style.RESET_ALL}")
        
        # Blacklist status
        if reputation.get('blacklisted'):
            blacklists = ', '.join(reputation.get('blacklists', []))
            print(f"  {Fore.RED}✗ BLACKLISTED{Style.RESET_ALL}")
            print(f"    Found in: {blacklists}")
        else:
            print(f"  {Fore.GREEN}✓ Clean - No blacklist entries{Style.RESET_ALL}")
        
        # Scores
        abuse_score = reputation.get('abuse_score', 0)
        trust_score = reputation.get('trust_score', 100)
        risk_level = reputation.get('risk_level', 'Unknown')
        
        # Color code risk level
        risk_color = Fore.GREEN
        if risk_level == 'High' or risk_level == 'Critical':
            risk_color = Fore.RED
        elif risk_level == 'Medium':
            risk_color = Fore.YELLOW
        
        print(f"  Abuse Score:     {abuse_score}/100")
        print(f"  Trust Score:     {trust_score}/100")
        print(f"  Risk Level:      {risk_color}{risk_level}{Style.RESET_ALL}")
        print()
    
    @staticmethod
    def print_google_decision(google: Dict):
        """Print Google suitability decision"""
        print("=" * 70)
        print(f"{Fore.CYAN}{Style.BRIGHT}[GOOGLE ACCOUNT SUITABILITY]{Style.RESET_ALL}")
        print("=" * 70)
        
        suitable = google.get('suitable_for_google', False)
        score = google.get('score', 0)
        confidence = google.get('confidence', 'Unknown')
        
        # Main decision
        if suitable:
            print(f"\n  {Back.GREEN}{Fore.BLACK} SUITABLE {Style.RESET_ALL} "
                  f"{Fore.GREEN}This IP is suitable for Google account creation{Style.RESET_ALL}")
        else:
            print(f"\n  {Back.RED}{Fore.WHITE} NOT SUITABLE {Style.RESET_ALL} "
                  f"{Fore.RED}This IP is NOT suitable for Google account creation{Style.RESET_ALL}")
        
        # Score and confidence
        score_color = Fore.GREEN if score >= 70 else Fore.RED if score < 50 else Fore.YELLOW
        print(f"\n  Score:      {score_color}{score}/100{Style.RESET_ALL}")
        print(f"  Confidence: {confidence}")
        
        # Pass reasons
        pass_reasons = google.get('pass_reasons', [])
        if pass_reasons:
            print(f"\n  {Fore.GREEN}✓ Pass Reasons:{Style.RESET_ALL}")
            for reason in pass_reasons:
                print(f"    • {reason}")
        
        # Fail reasons
        fail_reasons = google.get('fail_reasons', [])
        if fail_reasons:
            print(f"\n  {Fore.RED}✗ Fail Reasons:{Style.RESET_ALL}")
            for reason in fail_reasons:
                print(f"    • {reason}")
        
        # Recommendation
        recommendation = google.get('recommendation', '')
        print(f"\n  {Fore.CYAN}Recommendation:{Style.RESET_ALL}")
        print(f"  {recommendation}")
        
        print("\n" + "=" * 70 + "\n")
    
    @staticmethod
    def print_summary(result: Dict):
        """Print analysis summary"""
        ip = result.get('ip')
        CLIFormatter.print_header(ip)
        
        validation = result.get('validation', {})
        CLIFormatter.print_validation(validation)
        
        if not validation.get('valid'):
            return
        
        geo = result.get('geo', {})
        CLIFormatter.print_geo(geo)
        
        dns = result.get('dns', {})
        CLIFormatter.print_dns(dns)
        
        classification = result.get('classification', {})
        CLIFormatter.print_classification(classification)
        
        reputation = result.get('reputation', {})
        CLIFormatter.print_reputation(reputation)
        
        google = result.get('google_clean', {})
        if google:
            CLIFormatter.print_google_decision(google)