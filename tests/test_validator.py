"""
Test IP Validator
"""

import unittest
from core.ip_validator import IPValidator


class TestIPValidator(unittest.TestCase):
    
    def setUp(self):
        self.validator = IPValidator()
    
    def test_valid_ipv4(self):
        is_valid, result = self.validator.validate('8.8.8.8')
        self.assertTrue(is_valid)
        self.assertEqual(result['version'], 4)
    
    def test_valid_ipv6(self):
        is_valid, result = self.validator.validate('2001:4860:4860::8888')
        self.assertTrue(is_valid)
        self.assertEqual(result['version'], 6)
    
    def test_invalid_ip(self):
        is_valid, result = self.validator.validate('256.1.1.1')
        self.assertFalse(is_valid)
    
    def test_private_ip(self):
        is_valid, result = self.validator.validate('192.168.1.1')
        self.assertTrue(is_valid)
        self.assertTrue(result['is_private'])


if __name__ == '__main__':
    unittest.main()