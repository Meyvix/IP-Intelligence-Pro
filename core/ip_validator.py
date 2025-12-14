"""
IP Address Validation Module
Validates IPv4 and IPv6 addresses
"""

import ipaddress
import re
from typing import Dict, Tuple


class IPValidator:
    """Validates and categorizes IP addresses"""
    
    def __init__(self):
        self.ipv4_pattern = re.compile(
            r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}'
            r'(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        )
        
    def validate(self, ip_str: str) -> Tuple[bool, Dict]:
        """
        Validate IP address and return details
        
        Args:
            ip_str: IP address string
            
        Returns:
            Tuple of (is_valid, details_dict)
        """
        try:
            ip_obj = ipaddress.ip_address(ip_str)
            
            result = {
                'valid': True,
                'ip': str(ip_obj),
                'version': ip_obj.version,
                'is_private': ip_obj.is_private,
                'is_global': ip_obj.is_global,
                'is_multicast': ip_obj.is_multicast,
                'is_reserved': ip_obj.is_reserved,
                'is_loopback': ip_obj.is_loopback,
                'is_link_local': ip_obj.is_link_local,
                'type': self._get_ip_type(ip_obj)
            }
            
            return True, result
            
        except ValueError as e:
            return False, {
                'valid': False,
                'error': str(e),
                'ip': ip_str
            }
    
    def _get_ip_type(self, ip_obj: ipaddress.IPv4Address) -> str:
        """Determine IP address type"""
        if ip_obj.is_private:
            return 'Private'
        elif ip_obj.is_loopback:
            return 'Loopback'
        elif ip_obj.is_reserved:
            return 'Reserved'
        elif ip_obj.is_multicast:
            return 'Multicast'
        elif ip_obj.is_link_local:
            return 'Link-Local'
        else:
            return 'Public'
    
    def is_ipv4(self, ip_str: str) -> bool:
        """Check if string is valid IPv4"""
        try:
            ipaddress.IPv4Address(ip_str)
            return True
        except:
            return False
    
    def is_ipv6(self, ip_str: str) -> bool:
        """Check if string is valid IPv6"""
        try:
            ipaddress.IPv6Address(ip_str)
            return True
        except:
            return False