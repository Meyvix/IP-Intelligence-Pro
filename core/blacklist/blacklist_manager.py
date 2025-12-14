"""
Blacklist Manager
Coordinates all blacklist checks
"""

from typing import Dict
from .spamhaus import SpamhausChecker
from .abuseipdb import AbuseIPDBChecker
from .uceprotect import UCEProtectChecker
from .sorbs import SORBSChecker
from utils.logger import setup_logger

logger = setup_logger(__name__)


class BlacklistManager:
    """Manages all blacklist checking operations"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.checks_enabled = config.get('blacklist_checks', {})
        
        # Initialize checkers
        api_keys = config.get('api_keys', {})
        
        self.spamhaus = SpamhausChecker() if self.checks_enabled.get('spamhaus') else None
        self.abuseipdb = AbuseIPDBChecker(api_keys.get('abuseipdb')) if self.checks_enabled.get('abuseipdb') else None
        self.uceprotect = UCEProtectChecker() if self.checks_enabled.get('uceprotect') else None
        self.sorbs = SORBSChecker() if self.checks_enabled.get('sorbs') else None
    
    def check_all(self, ip: str) -> Dict[str, bool]:
        """
        Check IP against all enabled blacklists
        
        Returns:
            Dict mapping blacklist names to True/False
        """
        results = {}
        
        if self.spamhaus:
            results['Spamhaus'] = self.spamhaus.check(ip)
        
        if self.abuseipdb:
            abuse_result = self.abuseipdb.check(ip)
            results['AbuseIPDB'] = abuse_result.get('listed', False)
        
        if self.uceprotect:
            results['UCEPROTECT'] = self.uceprotect.check(ip)
        
        if self.sorbs:
            results['SORBS'] = self.sorbs.check(ip)
        
        return results