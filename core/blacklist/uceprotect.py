"""
UCEPROTECT DNSBL Checker
"""

import dns.resolver
from utils.logger import setup_logger

logger = setup_logger(__name__)


class UCEProtectChecker:
    """Check IP against UCEPROTECT DNSBLs"""
    
    ZONES = [
        'dnsbl-1.uceprotect.net',
        'dnsbl-2.uceprotect.net',
        'dnsbl-3.uceprotect.net'
    ]
    
    def __init__(self):
        self.resolver = dns.resolver.Resolver()
        self.resolver.timeout = 3
        self.resolver.lifetime = 3
    
    def check(self, ip: str) -> bool:
        """Check if IP is listed in UCEPROTECT"""
        for zone in self.ZONES:
            if self._check_zone(ip, zone):
                logger.info(f"IP {ip} found in UCEPROTECT {zone}")
                return True
        
        return False
    
    def _check_zone(self, ip: str, zone: str) -> bool:
        """Check IP in specific DNSBL zone"""
        try:
            reversed_ip = '.'.join(reversed(ip.split('.')))
            query = f"{reversed_ip}.{zone}"
            
            self.resolver.resolve(query, 'A')
            return True
            
        except dns.resolver.NXDOMAIN:
            return False
        except Exception as e:
            logger.debug(f"UCEPROTECT check error for {ip} in {zone}: {e}")
            return False