"""
Unit tests for multi-agent capabilities: Extraction, Clarification, Classification,
Conflict Detection, Regulatory Grounding, and Quality Validation.
"""

import unittest
from core.models import Stakeholder, Requirement
from agents.stakeholder_agent import StakeholderInteractionAgent
from agents.extraction_agent import RequirementExtractionAgent
from agents.clarification_agent import ClarificationAgent
from agents.classification_agent import ClassificationAgent
from agents.conflict_agent import ConflictDetectionAgent
from agents.compliance_agent import ComplianceAgent
from agents.validation_agent import ValidationAgent


class TestMultiAgents(unittest.TestCase):
    def setUp(self):
        self.state = {
            "project_name": "Test Banking App",
            "project_domain": "Digital Banking",
            "project_domain_code": "BNK",
            "stakeholders": [
                Stakeholder(
                    id="SH-01",
                    name="Alice Vance",
                    role="Product Manager",
                    department="Digital Banking",
                    raw_inputs=[
                        "The mobile app must be fast and allow retail users to view statements.",
                        "All credit card numbers must be rendered unreadable."
                    ]
                )
            ],
            "raw_documents": [
                "The system shall authenticate users with multi-factor tokens and store transaction ledgers for 5 years."
            ]
        }

    def test_extraction_and_classification(self):
        # 1. Extraction
        extractor = RequirementExtractionAgent()
        state = extractor.process(self.state)
        reqs = state.get("requirements", [])
        self.assertGreater(len(reqs), 0)

        # 2. Clarification
        clarifier = ClarificationAgent()
        state = clarifier.process(state)
        ambiguities = state.get("ambiguity_issues", [])
        self.assertGreater(len(ambiguities), 0)  # flagged "fast"

        # 3. Classification
        classifier = ClassificationAgent()
        state = classifier.process(state)
        for r in state["requirements"]:
            self.assertGreater(len(r.categories), 0)

        # 4. Compliance Grounding
        compliance = ComplianceAgent()
        state = compliance.process(state)
        mappings = state.get("compliance_mappings", [])
        self.assertGreater(len(mappings), 0)

        # 5. Validation
        validator = ValidationAgent()
        state = validator.process(state)
        scorecard = state.get("quality_scorecard", {})
        self.assertIn("composite_quality_score", scorecard)
        self.assertGreater(scorecard["composite_quality_score"], 60.0)


if __name__ == "__main__":
    unittest.main()
