"""
IP Classification Module
Classifies IP as residential, datacenter, mobile, VPN, etc.
"""

import requests
from typing import Dict, Optional
from utils.logger import setup_logger
from utils.cache import cache_result

logger = setup_logger(__name__)


class IPClassifier:
    """Classifies IP addresses by type and usage"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.api_keys = config.get('api_keys', {})
        
    @cache_result(ttl=3600)
    def classify(self, ip: str) -> Dict:
        """
        Classify IP address type
        
        Returns:
            Dict with classification results
        """
        results = {
            'ip': ip,
            'classifications': []
        }
        
        # Use multiple sources for classification
        ipinfo_data = self._check_ipinfo(ip)
        ipqs_data = self._check_ipqualityscore(ip)
        
        # Aggregate results
        classification = self._aggregate_classification(ipinfo_data, ipqs_data)
        results.update(classification)
        
        return results
    
    def _check_ipinfo(self, ip: str) -> Optional[Dict]:
        """Check IP using IPInfo API"""
        token = self.api_keys.get('ipinfo')
        if not token:
            logger.warning("IPInfo API key not configured")
            return None
            
        try:
            url = f"https://ipinfo.io/{ip}/json?token={token}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"IPInfo API error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"IPInfo request failed: {e}")
            return None
    
    def _check_ipqualityscore(self, ip: str) -> Optional[Dict]:
        """Check IP using IPQualityScore API"""
        api_key = self.api_keys.get('ipqualityscore')
        if not api_key:
            return None
            
        try:
            url = f"https://ipqualityscore.com/api/json/ip/{api_key}/{ip}"
            params = {
                'strictness': 1,
                'allow_public_access_points': 'true'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"IPQS API error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"IPQS request failed: {e}")
            return None
    
    def _aggregate_classification(self, ipinfo: Optional[Dict], 
                                  ipqs: Optional[Dict]) -> Dict:
        """Aggregate classification from multiple sources"""
        result = {
            'is_vpn': False,
            'is_proxy': False,
            'is_tor': False,
            'is_datacenter': False,
            'is_mobile': False,
            'is_residential': True,
            'connection_type': 'Unknown',
            'confidence': 0
        }
        
        # Parse IPQualityScore data
        if ipqs and ipqs.get('success'):
            result['is_vpn'] = ipqs.get('vpn', False)
            result['is_proxy'] = ipqs.get('proxy', False)
            result['is_tor'] = ipqs.get('tor', False)
            result['is_mobile'] = ipqs.get('mobile', False)
            
            # Datacenter detection
            if ipqs.get('host') == 'Premium':
                result['is_datacenter'] = False
                result['is_residential'] = True
            else:
                result['is_datacenter'] = True
                result['is_residential'] = False
            
            result['connection_type'] = ipqs.get('connection_type', 'Unknown')
            result['confidence'] = 90
        
        # Parse IPInfo data
        elif ipinfo:
            # Check org/ASN for datacenter indicators
            org = ipinfo.get('org', '').lower()
            datacenter_keywords = ['hosting', 'server', 'datacenter', 'cloud', 
                                  'digital ocean', 'aws', 'azure', 'google cloud']
            
            if any(keyword in org for keyword in datacenter_keywords):
                result['is_datacenter'] = True
                result['is_residential'] = False
            
            # Check for mobile
            if 'mobile' in org or 'cellular' in org:
                result['is_mobile'] = True
            
            result['confidence'] = 60
        
        return result