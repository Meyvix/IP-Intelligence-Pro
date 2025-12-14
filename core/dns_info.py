"""
DNS Information Module
Performs reverse DNS lookups and hostname resolution
"""

import socket
import dns.resolver
import dns.reversename
from typing import Dict, List, Optional
from utils.logger import setup_logger

logger = setup_logger(__name__)


class DNSInfo:
    """DNS and hostname information extractor"""
    
    def __init__(self):
        self.resolver = dns.resolver.Resolver()
        self.resolver.timeout = 5
        self.resolver.lifetime = 5
    
    def get_info(self, ip: str) -> Dict:
        """
        Get DNS information for IP
        
        Returns:
            Dict with DNS data
        """
        result = {
            'ip': ip,
            'hostname': None,
            'reverse_dns': None,
            'ptr_records': [],
            'mx_records': [],
            'has_valid_hostname': False
        }
        
        # Reverse DNS lookup
        hostname = self._reverse_lookup(ip)
        result['hostname'] = hostname
        result['reverse_dns'] = hostname
        
        if hostname:
            result['has_valid_hostname'] = True
            
            # Get PTR records
            result['ptr_records'] = self._get_ptr_records(ip)
            
            # Try to get MX records for the domain
            if hostname:
                domain = self._extract_domain(hostname)
                if domain:
                    result['mx_records'] = self._get_mx_records(domain)
        
        return result
    
    def _reverse_lookup(self, ip: str) -> Optional[str]:
        """Perform reverse DNS lookup"""
        try:
            hostname, _, _ = socket.gethostbyaddr(ip)
            return hostname
        except (socket.herror, socket.gaierror) as e:
            logger.debug(f"Reverse DNS lookup failed for {ip}: {e}")
            return None
    
    def _get_ptr_records(self, ip: str) -> List[str]:
        """Get PTR records for IP"""
        try:
            rev_name = dns.reversename.from_address(ip)
            answers = self.resolver.resolve(rev_name, 'PTR')
            return [str(rdata.target) for rdata in answers]
        except Exception as e:
            logger.debug(f"PTR lookup failed for {ip}: {e}")
            return []
    
    def _get_mx_records(self, domain: str) -> List[str]:
        """Get MX records for domain"""
        try:
            answers = self.resolver.resolve(domain, 'MX')
            return [str(rdata.exchange) for rdata in answers]
        except Exception as e:
            logger.debug(f"MX lookup failed for {domain}: {e}")
            return []
    
    def _extract_domain(self, hostname: str) -> Optional[str]:
        """Extract domain from hostname"""
        if not hostname:
            return None
        
        parts = hostname.rstrip('.').split('.')
        if len(parts) >= 2:
            return '.'.join(parts[-2:])
        return hostname