"""
IP Reputation Module
Checks IP reputation across multiple sources
"""

from typing import Dict
from core.blacklist.blacklist_manager import BlacklistManager
from utils.logger import setup_logger

logger = setup_logger(__name__)


class IPReputation:
    """IP reputation checker"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.blacklist_manager = BlacklistManager(config)
    
    def check(self, ip: str) -> Dict:
        """
        Check IP reputation
        
        Returns:
            Dict with reputation data
        """
        result = {
            'ip': ip,
            'blacklisted': False,
            'blacklist_count': 0,
            'blacklists': [],
            'abuse_score': 0,
            'trust_score': 100,
            'risk_level': 'Low'
        }
        
        # Check blacklists
        blacklist_results = self.blacklist_manager.check_all(ip)
        
        # Count blacklist hits
        blacklisted_on = [bl for bl, listed in blacklist_results.items() if listed]
        result['blacklisted'] = len(blacklisted_on) > 0
        result['blacklist_count'] = len(blacklisted_on)
        result['blacklists'] = blacklisted_on
        
        # Calculate scores
        result['abuse_score'] = min(len(blacklisted_on) * 25, 100)
        result['trust_score'] = max(100 - result['abuse_score'], 0)
        
        # Determine risk level
        if result['abuse_score'] >= 75:
            result['risk_level'] = 'Critical'
        elif result['abuse_score'] >= 50:
            result['risk_level'] = 'High'
        elif result['abuse_score'] >= 25:
            result['risk_level'] = 'Medium'
        else:
            result['risk_level'] = 'Low'
        
        return result