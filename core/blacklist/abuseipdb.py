"""
AbuseIPDB Checker
"""

import requests
from typing import Dict, Optional
from utils.logger import setup_logger

logger = setup_logger(__name__)


class AbuseIPDBChecker:
    """Check IP against AbuseIPDB"""
    
    API_URL = "https://api.abuseipdb.com/api/v2/check"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {
            'Key': api_key,
            'Accept': 'application/json'
        }
    
    def check(self, ip: str) -> Dict:
        """
        Check IP in AbuseIPDB
        
        Returns:
            Dict with abuse data
        """
        if not self.api_key:
            return {'error': 'API key not configured', 'listed': False}
        
        try:
            params = {
                'ipAddress': ip,
                'maxAgeInDays': 90,
                'verbose': ''
            }
            
            response = requests.get(
                self.API_URL,
                headers=self.headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json().get('data', {})
                
                return {
                    'listed': data.get('abuseConfidenceScore', 0) > 0,
                    'abuse_score': data.get('abuseConfidenceScore', 0),
                    'total_reports': data.get('totalReports', 0),
                    'last_reported': data.get('lastReportedAt'),
                    'is_whitelisted': data.get('isWhitelisted', False),
                    'country_code': data.get('countryCode'),
                    'usage_type': data.get('usageType')
                }
            else:
                logger.error(f"AbuseIPDB API error: {response.status_code}")
                return {'error': f'HTTP {response.status_code}', 'listed': False}
                
        except Exception as e:
            logger.error(f"AbuseIPDB check failed: {e}")
            return {'error': str(e), 'listed': False}