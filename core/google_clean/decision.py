"""
Final Decision Engine for Google Account Suitability
"""

from typing import Dict
from .rules import GoogleCleanRules
from .scorer import GoogleCleanScorer
from utils.logger import setup_logger

logger = setup_logger(__name__)


class GoogleCleanDecision:
    """Makes final decision on IP suitability for Google accounts"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.rules = GoogleCleanRules(config)
        self.scorer = GoogleCleanScorer()
    
    def decide(self, analysis: Dict) -> Dict:
        """
        Make final decision on IP suitability
        
        Returns:
            Dict with decision, score, and reasons
        """
        # Evaluate rules
        pass_reasons, fail_reasons = self.rules.evaluate(analysis)
        
        # Calculate score
        score = self.scorer.calculate_score(analysis)
        
        # Make decision
        suitable = len(fail_reasons) == 0 and score >= 70
        
        # Determine confidence level
        confidence = self._calculate_confidence(analysis, score, suitable)
        
        result = {
            'suitable_for_google': suitable,
            'confidence': confidence,
            'score': score,
            'max_score': 100,
            'pass_reasons': pass_reasons,
            'fail_reasons': fail_reasons,
            'recommendation': self._generate_recommendation(suitable, score, fail_reasons)
        }
        
        logger.info(f"Google Clean Decision: {'SUITABLE' if suitable else 'NOT SUITABLE'} (Score: {score}/100)")
        
        return result
    
    def _calculate_confidence(self, analysis: Dict, score: int, suitable: bool) -> str:
        """Calculate confidence level of the decision"""
        classification = analysis.get('classification', {})
        confidence_value = classification.get('confidence', 0)
        
        if confidence_value >= 80 and (score >= 85 or score <= 30):
            return 'High'
        elif confidence_value >= 60:
            return 'Medium'
        else:
            return 'Low'
    
    def _generate_recommendation(self, suitable: bool, score: int, 
                                 fail_reasons: list) -> str:
        """Generate human-readable recommendation"""
        if suitable:
            if score >= 90:
                return "Excellent IP for Google account creation. Proceed with confidence."
            elif score >= 80:
                return "Good IP for Google account creation. Should work well."
            else:
                return "Acceptable IP for Google account creation, though not ideal."
        else:
            if len(fail_reasons) == 1:
                return f"Not recommended due to: {fail_reasons[0]}"
            else:
                return f"Not recommended due to {len(fail_reasons)} issues. Consider using a different IP."