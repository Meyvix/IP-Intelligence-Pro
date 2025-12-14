"""
Main IP Analyzer
Coordinates all analysis modules
"""

import json
from pathlib import Path
from typing import Dict
from datetime import datetime

from .ip_validator import IPValidator
from .ip_classifier import IPClassifier
from .geoip import GeoIP
from .dns_info import DNSInfo
from .reputation import IPReputation
from .google_clean.decision import GoogleCleanDecision
from utils.logger import setup_logger

logger = setup_logger(__name__)


class IPAnalyzer:
    """Main IP analysis coordinator"""
    
    def __init__(self, config_path: str = 'config.json'):
        self.config = self._load_config(config_path)
        
        # Initialize modules
        self.validator = IPValidator()
        self.classifier = IPClassifier(self.config)
        self.geoip = GeoIP(self.config)
        self.dns = DNSInfo()
        self.reputation = IPReputation(self.config)
        self.google_decision = GoogleCleanDecision(self.config)
    
    def analyze(self, ip: str, check_google: bool = False) -> Dict:
        """
        Perform complete IP analysis
        
        Args:
            ip: IP address to analyze
            check_google: Whether to perform Google suitability check
            
        Returns:
            Dict with complete analysis results
        """
        logger.info(f"Starting analysis for IP: {ip}")
        
        # Initialize result structure
        result = {
            'ip': ip,
            'timestamp': datetime.now().isoformat(),
            'validation': {},
            'geo': {},
            'dns': {},
            'classification': {},
            'reputation': {},
            'google_clean': {}
        }
        
        # Step 1: Validate IP
        is_valid, validation = self.validator.validate(ip)
        result['validation'] = validation
        
        if not is_valid:
            logger.error(f"Invalid IP address: {ip}")
            return result
        
        # Check if IP is public
        if validation.get('is_private'):
            logger.warning(f"Private IP address detected: {ip}")
            result['error'] = "Private IP addresses cannot be analyzed"
            return result
        
        # Step 2: Geographic lookup
        try:
            result['geo'] = self.geoip.lookup(ip)
        except Exception as e:
            logger.error(f"GeoIP lookup failed: {e}")
            result['geo'] = {'error': str(e)}
        
        # Step 3: DNS information
        try:
            result['dns'] = self.dns.get_info(ip)
        except Exception as e:
            logger.error(f"DNS lookup failed: {e}")
            result['dns'] = {'error': str(e)}
        
        # Step 4: Classification
        try:
            result['classification'] = self.classifier.classify(ip)
        except Exception as e:
            logger.error(f"Classification failed: {e}")
            result['classification'] = {'error': str(e)}
        
        # Step 5: Reputation check
        try:
            result['reputation'] = self.reputation.check(ip)
        except Exception as e:
            logger.error(f"Reputation check failed: {e}")
            result['reputation'] = {'error': str(e)}
        
        # Step 6: Google suitability check (if requested)
        if check_google:
            try:
                result['google_clean'] = self.google_decision.decide(result)
            except Exception as e:
                logger.error(f"Google clean check failed: {e}")
                result['google_clean'] = {'error': str(e)}
        
        logger.info(f"Analysis completed for IP: {ip}")
        return result
    
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.warning(f"Config file not found: {config_path}, using defaults")
            return self._default_config()
        except Exception as e:
            logger.error(f"Error loading config: {e}")
            return self._default_config()
    
    def _default_config(self) -> Dict:
        """Return default configuration"""
        return {
            'api_keys': {},
            'cache': {'enabled': True, 'ttl': 3600},
            'blacklist_checks': {
                'spamhaus': True,
                'abuseipdb': False,
                'uceprotect': True,
                'sorbs': True
            },
            'google_clean_rules': {
                'max_risk_score': 20,
                'require_residential': True,
                'block_vpn': True,
                'block_proxy': True,
                'block_tor': True,
                'block_datacenter': True
            }
        }