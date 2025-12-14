"""
Rules for Google Account Creation Suitability
"""

from typing import Dict, List, Tuple


class GoogleCleanRules:
    """Rules engine for determining IP suitability for Google accounts"""
    
    def __init__(self, config: Dict):
        self.config = config.get('google_clean_rules', {})
        self.max_risk_score = self.config.get('max_risk_score', 20)
        self.require_residential = self.config.get('require_residential', True)
        self.block_vpn = self.config.get('block_vpn', True)
        self.block_proxy = self.config.get('block_proxy', True)
        self.block_tor = self.config.get('block_tor', True)
        self.block_datacenter = self.config.get('block_datacenter', True)
        self.max_abuse_reports = self.config.get('max_abuse_reports', 0)
    
    def evaluate(self, analysis: Dict) -> Tuple[List[str], List[str]]:
        """
        Evaluate analysis results against rules
        
        Returns:
            Tuple of (pass_reasons, fail_reasons)
        """
        pass_reasons = []
        fail_reasons = []
        
        # Rule 1: Check blacklist status
        reputation = analysis.get('reputation', {})
        if reputation.get('blacklisted'):
            blacklists = ', '.join(reputation.get('blacklists', []))
            fail_reasons.append(f"Listed in blacklists: {blacklists}")
        else:
            pass_reasons.append("Not found in any blacklists")
        
        # Rule 2: Check risk score
        risk_score = reputation.get('abuse_score', 0)
        if risk_score > self.max_risk_score:
            fail_reasons.append(f"Risk score too high: {risk_score}/100 (max: {self.max_risk_score})")
        else:
            pass_reasons.append(f"Risk score acceptable: {risk_score}/100")
        
        # Rule 3: Check IP classification
        classification = analysis.get('classification', {})
        
        if self.block_vpn and classification.get('is_vpn'):
            fail_reasons.append("Detected as VPN")
        
        if self.block_proxy and classification.get('is_proxy'):
            fail_reasons.append("Detected as Proxy")
        
        if self.block_tor and classification.get('is_tor'):
            fail_reasons.append("Detected as TOR exit node")
        
        if self.block_datacenter and classification.get('is_datacenter'):
            fail_reasons.append("Detected as Datacenter/Hosting IP")
        
        if self.require_residential and not classification.get('is_residential'):
            fail_reasons.append("Not a residential IP")
        elif classification.get('is_residential'):
            pass_reasons.append("Residential IP detected")
        
        # Rule 4: Check connection type
        conn_type = classification.get('connection_type', 'Unknown')
        if conn_type not in ['Unknown', 'Residential', 'Mobile']:
            fail_reasons.append(f"Connection type not suitable: {conn_type}")
        
        # Rule 5: Check abuse reports
        abuse_count = reputation.get('blacklist_count', 0)
        if abuse_count > self.max_abuse_reports:
            fail_reasons.append(f"Too many abuse reports: {abuse_count}")
        
        # Rule 6: Check DNS/Hostname
        dns_info = analysis.get('dns', {})
        if dns_info.get('has_valid_hostname'):
            pass_reasons.append("Valid reverse DNS hostname")
        else:
            fail_reasons.append("No valid reverse DNS hostname")
        
        # Rule 7: Check for mobile
        if classification.get('is_mobile'):
            pass_reasons.append("Mobile connection (generally trustworthy)")
        
        return pass_reasons, fail_reasons