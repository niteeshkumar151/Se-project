"""
Unit tests for the SDLC Recommender engine and MCDA decision factor evaluation.
"""

import unittest
from engine.sdlc_recommender import SDLCRecommender


class TestSDLCRecommender(unittest.TestCase):
    def test_regulated_fintech_hybrid(self):
        factors = {
            "requirement_stability": 3.8,
            "regulatory_criticality": 4.8,
            "security_risk": 4.9,
            "project_complexity": 4.5,
            "system_size": 4.0,
            "legacy_dependence": 3.5,
            "frequency_of_change": 4.2,
            "continuous_delivery_need": 4.8,
            "stakeholder_availability": 4.5,
            "documentation_rigor": 4.8,
            "need_for_formal_verification": 4.2,
            "consequence_of_failure": 4.8,
            "budget_schedule_flexibility": 3.2
        }
        rankings = SDLCRecommender.evaluate_project(factors)
        self.assertGreater(len(rankings), 0)
        top_model = rankings[0]
        # Should recommend Agile-DevSecOps Hybrid or DevSecOps
        self.assertIn("DevSecOps", top_model["model_name"])
        self.assertGreaterEqual(top_model["score"], 80.0)

    def test_static_waterfall_profile(self):
        factors = {
            "requirement_stability": 1.2,
            "regulatory_criticality": 4.8,
            "security_risk": 3.5,
            "project_complexity": 2.5,
            "system_size": 4.0,
            "legacy_dependence": 4.5,
            "frequency_of_change": 1.0,
            "continuous_delivery_need": 1.0,
            "stakeholder_availability": 1.5,
            "documentation_rigor": 5.0,
            "need_for_formal_verification": 3.5,
            "consequence_of_failure": 4.0,
            "budget_schedule_flexibility": 1.0
        }
        rankings = SDLCRecommender.evaluate_project(factors)
        top_model = rankings[0]
        self.assertEqual(top_model["model_name"], "Waterfall")
        self.assertGreaterEqual(top_model["score"], 85.0)


if __name__ == "__main__":
    unittest.main()
