"""
Spamhaus DNSBL Checker
"""

import dns.resolver
from utils.logger import setup_logger

logger = setup_logger(__name__)


class SpamhausChecker:
    """Check IP against Spamhaus DNSBLs"""
    
    ZONES = [
        'zen.spamhaus.org',
        'sbl.spamhaus.org',
        'xbl.spamhaus.org',
        'pbl.spamhaus.org'
    ]
    
    def __init__(self):
        self.resolver = dns.resolver.Resolver()
        self.resolver.timeout = 3
        self.resolver.lifetime = 3
    
    def check(self, ip: str) -> bool:
        """
        Check if IP is listed in Spamhaus
        
        Returns:
            True if blacklisted, False otherwise
        """
        for zone in self.ZONES:
            if self._check_zone(ip, zone):
                logger.info(f"IP {ip} found in Spamhaus {zone}")
                return True
        
        return False
    
    def _check_zone(self, ip: str, zone: str) -> bool:
        """Check IP in specific DNSBL zone"""
        try:
            # Reverse IP for DNSBL query
            reversed_ip = '.'.join(reversed(ip.split('.')))
            query = f"{reversed_ip}.{zone}"
            
            # Query the DNSBL
            self.resolver.resolve(query, 'A')
            return True  # If we get a response, IP is listed
            
        except dns.resolver.NXDOMAIN:
            # Not listed
            return False
        except Exception as e:
            logger.debug(f"Spamhaus check error for {ip} in {zone}: {e}")
            return False