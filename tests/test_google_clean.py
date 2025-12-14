"""
Test Google Clean Decision
"""

import unittest
from core.google_clean.decision import GoogleCleanDecision


class TestGoogleClean(unittest.TestCase):
    
    def setUp(self):
        config = {
            'google_clean_rules': {
                'max_risk_score': 20,
                'require_residential': True,
                'block_vpn': True,
                'block_datacenter': True
            }
        }
        self.decision = GoogleCleanDecision(config)
    
    def test_suitable_ip(self):
        analysis = {
            'reputation': {
                'blacklisted': False,
                'abuse_score': 0,
                'trust_score': 100
            },
            'classification': {
                'is_residential': True,
                'is_vpn': False,
                'is_proxy': False,
                'is_datacenter': False
            },
            'dns': {
                'has_valid_hostname': True
            }
        }
        
        result = self.decision.decide(analysis)
        self.assertTrue(result['suitable_for_google'])
        self.assertGreaterEqual(result['score'], 70)
    
    def test_unsuitable_vpn(self):
        analysis = {
            'reputation': {
                'blacklisted': False,
                'abuse_score': 0
            },
            'classification': {
                'is_residential': False,
                'is_vpn': True,
                'is_datacenter': True
            },
            'dns': {
                'has_valid_hostname': False
            }
        }
        
        result = self.decision.decide(analysis)
        self.assertFalse(result['suitable_for_google'])


if __name__ == '__main__':
    unittest.main()