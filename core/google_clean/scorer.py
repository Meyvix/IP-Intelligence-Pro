"""
Scoring System for Google Account Suitability
"""

from typing import Dict


class GoogleCleanScorer:
    """Calculates weighted scores for IP suitability"""
    
    # Weight factors (total = 100)
    WEIGHTS = {
        'not_blacklisted': 25,
        'low_risk': 20,
        'residential': 20,
        'not_vpn_proxy': 15,
        'valid_dns': 10,
        'good_reputation': 10
    }
    
    def calculate_score(self, analysis: Dict) -> int:
        """
        Calculate overall suitability score (0-100)
        
        Higher score = more suitable
        """
        score = 0
        
        reputation = analysis.get('reputation', {})
        classification = analysis.get('classification', {})
        dns_info = analysis.get('dns', {})
        
        # Factor 1: Not blacklisted (25 points)
        if not reputation.get('blacklisted'):
            score += self.WEIGHTS['not_blacklisted']
        
        # Factor 2: Low risk score (20 points)
        risk_score = reputation.get('abuse_score', 100)
        if risk_score <= 10:
            score += self.WEIGHTS['low_risk']
        elif risk_score <= 20:
            score += self.WEIGHTS['low_risk'] * 0.5
        
        # Factor 3: Residential IP (20 points)
        if classification.get('is_residential'):
            score += self.WEIGHTS['residential']
        elif classification.get('is_mobile'):
            score += self.WEIGHTS['residential'] * 0.9  # Mobile is almost as good
        
        # Factor 4: Not VPN/Proxy/TOR (15 points)
        if not any([
            classification.get('is_vpn'),
            classification.get('is_proxy'),
            classification.get('is_tor')
        ]):
            score += self.WEIGHTS['not_vpn_proxy']
        
        # Factor 5: Valid DNS/Hostname (10 points)
        if dns_info.get('has_valid_hostname'):
            score += self.WEIGHTS['valid_dns']
        
        # Factor 6: Good reputation (10 points)
        trust_score = reputation.get('trust_score', 0)
        if trust_score >= 90:
            score += self.WEIGHTS['good_reputation']
        elif trust_score >= 70:
            score += self.WEIGHTS['good_reputation'] * 0.5
        
        return int(score)