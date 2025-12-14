"""
GeoIP Module
Extracts geographical information from IP addresses
"""

import requests
from typing import Dict, Optional
from utils.logger import setup_logger
from utils.cache import cache_result

logger = setup_logger(__name__)


class GeoIP:
    """Geographical IP information extractor"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.api_keys = config.get('api_keys', {})
    
    @cache_result(ttl=86400)  # Cache for 24 hours
    def lookup(self, ip: str) -> Dict:
        """
        Get geographical information for IP
        
        Returns:
            Dict with geo data
        """
        # Try multiple sources
        result = self._lookup_ip_api(ip)
        
        if not result or not result.get('success'):
            result = self._lookup_ipinfo(ip)
        
        return result
    
    def _lookup_ip_api(self, ip: str) -> Dict:
        """Lookup using ip-api.com (free, no key required)"""
        try:
            url = f"http://ip-api.com/json/{ip}"
            params = {
                'fields': 'status,message,continent,country,countryCode,region,'
                         'regionName,city,zip,lat,lon,timezone,isp,org,as,asname,'
                         'mobile,proxy,hosting'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('status') == 'success':
                    return {
                        'success': True,
                        'ip': ip,
                        'continent': data.get('continent'),
                        'country': data.get('country'),
                        'country_code': data.get('countryCode'),
                        'region': data.get('regionName'),
                        'city': data.get('city'),
                        'zip': data.get('zip'),
                        'latitude': data.get('lat'),
                        'longitude': data.get('lon'),
                        'timezone': data.get('timezone'),
                        'isp': data.get('isp'),
                        'org': data.get('org'),
                        'asn': data.get('as'),
                        'asn_name': data.get('asname'),
                        'is_mobile': data.get('mobile', False),
                        'is_proxy': data.get('proxy', False),
                        'is_hosting': data.get('hosting', False)
                    }
                else:
                    return {'success': False, 'error': data.get('message', 'Unknown error')}
            
            return {'success': False, 'error': f'HTTP {response.status_code}'}
            
        except Exception as e:
            logger.error(f"ip-api.com lookup failed: {e}")
            return {'success': False, 'error': str(e)}
    
    def _lookup_ipinfo(self, ip: str) -> Dict:
        """Lookup using ipinfo.io"""
        token = self.api_keys.get('ipinfo')
        if not token:
            return {'success': False, 'error': 'IPInfo token not configured'}
        
        try:
            url = f"https://ipinfo.io/{ip}/json?token={token}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                loc = data.get('loc', ',').split(',')
                
                return {
                    'success': True,
                    'ip': ip,
                    'country': data.get('country'),
                    'region': data.get('region'),
                    'city': data.get('city'),
                    'latitude': float(loc[0]) if len(loc) > 0 else None,
                    'longitude': float(loc[1]) if len(loc) > 1 else None,
                    'timezone': data.get('timezone'),
                    'org': data.get('org'),
                    'postal': data.get('postal')
                }
            
            return {'success': False, 'error': f'HTTP {response.status_code}'}
            
        except Exception as e:
            logger.error(f"IPInfo lookup failed: {e}")
            return {'success': False, 'error': str(e)}